import argparse
import json
import re
from pathlib import Path
from typing import Any, Dict, List, Tuple

ALLOWED_EASINGS = {
    "linear",
    "easeInOutQuad",
    "easeOutQuad",
    "easeOutCubic",
    "easeOutExpo",
    "easeInOutSine",
    "easeOutBounce",  # whitelisted if your runtime supports
}

ALLOWED_PROPERTIES = {
    "translateX",
    "translateY",
    "scale",
    "opacity",
    "rotate",
    "rotateX",
    "rotateY",
}

def as_number(x: Any, default: float = 0.0) -> float:
    if isinstance(x, (int, float)):
        return float(x)
    if isinstance(x, str):
        # strip units like '300ms' or '0.5s'
        s = x.strip().lower()
        if s.endswith('ms'):
            s = s[:-2]
            try:
                return float(s)
            except ValueError:
                return default
        if s.endswith('s'):
            s = s[:-1]
            try:
                return float(s) * 1000
            except ValueError:
                return default
        try:
            return float(s)
        except ValueError:
            return default
    return default

def normalize_keyframe_values(val: Any, prop: str) -> List[float]:
    """Ensure array of 2 or 3 numeric values."""
    if isinstance(val, (int, float, str)):
        end = as_number(val)
        start = 0.0 if prop not in {"opacity", "scale"} else (0.0 if prop == "opacity" else 1.0)
        return [start, end]
    if isinstance(val, list):
        arr = [as_number(v) for v in val]
        # Keep only first 3
        if len(arr) > 3:
            arr = arr[:3]
        if len(arr) == 1:
            start = 0.0 if prop not in {"opacity", "scale"} else (0.0 if prop == "opacity" else 1.0)
            return [start, arr[0]]
        return arr
    return [0.0, 0.0]

def validate_and_normalize_intent(path: Path) -> Tuple[Dict[str, Any], List[str]]:
    """Return (report, normalized_schema_warnings). Does not overwrite input."""
    raw = json.loads(path.read_text(encoding='utf-8-sig'))
    report: Dict[str, Any] = {
        "file": str(path.name),
        "ok": True,
        "issues": [],
    }

    # Detect shape
    name = raw.get("name") or path.stem
    targets = raw.get("targets")
    sequence = raw.get("sequence")
    keyframes = raw.get("keyframes")

    if targets is None:
        report["ok"] = False
        report["issues"].append("Missing 'targets'")

    # Normalize targets to str or list[str]
    if isinstance(targets, list):
        t_ok = all(isinstance(t, str) for t in targets)
        if not t_ok:
            report["ok"] = False
            report["issues"].append("All targets must be strings")
    elif isinstance(targets, str):
        pass
    else:
        if targets is not None:
            report["ok"] = False
            report["issues"].append("'targets' must be string or array of strings")

    warnings: List[str] = []

    # Determine frames source
    frames_src: List[Dict[str, Any]] = []
    if isinstance(sequence, list):
        frames_src = sequence
    elif isinstance(keyframes, list):
        # Already in desired form, but we will still normalize numeric values
        frames_src = [{**kf, "__from_keyframes": True} for kf in keyframes]
    else:
        report["ok"] = False
        report["issues"].append("Missing 'sequence' or 'keyframes'")

    total_duration = 0.0
    delay = as_number(raw.get("delay", 0))
    easing = raw.get("easing")  # global easing (optional)

    normalized_keyframes: List[Dict[str, Any]] = []
    saw_rotate3d = False

    for i, f in enumerate(frames_src):
        # Accept either per-frame or global duration
        f_duration = as_number(f.get("duration", 0))
        if f_duration <= 0:
            f_duration = 600.0
        total_duration += f_duration

        f_easing = f.get("easing") or easing or "easeInOutQuad"
        if f_easing not in ALLOWED_EASINGS:
            warnings.append(f"Frame {i}: easing '{f_easing}' not allowed -> using 'easeInOutQuad'")
            f_easing = "easeInOutQuad"

        # Delay per-frame (use smallest as global)
        f_delay = as_number(f.get("delay", 0))
        if f_delay > 0 and delay == 0:
            delay = f_delay

        # Collect allowed properties
        props = {}
        for prop in list(f.keys()):
            if prop in {"duration", "easing", "delay", "__from_keyframes"}:
                continue
            if prop not in ALLOWED_PROPERTIES:
                warnings.append(f"Frame {i}: dropping unsupported property '{prop}'")
                continue
            vals = normalize_keyframe_values(f[prop], prop)
            props[prop] = vals
            if prop in {"rotateY", "rotateX"}:
                saw_rotate3d = True
        if not props:
            report["issues"].append(f"Frame {i}: no valid properties")
            report["ok"] = False

        normalized_keyframes.append(props)

    # Build normalized schema object
    normalized = {
        "name": name,
        "targets": targets,
        "duration": int(round(total_duration)),
        "delay": int(round(delay)),
        "easing": easing if (isinstance(easing, str) and easing in ALLOWED_EASINGS) else "easeInOutQuad",
        "keyframes": normalized_keyframes,
    }

    # Optional loop/direction passthrough
    if isinstance(raw.get("loop"), bool):
        normalized["loop"] = raw["loop"]
    if raw.get("direction") in {"normal", "reverse", "alternate", "alternate-reverse"}:
        normalized["direction"] = raw["direction"]

    # Specific guidance for bounce/flip
    file_l = path.name.lower()
    if "bounce" in file_l:
        # Prefer translateY present
        if not any("translateY" in kf for kf in normalized_keyframes):
            warnings.append("Bounce: prefer translateY keyframes; current frames might be suboptimal")
    if "flip" in file_l:
        if not any("rotateY" in kf or "rotateX" in kf for kf in normalized_keyframes):
            warnings.append("Flip: consider rotateY/rotateX for 3D flip")
        else:
            warnings.append("Flip: ensure CSS sets transform-origin:center; perspective must be on container, not per frame")

    return {
        **report,
        "normalized": normalized,
        "warnings": warnings,
    }, warnings


def main():
    parser = argparse.ArgumentParser(description="Validate and normalize *_intent.json files")
    parser.add_argument("--normalize-out", type=str, default=None, help="Directory to write normalized schema JSONs")
    args = parser.parse_args()

    root = Path('.')
    files = sorted(root.glob('*_intent.json'))
    if not files:
        print("❌ Nenhum *_intent.json encontrado")
        return

    print("== Validando intents ==\n")
    any_errors = False
    outdir = Path(args.normalize_out) if args.normalize_out else None
    if outdir:
        outdir.mkdir(parents=True, exist_ok=True)

    for f in files:
        try:
            report, warnings = validate_and_normalize_intent(f)
            status = "OK" if report["ok"] else "ERROS"
            print(f"- {f.name}: {status}")
            for issue in report["issues"]:
                print(f"  • {issue}")
            for w in report["warnings"]:
                print(f"  • (warn) {w}")
            if outdir:
                out_path = outdir / f.name
                out_path.write_text(json.dumps(report["normalized"], ensure_ascii=False, indent=2), encoding='utf-8')
        except Exception as e:
            any_errors = True
            print(f"- {f.name}: EXCEPTION {e}")

    print("\nConcluído.")
    if any_errors:
        print("⚠️  Existem erros que precisam ser corrigidos.")

if __name__ == "__main__":
    main()

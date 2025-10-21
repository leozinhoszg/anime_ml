"""
Gera variações de intents para acelerar aprendizado
"""
import json
from pathlib import Path

def generate_fade_variations():
    """Gera 5 variações de fade in"""
    variations = [
        # Fade puro
        {
            "targets": ".fade-in",
            "sequence": [{"opacity": [0, 1], "duration": 600}],
            "meta": {"description": "Simple fade in", "tags": ["fade", "entrance"]}
        },
        # Fade + Slide up
        {
            "targets": ".fade-slide-up",
            "sequence": [{"opacity": [0, 1], "translateY": [-20, 0], "duration": 800}],
            "meta": {"description": "Fade in with slide up", "tags": ["fade", "slide", "entrance"]}
        },
        # Fade + Slide down
        {
            "targets": ".fade-slide-down",
            "sequence": [{"opacity": [0, 1], "translateY": [20, 0], "duration": 800}],
            "meta": {"description": "Fade in with slide down", "tags": ["fade", "slide", "entrance"]}
        },
        # Fade + Slide left
        {
            "targets": ".fade-slide-left",
            "sequence": [{"opacity": [0, 1], "translateX": [50, 0], "duration": 700}],
            "meta": {"description": "Fade in with slide from right", "tags": ["fade", "slide", "entrance"]}
        },
        # Fade + Scale
        {
            "targets": ".fade-scale",
            "sequence": [{"opacity": [0, 1], "scale": [0.8, 1], "duration": 900}],
            "meta": {"description": "Fade in with subtle scale", "tags": ["fade", "scale", "entrance"]}
        }
    ]
    return variations

def generate_stagger_variations():
    """Gera 4 variações de stagger"""
    variations = [
        # Stagger fade
        {
            "targets": ".stagger-fade",
            "sequence": [{"opacity": [0, 1], "duration": 600}],
            "stagger": {"each": 80, "from": "first"},
            "meta": {"description": "Staggered fade in", "tags": ["stagger", "fade", "list"]}
        },
        # Stagger slide
        {
            "targets": ".stagger-slide",
            "sequence": [{"translateX": [30, 0], "opacity": [0, 1], "duration": 500}],
            "stagger": {"each": 100, "from": "first"},
            "meta": {"description": "Staggered slide in", "tags": ["stagger", "slide", "list"]}
        },
        # Stagger scale
        {
            "targets": ".stagger-scale",
            "sequence": [{"scale": [0, 1], "duration": 600}],
            "stagger": {"each": 50, "from": "center"},
            "meta": {"description": "Staggered scale from center", "tags": ["stagger", "scale", "grid"]}
        },
        # Stagger rotate
        {
            "targets": ".stagger-rotate",
            "sequence": [{"rotate": [90, 0], "opacity": [0, 1], "duration": 800}],
            "stagger": {"each": 120, "from": "first"},
            "meta": {"description": "Staggered rotate entrance", "tags": ["stagger", "rotate", "creative"]}
        }
    ]
    return variations

def generate_hover_variations():
    """Gera 3 variações de hover"""
    variations = [
        # Hover scale
        {
            "targets": ".hover-scale",
            "sequence": [{"scale": [1, 1.1], "duration": 300, "easing": "easeOutQuad"}],
            "meta": {"description": "Hover scale effect", "tags": ["hover", "scale", "button"]}
        },
        # Hover lift
        {
            "targets": ".hover-lift",
            "sequence": [{"translateY": [0, -5], "duration": 300, "easing": "easeOutCubic"}],
            "meta": {"description": "Hover lift effect", "tags": ["hover", "lift", "card"]}
        },
        # Hover glow
        {
            "targets": ".hover-glow",
            "sequence": [{"scale": [1, 1.05], "opacity": [1, 0.9], "duration": 200}],
            "meta": {"description": "Hover glow effect", "tags": ["hover", "glow", "interactive"]}
        }
    ]
    return variations

def generate_exit_variations():
    """Gera 3 variações de exit"""
    variations = [
        # Exit fade
        {
            "targets": ".exit-fade",
            "sequence": [{"opacity": [1, 0], "duration": 400, "easing": "easeInQuad"}],
            "meta": {"description": "Simple fade out", "tags": ["exit", "fade"]}
        },
        # Exit slide
        {
            "targets": ".exit-slide",
            "sequence": [{"translateX": [0, 100], "opacity": [1, 0], "duration": 500}],
            "meta": {"description": "Slide out to right", "tags": ["exit", "slide"]}
        },
        # Exit scale
        {
            "targets": ".exit-scale",
            "sequence": [{"scale": [1, 0], "opacity": [1, 0], "duration": 400}],
            "meta": {"description": "Scale down exit", "tags": ["exit", "scale"]}
        }
    ]
    return variations

def save_intents(name, variations):
    """Salva variações em arquivos"""
    intents_dir = Path('intents')
    intents_dir.mkdir(exist_ok=True)
    
    for i, intent in enumerate(variations, 1):
        filename = f"{name}_{i:02d}_intent.json"
        filepath = intents_dir / filename
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(intent, f, indent=2, ensure_ascii=False)
        print(f"✅ {filename}")

def main():
    print("="*60)
    print("Gerador de Variações de Intents")
    print("="*60)
    print()
    
    print("Gerando variações para aprendizado rápido...\n")
    
    print("1️⃣  Fade variations (5)...")
    save_intents('fade', generate_fade_variations())
    
    print("\n2️⃣  Stagger variations (4)...")
    save_intents('stagger', generate_stagger_variations())
    
    print("\n3️⃣  Hover variations (3)...")
    save_intents('hover', generate_hover_variations())
    
    print("\n4️⃣  Exit variations (3)...")
    save_intents('exit', generate_exit_variations())
    
    total = 5 + 4 + 3 + 3
    print("\n" + "="*60)
    print(f"✅ {total} intents gerados em intents/")
    print("="*60)
    print()
    print("📋 Próximos passos:")
    print("   1. Execute: .\\rlhf_pipeline.ps1")
    print(f"   2. Dataset crescerá: 10 → ~{10 + total} samples")
    print("   3. Score deve subir: 0.70 → 0.80+")
    print()
    print("💡 Dica: Execute RLHF 2-3 vezes com esses intents")
    print("   Padrões similares = aprendizado mais rápido!")
    print()

if __name__ == "__main__":
    main()

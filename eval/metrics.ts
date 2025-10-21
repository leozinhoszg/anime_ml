export function computeMetrics(perf: { stamps: number[]; start: number; end: number }) {
  const frames = perf.stamps.length
  const duration = perf.end - perf.start
  const fps = (frames / duration) * 1000
  const deltas: number[] = []
  for (let i = 1; i < perf.stamps.length; i++) deltas.push(perf.stamps[i] - perf.stamps[i - 1])
  const mean = deltas.reduce((a,b)=>a+b,0) / Math.max(1, deltas.length)
  const variance = deltas.reduce((a,d)=>a + (d - mean) ** 2, 0) / Math.max(1, deltas.length)
  const std = Math.sqrt(variance)
  return { fps, frame_std_ms: std, frames, duration_ms: duration }
}

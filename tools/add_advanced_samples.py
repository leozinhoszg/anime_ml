"""
Adiciona samples avançados inspirados nos exemplos oficiais do AnimeJS
Usa API v3 (compatível com o dataset atual)
"""
import json
from pathlib import Path

SAMPLES_FILE = Path("data/samples.jsonl")

ADVANCED_SAMPLES = [
    # 1. SVG Path Drawing (inspirado em svg-line-drawing)
    {
        "intent_json": {
            "targets": "path",
            "sequence": [{
                "strokeDashoffset": [1000, 0],
                "duration": 2000,
                "easing": "easeInOutSine"
            }]
        },
        "target": "react_component",
        "code": """import React, { useEffect, useRef } from 'react'
import anime from 'animejs'

export default function SVGPathDraw() {
  const pathRef = useRef<SVGPathElement>(null)
  
  useEffect(() => {
    if (!pathRef.current) return
    const path = pathRef.current
    anime({
      targets: path,
      strokeDashoffset: [anime.setDashoffset, 0],
      duration: 2000,
      easing: 'easeInOutSine',
      loop: true,
      direction: 'alternate'
    })
    return () => anime.remove(path)
  }, [])
  
  return (
    <svg width="200" height="200" viewBox="0 0 200 200">
      <path 
        ref={pathRef}
        d="M10 80 Q 95 10 180 80 T 350 80" 
        stroke="#FF4B4B" 
        strokeWidth="3" 
        fill="none"
      />
    </svg>
  )
}"""
    },
    
    # 2. Grid Stagger (inspirado em advanced-grid-staggering)
    {
        "intent_json": {
            "targets": ".grid-item",
            "sequence": [{
                "scale": [0, 1],
                "opacity": [0, 1],
                "duration": 800,
                "easing": "easeOutExpo"
            }],
            "stagger": {
                "grid": [10, 10],
                "from": "center",
                "axis": "xy"
            }
        },
        "target": "react_component",
        "code": """import React, { useEffect, useRef } from 'react'
import anime from 'animejs'

export default function GridStagger() {
  const gridRef = useRef<HTMLDivElement>(null)
  
  useEffect(() => {
    if (!gridRef.current) return
    anime({
      targets: gridRef.current.querySelectorAll('.grid-item'),
      scale: [0, 1],
      opacity: [0, 1],
      duration: 800,
      easing: 'easeOutExpo',
      delay: anime.stagger(50, {
        grid: [10, 10],
        from: 'center'
      })
    })
  }, [])
  
  return (
    <div ref={gridRef} className="grid" style={{display: 'grid', gridTemplateColumns: 'repeat(10, 1fr)', gap: '10px'}}>
      {Array.from({length: 100}).map((_, i) => (
        <div key={i} className="grid-item" style={{width: '30px', height: '30px', background: '#A4FF4F'}} />
      ))}
    </div>
  )
}"""
    },
    
    # 3. Mouse Follow (inspirado em animatable-follow-cursor)
    {
        "intent_json": {
            "targets": ".cursor-follower",
            "sequence": [{
                "translateX": "[[mouseX]]",
                "translateY": "[[mouseY]]",
                "duration": 800,
                "easing": "easeOutExpo"
            }]
        },
        "target": "react_component",
        "code": """import React, { useEffect, useRef } from 'react'
import anime from 'animejs'

export default function MouseFollower() {
  const followerRef = useRef<HTMLDivElement>(null)
  
  useEffect(() => {
    if (!followerRef.current) return
    const follower = followerRef.current
    
    const handleMouseMove = (e: MouseEvent) => {
      anime({
        targets: follower,
        translateX: e.clientX - 25,
        translateY: e.clientY - 25,
        duration: 800,
        easing: 'easeOutExpo'
      })
    }
    
    window.addEventListener('mousemove', handleMouseMove)
    return () => {
      window.removeEventListener('mousemove', handleMouseMove)
      anime.remove(follower)
    }
  }, [])
  
  return (
    <div 
      ref={followerRef} 
      className="cursor-follower"
      style={{
        position: 'fixed',
        width: '50px',
        height: '50px',
        borderRadius: '50%',
        background: '#FF4B4B',
        pointerEvents: 'none',
        zIndex: 9999
      }}
    />
  )
}"""
    },
    
    # 4. Text Splitting (inspirado em text/split-effects)
    {
        "intent_json": {
            "targets": ".char",
            "sequence": [{
                "translateY": [40, 0],
                "opacity": [0, 1],
                "rotateZ": [10, 0],
                "duration": 800,
                "easing": "easeOutExpo"
            }],
            "stagger": {
                "each": 30,
                "from": "first"
            }
        },
        "target": "react_component",
        "code": """import React, { useEffect, useRef } from 'react'
import anime from 'animejs'

export default function TextSplitEffect() {
  const textRef = useRef<HTMLDivElement>(null)
  
  useEffect(() => {
    if (!textRef.current) return
    const text = textRef.current.textContent || ''
    textRef.current.innerHTML = text.split('').map(char => 
      `<span class="char">${char === ' ' ? '&nbsp;' : char}</span>`
    ).join('')
    
    anime({
      targets: textRef.current.querySelectorAll('.char'),
      translateY: [40, 0],
      opacity: [0, 1],
      rotateZ: [10, 0],
      duration: 800,
      easing: 'easeOutExpo',
      delay: anime.stagger(30)
    })
    
    return () => anime.remove(textRef.current?.querySelectorAll('.char'))
  }, [])
  
  return <div ref={textRef} style={{fontSize: '3rem', fontWeight: 'bold'}}>Hello Animation</div>
}"""
    },
    
    # 5. Scroll Triggered (inspirado em onscroll-responsive-scope)
    {
        "intent_json": {
            "targets": ".scroll-item",
            "sequence": [{
                "translateY": [100, 0],
                "opacity": [0, 1],
                "scale": [0.8, 1],
                "duration": 1000,
                "easing": "easeOutExpo"
            }]
        },
        "target": "react_component",
        "code": """import React, { useEffect, useRef } from 'react'
import anime from 'animejs'

export default function ScrollTrigger() {
  const itemsRef = useRef<HTMLDivElement>(null)
  
  useEffect(() => {
    if (!itemsRef.current) return
    
    const observer = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          anime({
            targets: entry.target,
            translateY: [100, 0],
            opacity: [0, 1],
            scale: [0.8, 1],
            duration: 1000,
            easing: 'easeOutExpo'
          })
          observer.unobserve(entry.target)
        }
      })
    }, { threshold: 0.1 })
    
    const items = itemsRef.current.querySelectorAll('.scroll-item')
    items.forEach(item => observer.observe(item))
    
    return () => observer.disconnect()
  }, [])
  
  return (
    <div ref={itemsRef}>
      {Array.from({length: 5}).map((_, i) => (
        <div key={i} className="scroll-item" style={{height: '300px', margin: '50px 0', background: '#A4FF4F'}}>
          Item {i + 1}
        </div>
      ))}
    </div>
  )
}"""
    },
    
    # 6. Layered Transforms (inspirado em layered-css-transforms)
    {
        "intent_json": {
            "targets": ".layer",
            "sequence": [{
                "translateX": [-100, 0],
                "translateY": [50, 0],
                "rotateZ": [45, 0],
                "scale": [0.5, 1],
                "opacity": [0, 1],
                "duration": 1200,
                "easing": "easeOutElastic(1, .6)"
            }],
            "stagger": {
                "each": 150,
                "from": "first"
            }
        },
        "target": "react_component",
        "code": """import React, { useEffect, useRef } from 'react'
import anime from 'animejs'

export default function LayeredTransforms() {
  const layersRef = useRef<HTMLDivElement>(null)
  
  useEffect(() => {
    if (!layersRef.current) return
    anime({
      targets: layersRef.current.querySelectorAll('.layer'),
      translateX: [-100, 0],
      translateY: [50, 0],
      rotateZ: [45, 0],
      scale: [0.5, 1],
      opacity: [0, 1],
      duration: 1200,
      easing: 'easeOutElastic(1, .6)',
      delay: anime.stagger(150)
    })
    
    return () => anime.remove(layersRef.current?.querySelectorAll('.layer'))
  }, [])
  
  return (
    <div ref={layersRef} style={{position: 'relative', height: '400px'}}>
      {['#FF4B4B', '#A4FF4F', '#4B7BFF', '#FFB84B'].map((color, i) => (
        <div 
          key={i} 
          className="layer" 
          style={{
            position: 'absolute',
            width: '200px',
            height: '200px',
            background: color,
            top: i * 50,
            left: i * 50
          }}
        />
      ))}
    </div>
  )
}"""
    },
]

def add_advanced_samples():
    """Adiciona samples avançados ao dataset"""
    
    # Carrega samples existentes
    existing = []
    if SAMPLES_FILE.exists():
        with open(SAMPLES_FILE, 'r', encoding='utf-8') as f:
            for line in f:
                if line.strip():
                    existing.append(json.loads(line))
    
    print(f"📊 Samples existentes: {len(existing)}")
    
    # Salva backup
    if SAMPLES_FILE.exists():
        backup = SAMPLES_FILE.with_suffix('.jsonl.backup2')
        SAMPLES_FILE.rename(backup)
        print(f"💾 Backup: {backup}")
    
    # Combina e salva
    all_samples = existing + ADVANCED_SAMPLES
    with open(SAMPLES_FILE, 'w', encoding='utf-8') as f:
        for sample in all_samples:
            f.write(json.dumps(sample, ensure_ascii=False) + '\n')
    
    print(f"\n✅ Dataset atualizado!")
    print(f"   Total: {len(all_samples)} samples")
    print(f"   Novos: {len(ADVANCED_SAMPLES)} samples avançados")
    print(f"\n🎨 Técnicas adicionadas:")
    print(f"   - SVG path drawing")
    print(f"   - Grid stagger avançado")
    print(f"   - Mouse follow")
    print(f"   - Text splitting")
    print(f"   - Scroll triggered")
    print(f"   - Layered transforms")

if __name__ == "__main__":
    add_advanced_samples()

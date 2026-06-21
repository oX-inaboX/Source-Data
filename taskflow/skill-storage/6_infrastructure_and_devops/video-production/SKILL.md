---
name: video-production
description: "Produce videos: ASCII art video, Manim math animations, and p5.js creative coding. Use for any video generation from animated explainers to generative art."
version: 2.0.0
author: Hermes Agent (consolidated from ascii-video, manim-video, p5js)
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [video, animation, ascii, manim, p5js, generative, creative-coding]
---

# Video Production

Produce animated video content: ASCII art video, Manim math animations, and p5.js creative coding.

## §1 ASCII Video (ascii-video)

Convert video/audio to colored ASCII MP4/GIF.

### Modes
| Mode | Input | Output |
|------|-------|--------|
| Video-to-ASCII | Video file | ASCII recreation |
| Audio-reactive | Audio file | Generative visuals |
| Generative | Seed params | Procedural animation |
| Hybrid | Video + audio | Combined |

### Stack
Python + NumPy + SciPy + Pillow + ffmpeg. Single self-contained script per project.

### Pipeline
```
INPUT → ANALYZE → SCENE_FN → TONEMAP → SHADE → ENCODE
```

### Critical: Brightness
Use adaptive tonemap, never `canvas * N` multipliers:
```python
def tonemap(canvas, gamma=0.75):
    f = canvas.astype(np.float32)
    lo, hi = np.percentile(f[::4, ::4], [1, 99.5])
    if hi - lo < 10: hi = lo + 10
    f = np.clip((f - lo) / (hi - lo), 0, 1) ** gamma
    return (f * 255).astype(np.uint8)
```

### ffmpeg Pipe Deadlock
Never `stderr=subprocess.PIPE` with long-running ffmpeg — redirect to file.

## §2 Manim Math Animations (manim-video)

3Blue1Brown-style explainer videos.

### Prerequisites
Python 3.10+, Manim CE v0.20+, LaTeX (texlive-full), ffmpeg.

### Pipeline
```
PLAN → CODE → RENDER → STITCH → AUDIO → REVIEW
```

```bash
manim -ql script.py Scene1 Scene2  # draft (854x480 @ 15fps)
manim -qh script.py Scene1 Scene2  # production (1920x1080 @ 60fps)
```

### Color Palettes
| Palette | Background | Primary | Secondary | Accent |
|---------|-----------|---------|-----------|--------|
| Classic 3B1B | `#1C1C1C` | `#58C4DD` | `#83C167` | `#FFFF00` |
| Warm academic | `#2D2B55` | `#FF6B6B` | `#FFD93D` | `#6BCB77` |
| Neon tech | `#0A0A0A` | `#00F5FF` | `#FF00FF` | `#39FF14` |

### Design Rules
- **Geometry before algebra** — show shape first, equation second
- **Opacity layering** — primary 1.0, contextual 0.4, structural 0.15
- **Breathing room** — `self.wait()` after every key animation
- **Monospace fonts only** — Pango renderer breaks with proportional fonts
- **Raw strings for LaTeX** — `MathTex(r"\frac{1}{2}")`

## §3 p5.js Creative Coding (p5js)

Browser-based generative art, interactive visualizations, and motion graphics.

### Modes
| Mode | Input | Output |
|------|-------|--------|
| Generative art | Seed/proc | Visual composition |
| Data visualization | Dataset | Interactive charts |
| Interactive | User input | Mouse/keyboard-driven |
| Animation | Storyboard | Timed sequences |
| 3D scene | Concept | WebGL geometry |
| Audio-reactive | Audio | Sound-driven visuals |

### Stack
Single HTML file with p5.js 1.11.3 (CDN). No build step.

### Critical Implementation
```javascript
p5.disableFriendlyErrors = true;  // 10x performance
pixelDensity(1);                   // prevent retina overdraw

function setup() {
  createCanvas(1920, 1080);
  randomSeed(CONFIG.seed);
  noiseSeed(CONFIG.seed);
  colorMode(HSB, 360, 100, 100, 100);
}
```

### Performance
- Use `Math.*` instead of p5 wrappers in hot loops
- `beginShape(POINTS)` for thousands of particles
- `createGraphics()` offscreen buffers for layering
- Never `console.log()` inside `draw()`

### Export
```javascript
function keyPressed() {
  if (key === 's') saveCanvas('output', 'png');
  if (key === 'g') saveGif('output', 5);
}
```

### Color
Always use `colorMode(HSB)` for generative art — hue rotation, desaturation, darkening are intuitive.


## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.

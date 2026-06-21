---
name: ascii-art-tools
description: "ASCII art generation: text banners (pyfiglet), cowsay, boxes, image-to-ascii, and ASCII video production. Use for terminal art, banners, and animated ASCII output."
version: 2.0.0
author: Hermes Agent (consolidated from ascii-art, ascii-video)
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [ascii, art, banners, terminal, video, animation]
---

# ASCII Art Tools

Generate ASCII art: text banners, character art, and animated ASCII video.

## §1 Text Banners (pyfiglet)

```bash
pip install pyfiglet --break-system-packages -q
python3 -m pyfiglet "TEXT" -f slant
python3 -m pyfiglet --list_fonts  # 571 fonts
```

### Recommended Fonts
| Style | Font | Best for |
|-------|------|----------|
| Clean/modern | `slant` | Headers |
| Bold/blocky | `doom` | Titles |
| Big/readable | `big` | Banners |
| Compact | `small` | Subtitles |
| Cyberpunk | `cyberlarge` | Tech themes |

### No Install? Use the API:
```bash
curl -s "https://asciified.thelicato.io/api/v2/ascii?text=Hello&font=Slant"
```

## §2 Cowsay

```bash
sudo apt install cowsay -y
cowsay "Hello World"
cowsay -f tux "Linux rules"
cowsay -l  # list characters
```

Eye modifiers: `-b` (borg), `-d` (dead), `-g` (greedy), `-s` (stoned), `-w` (wired)

## §3 Boxes

```bash
sudo apt install boxes -y
echo "Hello" | boxes -d stone
echo "Hello" | boxes -d cat
boxes -l  # list 70+ designs
```

Combine: `python3 -m pyfiglet "TEXT" -f slant | boxes -d stone`

## §4 Image to ASCII

```bash
# ascii-image-converter (recommended)
sudo snap install ascii-image-converter
ascii-image-converter image.png -C  # color
ascii-image-converter image.png -d 60,30  # dimensions

# jp2a (lightweight, JPEG only)
sudo apt install jp2a -y
jp2a --width=80 image.jpg
```

## §5 Pre-Made ASCII Art

```bash
# From ascii.co.uk
curl -s 'https://ascii.co.uk/art/cat' -o /tmp/ascii_art.html
# Then extract from <pre> tags with Python

# GitHub Octocat
curl -s https://api.github.com/octocat

# QR Code
curl -s "qrenco.de/Hello+World"

# Weather
curl -s "wttr.in/London"
```

## §6 ASCII Video Production

Convert video/audio to colored ASCII MP4/GIF.

### Modes
| Mode | Input | Output |
|------|-------|--------|
| Video-to-ASCII | Video file | ASCII recreation |
| Audio-reactive | Audio file | Generative visuals |
| Generative | Seed params | Procedural animation |

### Stack
Python + NumPy + SciPy + Pillow + ffmpeg. Single self-contained script.

### Pipeline
```
INPUT → ANALYZE → SCENE_FN → TONEMAP → SHADE → ENCODE
```

### Critical: Brightness
Use adaptive tonemap, never `canvas * N`:
```python
def tonemap(canvas, gamma=0.75):
    f = canvas.astype(np.float32)
    lo, hi = np.percentile(f[::4, ::4], [1, 99.5])
    if hi - lo < 10: hi = lo + 10
    f = np.clip((f - lo) / (hi - lo), 0, 1) ** gamma
    return (f * 255).astype(np.uint8)
```

### Creative Standards
- First-render excellence — visually striking without revision
- Go beyond reference vocabulary — combine, modify, invent
- Dense, layered, considered — never flat backgrounds
- Cohesive aesthetic — shared color temperature, consistent motion


## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.

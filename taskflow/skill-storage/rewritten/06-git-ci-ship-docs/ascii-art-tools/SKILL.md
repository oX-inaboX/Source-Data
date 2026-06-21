---
name: ascii-art-tools
description: ASCII art generation: text banners (pyfiglet), cowsay, boxes, image-to-ascii, and ASCII video production. Use for terminal art, banners, and animated ASCII output.
---

# ASCII Art Tools

## §1 Text Banners (pyfiglet)

```bash
pip install pyfiglet --break-system-packages -q
python3 -m pyfiglet "TEXT" -f slant
python3 -m pyfiglet --list_fonts  # 571 fonts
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



## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.

---
name: muapi-social-media-video
description: Brand-aware social media video creator. Reads brand-identity.md, ICP.md, and messaging.md to write a post/storyboard, craft an optimized Seedance 2.0 Director prompt, generate reference frames with the best available image model, and produce platform-ready video.
---

# Social Media Video Creator

## Platform Specs

| Platform | Format | Aspect | Duration | Notes |
|:---|:---|:---|:---|:---|
| Instagram Reels | Vertical | 9:16 | 10–15s | Hook in first 1s |
| Instagram Feed | Square | 1:1 | 10s | Static-feel works well |
| TikTok | Vertical | 9:16 | 10–15s | High energy, fast cuts |
| YouTube Shorts | Vertical | 9:16 | 15s | Max quality |
| LinkedIn | Landscape | 16:9 | 10–15s | Professional tone |
| Twitter/X | Landscape | 16:9 | 10s | Punchy, direct |
| YouTube (long) | Landscape | 16:9 | 15s | Cinematic, slow builds |
| Pinterest | Portrait | 4:3 | 10s | Lifestyle-forward |

> **Tier note:** Use `--tier global` or `--tier vip` for `1:1` and `21:9` formats. Chinese tier supports only 16:9, 9:16, 4:3, 3:4.

---

## Prompt Quality Checklist

Before finalizing the Seedance prompt, verify:

- [ ] Scene environment is physically specific (not "nice background")
- [ ] Camera movement named explicitly (dolly in, orbit, drone flythrough, FPV, etc.)
- [ ] Lighting described technically (volumetric god rays, rim lighting, soft diffused, etc.)
- [ ] Subject/product described with visual specifics from brand-identity.md
- [ ] Sound direction included (even one line)
- [ ] Timecodes used for 10s+ videos
- [ ] `@image1` etc. referenced if images are provided
- [ ] Brand CTA or tagline included in final seconds
- [ ] No vague adjectives ("amazing", "beautiful", "stunning") — replaced with technical terms

---

## Example: Full Workflow

**User**: "Make an Instagram Reel for our cold brew coffee brand, drone shot, premium feel"

**Step 1 — Brand read**: Read `brand-identity.md` (minimalist packaging, dark roast, black + gold palette), `ICP.md` (urban professionals 25–40, values quality), `messaging.md` ("Precision Brewed. Zero Compromise.")

**Step 2 — Storyboard**:
```
0–2s:  Drone descends over rooftop terrace at sunrise, fog below.
2–5s:  Drone swoops down toward coffee cup on white marble, steam rising.
5–9s:  Close-up orbit of bottle, specular gold highlights, ice cubes.
9–11s: Product settles, black screen fades in: "Zero Compromise." + logo
Sound: Minimal lounge beat, coffee pour sound effect at 5s.
```

**Step 3 — Seedance Director Prompt**:
```
0–2s: Cinematic aerial drone shot. Camera descends at 30° angle toward a rooftop terrace at sunrise.
Golden hour atmosphere, San Francisco bay fog below horizon. Gimbal-stabilized smooth descent.
2–5s: Drone rapidly closes toward a glass of cold brew coffee on white marble.
Steam curling upward. Macro lens approach. Caustic light patterns on wet glass surface.
5–9s: Slow precision orbit around cold brew bottle. Black matte label with gold embossed text catching
specular highlights. Ice cubes with subsurface light scattering. Commercial macro aesthetic.
9–11s: Static product hero shot. Letterbox crop, deep focus, black fade in from sides.
Sound: Minimal ambient beat, single piano note, coffee liquid sound effect at 5s mark.
Maintain cinematic color grade — deep blacks, warm gold midtones throughout.
```

**Step 4 — Generate reference**: `google-imagen4-ultra` → cold brew bottle product shot (9:16)

**Step 5 — Generate video**:
```bash
bash library/social/social-media-video/scripts/run-social-video.sh \
  --prompt "0–2s: Cinematic aerial drone shot..." \
  --platform instagram \
  --camera drone \
  --mode i2v \
  --file media_outputs/coldbrew_ref.jpg \
  --duration 11 \
  --tier global \
  --view
```

---

## Common Mistakes to Avoid

1. **Reading brand files and ignoring them** — the storyboard must visually match the brand palette and tone.
2. **Generic prompts** — "a nice video of a product" produces generic output. Every token must direct.
3. **Wrong tier for aspect ratio** — 1:1 and 21:9 require `--tier global` or `--tier vip`.
4. **Forgetting sound** — Seedance generates audio. Direct it, or you get random results.
5. **FPV with static subject** — FPV requires continuous motion in the scene. Pair with movement-rich environments.
6. **Drone without establishing shot** — drone works best when it resolves INTO something (a product, a scene, a subject).
7. **Too many scene changes in 5s** — match complexity to duration. 5s = 1 beat. 15s = 3–4 beats.



## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.

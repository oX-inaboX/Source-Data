---
name: hodgeywood-studio
description: "Hodgeywood Studio production system — AI micro-drama anthology pipeline for Grudge Nudges, How We Met, and future channels. DNA-first content architecture with Gen-Play output format."
version: 0.1.0
author: Hermes Agent (for James Hodge / Ox)
license: Proprietary — Hodgeywood Studio
metadata:
  hermes:
    tags: [production, studio, micro-drama, dna, gen-play, video-pipeline]
    category: creative
---

# Hodgeywood Studio Production System

Hodgeywood Studio builds AI-generated micro-drama anthology content. Two launch channels: **Grudge Nudges** (petty revenge stories) and **How We Met** (origin stories). Future channels in development.

## Core Philosophy

- **Everything expendable until proven otherwise.** No attachment to prior implementations. Rebuild from decision inward.
- **DNA is the source of truth.** Character DNA → Gen-Play → Images → Video → Episode. Each stage is trued to the previous.
- **Holy Shit Factor is non-negotiable.** Diabolical, barely sane, real relatable people. Not boring.
- **Final approval rests with the owner.** No rubber stamp. Every line passes his checks.

## Stone-Based Task System

Tasks are tracked by milestone type:
- **Guidestones** — small task checkpoints, few hours or less
- **Milestones** — 1 major goal per day, large process running 1 in a row
- **Tombstones** — wins that matter: episode locked, first posts live, first revenue dollar
- **Skipstones** — session open/close standups (pulse check)

## The Pipeline

**CRITICAL SEQUENCE — do not skip steps:**

```
EPISODE VIBE (rough one-paragraph seed from owner)
    ↓
STORY ARCHITECT (agent) → SCREENPLAY (with scene headings, action blocks,
    character dialogue, LIGHT SETTINGS per scene, runtime per scene)
    ↓
OWNER REVIEW / APPROVE screenplay
    ↓
VISUAL DIRECTOR (agent) → GEN-PLAY (prompt booklet: characters, locations,
    camera angles, lighting K-values, film stock notes per shot)
    ↓
CINEMATOGRAPHER QA (agent reviews technical execution)
    ↓
OWNER REVIEW (DRAFT Gen-Play) — Holy Shit Factor check
    ↓
REVISION EDITOR (agent) → REVISED DRAFT
    ↓
LOCKED GEN-PLAY → Asset Manager → IMAGE PIPELINE → VIDEO PIPELINE → POST
```

This sequence mirrors real Hollywood workflow: script is king, technical execution follows.
The screenplay must include light settings — this is what gets translated into the Gen-Play's
photometric instructions. Gen-Play is the prompt booklet, not the story itself.

**Old/deprecated pipeline (DNA-first direct-to-Gen-Play) is deprecated.**

## Screenplay Format

The screenplay bridges story and Gen-Play. It must include:
- Scene headings (INT./EXT. LOCATION - TIME)
- Action blocks (what happens, present tense)
- Character dialogue (narrator voice + character voices)
- **Light settings per scene** — Kelvin values, named lighting setups (Rembrandt, butterfly,
  negative fill, etc.), atmospheric modifiers
- Brief scene summaries for structure pacing
- Runtime per scene to hit target episode duration (60-90s per episode for Grudge Nudges)

The screenplay is human-readable. The Gen-Play is machine-readable. They are different documents.

## Gen-Play Format

The Gen-Play is the linchpin output — a supped-up screenplay readable by AI video models. It includes:
- Character introductions with full DNA descriptors
- Location intros with lighting/soundscape notes
- Scene-by-scene shot lists with camera movement notation
- Dialogue with parentheticals
- Film direction notes specific to AI generation (lens specs, Kelvin temps, film stock codes)

This is the term Phoenix wants to coin as an industry standard.

## Channel Format Strategy

Each channel has its own consistent feeling/undertone/style. Formats stay consistent across channels.
See `references/channel-format-strategy.md` for full format options and the decision framework.

## 8-Gene Grudge DNA Structure

Each grudge story is built from 8 genes:
1. **Context** — where the grudge takes place (workplace, neighbor, family)
2. **Motive** — why the grudge exists
3. **Escalation Trigger** — what pushes the grudge forward
4. **Plan Pattern** — how the revenge is conceived
5. **Execution Tactic** — the specific revenge move
6. **Consequence Type** — what happens as a result
7. **Moral Color** — who is right/wrong/grey
8. **Tone Curve** — pacing of the story (slow_burn, rapid_fire, etc.)

Each gene needs 200+ options with micro-details. Depth scoring algorithm with ≥70 threshold.

## Character DNA Schema

Rich character archetypes with:
- Full bio with specific, funny, memorable details (not generic)
- Appearance prompts for AI image generation
- Voice profiles with TTS engine IDs and velocity/style notes
- Archetype categorization (Tyrant, Avenger, Chaos Agent, Oblivious Offender, etc.)
- Allowed location types for continuity
- Niche tags for algorithmic discoverability

## Folder Structure

```
channels/                          ← canonical source of truth (never regenerated carelessly)
  grudge_nudges/
    channel_bible.json
    dna/characters/               ← one JSON per character, named by CHR-uuid
    dna/places/                   ← one JSON per location, named by PLC-uuid
    episodes/                     ← canonical episode scripts/plots
  how_we_met/
    ...
production/                       ← per-episode working output (regenerated each run)
  grudge_nudges/
    001/
      master_production_dna.json
      character_dna.json
      place_dna.json
      script.json
      visual_specs.json
      ...
```

## Critical Constraints

- **Free or near-free only.** $0 cashflow. No budget for paid tools.
- **Gemini 3.1 Pro paid** is the primary model. Chunk large prompts.
- **User does not code.** Prompts and vibes. Everything must work from that constraint.
- **JSON is a known pain point.** Build validation at every stage.
- **163 attributes are ALL must-have from day 1.** Not "nice to have later."

## Workflow Phases

### Phase 0 — DNA Foundation
- Character DNA schema (163 attributes, prioritized for Grudge Nudges)
- Place DNA schema
- Episode DNA schema
- `cborn.py` — validate and write canonical DNA from JSON inputs
- `revise.py` — prompt Gemini for improvements, loop until perfect

### Phase 1 — Screenplay (Story → Script)
- Screenplay template with scene headings, action blocks, light settings per scene
- `screenplay_from_vibe.py` — Gemini 3.1 Pro generates screenplay draft from episode vibe
- Owner reviews and approves screenplay before Gen-Play begins
- Screenplay must include Kelvin values, named lighting setups, atmospheric modifiers per scene

### Phase 2 — Gen-Play (Script → Prompt Booklet)
- `GEN_PLAY_SCHEMA.json` defining the strict JSON format
- `genplay_from_screenplay.py` — Visual Director translates screenplay into Gen-Play
  (camera angles, lens specs, K-values, film stock codes per shot)
- Cinematographer QA pass
- Owner reviews DRAFT Gen-Play (Holy Shit Factor check)
- Revision Editor produces REVISED DRAFT
- Locked Gen-Play becomes source of truth for production

### Phase 3 — Image Pipeline
- `image_prompts_from_genplay.py` — extract visual needs, generate Flux.1/etc prompts per frame
- LoRA character training for recurring characters (see channel-format-strategy.md)
- `truimage.py` — compare generated image to Gen-Play description, output specific corrections

### Phase 4 — Video Pipeline
- `video_from_stills.py` — locked image sequence + Gen-Play → video via chosen tool
- I2V workflow (image-to-video) with reference anchoring — NEVER pure T2V for character scenes
- `truevideo.py` — validate video against Gen-Play + images, output correction notes

### Phase 5 — Post and Monetize
- `format_chopper.py` — chop locked episode into TikTok/Shorts/Reels specs
- ElevenLabs voice + sync.so lip-sync
- Suno music underscore
- OpusClip captions + typography
- Postiz scheduling integration

## Related Skills

- `creative/humanizer` — strip AI patterns from generated content when needed
- `software-development/plan` — write implementation plans before building

## Verification

> **ANTI-RATIONALIZATION RULE:** Do not output a success flag until the verification step explicitly passes.

- [ ] Task outputs conform exactly to the required specification.

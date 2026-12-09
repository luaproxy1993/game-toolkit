---
name: gdd-generator
description: "Generate a complete high-precision Game Design Document from a single sentence idea. Use when the user wants a full GDD, game design document, character prompts, asset prompts, or to turn any game concept into the detailed Dusk Motel-level format."
type: workflow
lifecycle: active
---

# GDD Generator — One Sentence to Full Precision Document

Turn any one-sentence game idea into a complete, production-ready Game Design Document at the same depth as the Dusk Motel example.

## When to Use

- User gives a short game idea and asks for a GDD, design doc, or full proposal
- User wants Character.AI-level character prompts for an RPG or narrative game
- User asks to expand a concept into acts, systems, choices, assets, and prompts
- User wants the document in TXT, MD, or PDF

## Core Workflow

1. **Extract the seed**
   - Capture the one-sentence idea exactly.
   - Infer genre, tone, and primary fantasy if not stated.
   - Ask only if a critical pillar is missing (player fantasy, core tension, or setting). Otherwise proceed.

2. **Generate the full document** using the structure in `references/gdd-template.md`.
   - Always include deep character sheets (see `references/character-prompt-standard.md`).
   - Always include scene asset lists + ready-to-use image generation prompts.
   - Always include main plot + side branches + key choice points.
   - Always include systems that create meaningful player agency.

3. **Output formats**
   - Default: deliver a clean `.md` and a pure `.txt` version.
   - On request: also generate a PDF.
   - Place all files in `/workspace/artifacts/`.

4. **Quality bar**
   - Characters must have background, voice, current situation awareness, private goals, and a drop-in System Prompt.
   - Every major location must have a generation prompt.
   - Choices must create trade-offs, not just flavor.
   - The document must be usable both as a human design reference and as AI roleplay fuel.

## Required Sections (Always Generate)

- Overview & Logline
- Core Pillars
- Narrative Structure (Acts / Chapters + Side Branches)
- Key Choices & Branching
- Core Systems
- Endings
- Scene Design & Asset List
- Asset Generation Prompts (scenes + characters)
- Deep Character Prompts (full sheets + System Prompt blocks)
- Usage Notes for AI Roleplay

## References

- Full structural template: `references/gdd-template.md`
- Character depth standard: `references/character-prompt-standard.md`
- Example quality bar (Dusk Motel condensed): `references/dusk-motel-example.md`

## Output Rules

- Write in the language the user is using (Chinese or English).
- Keep tone professional and precise.
- Do not pad with generic advice. Every sentence should be specific to the idea.
- When generating character System Prompts, make them immediately usable in Character.AI, SillyTavern, or similar.

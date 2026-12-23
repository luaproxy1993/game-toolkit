# Pxl Pixel Art

Source: https://github.com/crsolver/claude-pxl — MIT, about 790 stars, v0.1.0, commit `21fee41` (2026-10-15). Skill: `pxl-pixel-art`. Pixel art as code: a compact JavaScript DSL (`.px.js`) that renders PNGs, upscaled grid previews, ASCII views with rulers, sprite sheets and animations, with a live browser preview (`pxl serve`) that replays the painting steps on save. Needs Node 22.18 or later; no install step. The DSL avoids writing pixels twice: mirroring (`mx`), auto-outline, palette-swap variants, reusable `_parts`, primitives, brushes with `scatter`, tilemaps, ramps for `shade`/`light`, and glow.

Rule. Use it when pixel art (sprites, characters, items, tiles, icons, scenes, sheets) should be drawn and iterated as code, and the source file must stay editable. Write half of anything symmetric and let `outline` draw outlines; recolors are `base` + `swap`; repeated details are parts + `stamp`. Build with `--only` while iterating, look at `out/_preview/<name>.png`, and fix with small edits. No filler noise: every mark on a surface needs a cause you could name (plank lines, stain streaks, rust runs); flat color beats random speckle.

It sits beside code-drawn routes such as [pixelfx](pixelfx.md) (effects), [pixelcore](pixelcore.md) (lit, layered scenes and loops) and [ink studio](ink-studio.md) (pixel splats); pxl is the hand-authored sprite and tileset DSL.

Leave. Do not vendor the DSL, `bin/`, examples or references into this repo; they stay upstream and in the shared skill library. Read `lighting.md` only when a scene needs dynamic lights. Pin a commit hash.

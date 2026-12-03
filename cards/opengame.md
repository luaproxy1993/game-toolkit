# OpenGame

Source: https://github.com/nexu-io/opengame — Apache-2.0, about 5.2k stars, pushed 2026-12-03. A local game studio with a web Studio, a local MCP and a template library. The `opengame` skill is a 33-line router to that Studio and MCP; installing the skill alone does not make a game.

Rule. Keep two ideas.

Template remix. A verified game skeleton (controls, collision, tuning tables, test hooks) is kept separate from theme, art style, characters and assets. A remix derives an independent, editable draft that inherits the verified controls, numbers and test hooks; a re-style keeps the proven physics feel and win/lose loop and swaps world, characters, art and music. Do not rebuild a working loop from a blank prompt when a verified template can be re-skinned.

Quality loop before "ready". Five stages, in order: (1) static checks and a 50-tick logic smoke test, with per-frame logic under 5 ms; (2) three-tier headless number simulation: a standard route reaches a real win, a weak route struggles, an idle route fails on its own; (3) headless Chrome play with real keyboard, mouse and touch scripts, checking feel, 390×844 portrait layout, asset loading, and zero console or network errors; (4) an isolated canvas cover capture, 1280×720 or 720×1280; (5) three 5-second gameplay clips merged into a trailer of about 19 seconds. Technical validation, automated playtesting and human acceptance stay separate.

It sits beside [novel to game](novel-to-game.md) as another way to make a finished build prove itself by being played. It does not replace [world-ship-qa](https://github.com/luaproxy1993/world-ship-qa) or the [one-sentence pipeline](one-sentence-pipeline.md).

Leave. Do not vendor the upstream source, Studio, MCP server or templates into this repo. Do not copy its publishing and monetization claims. The local Studio needs Git LFS and Node 22.18 or later; do not set it up unasked.

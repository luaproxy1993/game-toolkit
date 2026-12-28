# Pixelart Studio Engine

Source: https://github.com/LegoFighter/pixelart-studio-engine — The Unlicense (public domain; third-party parts keep their own licences, see `THIRD-PARTY.md`). Version `0.1.0-alpha`. Commit `1f88c0359e4aa0a5034e441e30bb87b3053aba75` (2026-12-27). Homepage https://pixelart.studio . No `SKILL.md`: the engine documents itself through its MCP `guide` tool and `docs/lua.md`. It is a 2D pixel game engine and harness: a coding AI writes the game in Lua over MCP, the engine runs it, shows it, and packs it for Linux, Windows and the web.

Rule. Use it as an optional 2D pixel game runtime when a coding AI should drive the whole edit, run, screenshot, self-play and package loop itself. The binary serves a local MCP server with `--mcp` (17 tools, including `guide`, `rules`, `design`, `read`, `write`, `shot`, `play` for AI self-play through `game.agent`, `compare_game` and `itch`). The runtime is Rust + Lua 5.4 with a software rasterizer at a fixed 60 Hz, a 2:1 isometric depth buffer (`gfx.depth`), one shared named palette, day/dusk/night lighting, and built-in juice, particle, dialogue and synthesized-audio recipes. Headless frames come from `pxs-player --shot`; `--sprites` writes sprite sheets for Godot or Aseprite; exports target Linux, Windows and Web (WASM).

It does not replace [pixelcore](pixelcore.md) (xikhar's WebGL2 deferred-light procedural pixel scenes), [nb3 pixel character craft](nb3-pixel-character-craft.md) or [pixelfx](pixelfx.md) (sprite and effect assets). Those stay the asset and visual routes; this card fills the full MCP edit/run/screenshot/self-play/package engine loop.

Leave. Do not vendor its source into `game-toolkit` and do not wrap it as a `SKILL.md`; its MCP `guide` and `docs/lua.md` already self-document. Caveats:

- Early alpha: the repository was created on 2026-12-25, about three days before this card, and the README says things change and some do not work yet.
- No macOS export yet: `scripts/build-macos.sh` exists but the README says it has not been run on a Mac.
- Building from source needs Rust 1.95 or newer, a C compiler and, on Linux, ALSA headers; use a prebuilt binary from https://pixelart.studio/engine/download if that toolchain is not available.
- The sprite sheet and `.pxm` model generator is closed and server-side (the pixelart.studio Go backend, not in this repository). A game can draw everything in Lua instead.
- Its bundled Lua `pixelcore` library (`require("pixelcore")`) shares a name with our unrelated xikhar `pixelcore` skill, and `pixelart.studio` is unrelated to our `pixel-art-studio` skill. Pin the commit hash.

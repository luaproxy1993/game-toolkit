> **所有游戏 / Demo 子机器人开工前必读 · Read before building any game or demo: [AGENT_STANDARD.md](AGENT_STANDARD.md)** — 游戏与 Demo 制作统一规范 · Agent Standard（强制前置检索 → 从 GitHub 引用 Skills / Cards → 开工前四问 → 五步闭环与视觉验收门禁 → 交付后反哺）。

# game-toolkit

> AI 游戏范式参考库 · A public, human- and Agent-queryable reference library of game **templates**, composable **modules**, **skills & cards**, and battle-tested **pitfalls**.

## 四个支柱 · Four pillars

| 支柱 | 内容 | 入口 |
| --- | --- | --- |
| **Templates 范例模板库** | 近期做出的可玩 demo，按范式分组：叙事 / 角色卡转游戏、街机 / 竞速 / 动作、体素 / FPV / 模拟、陪伴 / Three.js 数字人、手机竖屏 / 小红书小工具 | [templates/](templates/README.md) |
| **Modules 可组合模组** | 可跨模板外挂的能力：3DGS 空间舞台、SBS 透明角色待机、体素实例化 + 烘焙 AO、HD-2D 广告牌精灵、手机竖屏与小红书壳、单文件 / 小红书打包、本地存档与用量账本 | [modules/](modules/README.md) |
| **Skills & Cards** | 第一方生产管线 skills，以及从 GitHub 精选方案沉淀的决策卡 | [skills/](skills/README.md) · [cards/](cards/) |
| **Pitfalls 踩坑库** | 按症状速查的实战踩坑与五步黄金流程 | [pitfalls/](pitfalls/README.md) |
| **index.json（给 AI Agent）** | 机器可读索引，列出全部 templates / modules / pitfalls / cards / skills | [index.json](index.json) |

## 开工前四问 · Pre-build intake

玩家往 AI 游戏平台丢进任何素材时，Agent 先查 [`index.json`](index.json) 和 [`templates/`](templates/README.md)，匹配最接近的模板和可组合模组，**在动手制作之前**先告诉玩家四件事：

1. **长什么样**（`visual_anchor`）：匹配模板的视觉锚点，附在线试玩或实机截图。
2. **怎么玩**（`gameplay_loop` + `modules`）：核心玩法循环，以及要拼上哪些模组。
3. **多少消耗**（`estimated_cost`）：大致素材数量、模型 / 媒体生成调用次数、制作时长档位。
4. **实际效果**（`expected_outcome`）：目标帧率、包体大小、手机竖屏适配，以及先交付的最小可玩白模切片。

玩家确认后，先出实机截图和最小白模切片，点头后再上满血美术。

---

以下为原有说明，保持不变。

# game-toolkit

Rules kept after looking on GitHub, for the agent that makes games in this account.

Before inventing a system, read `cards/`. If nothing covers the job, search GitHub, keep the best licensed solution as a new card, and push it here. A card is the decision. The link is the code.

The standing rule is `SKILL.md`. It is also installed at `~/.grok/skills/game-github-toolkit`.

Already on this account, and not recopied here:

- [rpg-campaign-maker](https://github.com/luaproxy1993/rpg-campaign-maker) — one sitting from a campaign slice or a book
- [world-bible](https://github.com/luaproxy1993/world-bible) — the world the campaigns sit on
- [world-bible-pack](https://github.com/luaproxy1993/world-bible-pack) — portraits, map, places, props
- [my-game-design-director](https://github.com/luaproxy1993/my-game-design-director) — this author's scene, quest, and play judgments

## Cards

- [dialogue](cards/dialogue.md) — Ink, Yarn Spinner, or the small graph we already run
- [genre shape](cards/genre-shape.md) — one primary paradigm, primitives stay in their own skills
- [fun](cards/fun.md) — a design note is not evidence; play, then score
- [experience loop](cards/experience-loop.md) — four lines before code; a liked screenshot is not evidence
- [studio roles](cards/studio-roles.md) — a role writes its decision; the art director does not draw
- [content writes](cards/content-writes.md) — dry-run, one pack, leave the other pack's bytes alone
- [one sentence to production](cards/one-sentence-pipeline.md) — eight steps, sixteen skills; conductor still open
- [novel to game](cards/novel-to-game.md) — a novel as source: cited bible, then six play checks
- [opengame](cards/opengame.md) — template remix and a five-stage quality loop before ready
- [ink studio](cards/ink-studio.md) — code-sculpted pixel splats; turn, stats, regenerate frames
- [pixelcore](cards/pixelcore.md) — lit, layered pixel art on a deferred-light engine; plan, look rounds, handover
- [nb3 pixel character craft](cards/nb3-pixel-character-craft.md) — NB3 style starter, CC0 mannequin stamp, lossless extract and auto-mirror into a fixed-grid spritesheet
- [pixelfx](cards/pixelfx.md) — code-drawn pixel effects; find an existing effect, recolor, render, look, refine
- [agent sprite forge](cards/agent-sprite-forge.md) — five image-model skills for sprites, video-to-sprite animation, maps, media routes, and code art only on request
- [game character sprites](cards/game-character-sprites.md) — native 32/64/128 fixed-cell character sheets; sizes are a hard deliverable
- [pxl pixel art](cards/pxl-pixel-art.md) — pixel art as an editable JS DSL; mirror, outline, swap, stamp
- [chinese humanizer skills](cards/chinese-humanizer-skills.md) — four Chinese de-AI-tone edits; facts and voice first; lieflat is non-commercial
- [copywriting](cards/copywriting.md) — English page copy; diagnose first, support every claim
- [blender agent 3d production](cards/blender-agent-3d-production.md) — agent-driven Blender: rules and checks before modeling, render-look-fix loop, coarse-to-fine render
- [photo to 3dgs](cards/photo-to-3dgs.md) — one still photo to a 60 fps Three.js + 3DGS lookdev scene: offline ML bake, six pass checks, deterministic MP4 loop with stereo audio
- [web 3d diorama](cards/web-3d-diorama.md) — MIT browser 3D miniature from existing GLB: GLB contract check, offline FNSP surface bake, pixel-snapped orthographic camera, browser acceptance
- [somewhere in the clouds](cards/somewhere-in-the-clouds.md) — MIT Three.js WebGPU + TSL agent harness: section contracts, autopilot captures, `./dev gate`, asset provenance
- [swingverse](cards/swingverse.md) — MIT Three.js 0.180 rope-swinging city: custom GLSL, Web Worker districts, offline synthesized MP3, Cloudflare Worker
- [astra web game patterns](cards/astra-web-games-patterns.md) — game.rpcx.io survey: TokenGremlin packed Blender builds, Eclipse Tokyo checks (ideas only), 长风, Parallax, Knights on Bikes, Starglade
- [guizang game skill](cards/guizang-game-skill.md) — AGPL-3.0 phased browser 3D action game skill from Fable 5.2, single HTML; not 长风
- [playertwo skills](cards/playertwo-skills.md) — MIT PlayerTwo agent skills (45) and playable portfolio; craft skills reusable, platform skills tied to PlayerTwo
- [kevintngo game skills](cards/kevintngo-game-skills.md) — inkloop Rune (MIT), Paper City room and game dev guide (no explicit licence)
- [pixelart studio engine](cards/pixelart-studio-engine.md) — Unlicense 2D pixel game engine driven by a coding AI over local MCP: Lua at 60 Hz, headless shots, AI self-play, Linux/Windows/Web packaging; early alpha, no macOS export yet
- [gamedev skills](cards/gamedev-skills.md) — Apache-2.0 collection of 82 game skills + 1 router across 12 engines; cherry-pick web-game-playtest, game-loop and game-ai, consult the rest on demand

## One sentence to production

A path from one sentence to a narrative world at Barovia production quality (not Barovia content). Sixteen skills, in eight steps. The count does not include Godot engine-module skills.

Three skills already have their own repos and are not recopied here: [rpg-campaign-maker](https://github.com/luaproxy1993/rpg-campaign-maker), [world-bible](https://github.com/luaproxy1993/world-bible) (`core-rule-book`), and [world-bible-pack](https://github.com/luaproxy1993/world-bible-pack).

The other twelve live in [`skills/`](skills/). See the [pipeline card](cards/one-sentence-pipeline.md) for which skill fires in which step.

`one-sentence-conductor` is not written yet. Do not use `game-maker-pipeline` as a stand-in.

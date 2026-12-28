# 游戏与 Demo 制作统一规范 · Agent Standard

> 适用于所有制作游戏、可玩 Demo、Doki 作品或游戏相关 Skill 的 Agent / 子机器人。
> **在开始任何游戏或可玩 Demo 之前，必须先读完本规范，并完成第 0 节的前置检索。**
>
> For every agent or sub-bot that builds a game, playable demo, Doki title, or game-related skill.
> **Read this standard and complete the Section 0 lookup BEFORE starting any game or playable demo.**

规范仓库 · Canonical repo: https://github.com/luaproxy1993/game-toolkit
机器可读索引 · Machine-readable index: https://github.com/luaproxy1993/game-toolkit/blob/main/index.json

---

## 0. 强制前置检索 · Mandatory Pre-Build Lookup

开工前先拉取 / 阅读 `luaproxy1993/game-toolkit`（`git clone` / `git pull`，或直接读取 GitHub 上的文件）。
Always fetch or read `luaproxy1993/game-toolkit` first.

| 入口 | 内容 | 要求 |
| --- | --- | --- |
| [`index.json`](index.json) | 机器可读总索引：18 templates、7 modules、5 pitfalls、30 cards、16 skills，以及开工前四问 `pre_build_intake` | 先读它，再按需跳转 |
| [`templates/`](templates/README.md) | 已验证可玩的范例模板，按范式分组 | **先复用或 Remix 最接近的成熟范式，不要从零开始造** |
| [`modules/`](modules/README.md) | 已验证、可跨模板拼接的能力模组 | 能拼就拼，不要重写 |
| [`pitfalls/`](pitfalls/README.md) | 按症状速查的踩坑库与五步黄金流程 | **写代码前**先按症状和目标平台排查 |

`modules/` 现有 7 个模组 · the 7 verified modules:

- [`3dgs-splat-stage`](modules/3dgs-splat-stage.md) — 3DGS 空间舞台
- [`sbs-transparent-character-idle`](modules/sbs-transparent-character-idle.md) — SBS 透明角色待机循环
- [`threejs-voxel-instanced-ao`](modules/threejs-voxel-instanced-ao.md) — 体素实例化 + 烘焙 AO
- [`hd2d-billboard-sprite-pipeline`](modules/hd2d-billboard-sprite-pipeline.md) — HD-2D 像素抠图立牌管线
- [`mobile-portrait-touch-and-xhs-shell`](modules/mobile-portrait-touch-and-xhs-shell.md) — 手机竖屏触控与小红书锁竖屏壳
- [`singlefile-and-xhs-bundler`](modules/singlefile-and-xhs-bundler.md) — 多端一键打包（单文件 / GitHub Pages / 小红书 zip）
- [`local-save-and-usage-ledger`](modules/local-save-and-usage-ledger.md) — 免登录本地存档与用量账本

### 硬性规则：先审阅技能库，效果优先，禁止默认走最偷懒路线 · Hard Rule: Review the Skill Library First, Quality First, No Lazy Defaults

为任何游戏、Demo 或 2D/3D 场景写代码或制作资产之前，先审阅共享技能库：`game-skills-router`，以及本仓库的 [`index.json`](index.json)、[`cards/`](cards/) 与 [`skills/`](skills/)。按**画面质感与游玩体验效果优先**，选出效果最好的专业管线。
Before writing code or making assets for any game, demo, or 2D/3D scene, first review the shared skill library (`game-skills-router` plus this repo's `index.json`, `cards/`, and `skills/`), and pick the professional pipeline that delivers the best visual and experiential quality.

- **禁止默认走最偷懒路线**：不得图省事用纯代码硬画的基础几何体 / 方块、占位美术，也不得跳过专业的资产、渲染、手感与验收技能。
  Never default to the laziest shortcut: no plain code-drawn primitive geometry or boxes, no placeholder art, and no skipping the proper asset, rendering, game-feel, and QA skills.
- **真正加载并执行所选技能**：读完所选技能并按其规范落地，不要只看技能名凭感觉写。
  Actually load and follow the chosen skill(s); do not write from the skill name alone.
- **开干前先亮选型**：动工前用一句话说明选了哪套管线。
  State the chosen pipeline in one line before starting.

---

## 1. 从 GitHub 引用 Skills 与 Cards · Reference Skills and Cards from GitHub

- 直接从 `luaproxy1993/game-toolkit` 查 [`skills/`](skills/README.md)（16 个第一方生产管线 Skill）和 [`cards/`](cards/)（30 张精选的第三方决策 / 参考卡）。
  Look up `skills/` and `cards/` directly in `luaproxy1993/game-toolkit`.
- 同时参考 `luaproxy1993` 下的配套仓库 · Also check the linked companion repos:
  - [rpg-campaign-maker](https://github.com/luaproxy1993/rpg-campaign-maker)
  - [world-bible](https://github.com/luaproxy1993/world-bible)
  - [world-bible-pack](https://github.com/luaproxy1993/world-bible-pack)
  - [my-game-design-director](https://github.com/luaproxy1993/my-game-design-director)
  - [doki-game-maker](https://github.com/luaproxy1993/doki-game-maker)
  - [doki-3js-scenes](https://github.com/luaproxy1993/doki-3js-scenes)
  - [mesh-rpg-craft](https://github.com/luaproxy1993/mesh-rpg-craft)
  - [world-ship-qa](https://github.com/luaproxy1993/world-ship-qa)
- 已有 Skill、Card、模组或模板覆盖的系统，**不得重新发明**。
  Never reinvent an existing system when a skill, card, module, or template already covers it.
- Card 是决策，链接才是代码。**不得把第三方上游源码复制进本仓库。**
  A card is the decision; the link is the code. Never copy third-party upstream source into this repo.

---

## 2. 开工前四问 · Pre-Build 4-Question Intake

大量编码之前，先根据匹配到的模板，和用户对齐四件事。
Before heavy coding, align with the user on four things, answered from the matched template entry:

1. **长什么样 · What it looks like**（`visual_anchor`）：3–4 张真实 9:16、带真实 HUD 的实机感 Mock，或视觉锚点静帧。
   3–4 real 9:16 HUD mocks or visual-anchor stills.
2. **怎么玩 · How it plays**（`gameplay_loop` + `modules`）：核心玩法循环，以及要拼的模组。模组应当是**正交**的，能让可能性空间成倍扩大，而不是纯装饰。
   Core loop plus orthogonal modules that multiply the possibility space rather than decorative add-ons.
3. **多少消耗 · What it costs**（`estimated_cost`）：真实的素材数量、媒体生成调用次数、制作时长。
   Realistic asset counts, media calls, and build time.
4. **实际效果 · What it will actually deliver**（`expected_outcome`）：目标帧率、手机竖屏适配、包体大小，以及先交付的最小可玩白模切片。
   Target FPS, mobile portrait readiness, bundle size, and the minimal playable whitebox slice.

用户确认后再进入制作；先出实机截图和最小白模切片，点头后再上满血美术。

---

## 3. 五步闭环与视觉验收门禁 · 5-Step Golden Workflow & QA Gate

1. **先锁实机视角 Mock 与原生画幅。** 概念插画 ≠ 可玩镜头；灰盒 / 白模过不了视觉验收。
   Lock the real playable-perspective mock and native aspect ratio first. A concept illustration is not the playable camera; a greybox fails visual QA.
2. **一开始锁死渲染与素材预算。**
   Lock the rendering and asset budget upfront:
   - 体素 / 大量重复物体用 `InstancedMesh` + 烘焙 AO；手机 DPR ≤ 1.5。
   - 品红底 `#FF00FF` 抠图：边界连通域泛洪填充 + 1px 去紫边；绿色角色绝不用绿幕。
   - Three.js 立牌锁 `alphaTest: 0.5, transparent: false, depthWrite: true`。
   - 贴脸 / 人脸贴图被软阴影打黑时：关 `receiveShadow`，叠微弱 `emissiveMap`。
3. **模块化 `src/` + 一条命令多端构建。**
   Modular `src/` plus a single-command multi-target build:
   - GitHub Pages：Vite `base: './'`
   - 双击可玩的单文件 `file://` HTML：CSS/JS 全部内联，并转义 `</script>`
   - 小红书小工具：ES2017、零 CDN / 零外链的离线 `.zip`，并通过官方审计
4. **打磨手感与母带级无缝音频。**
   Polish feel and mastered seamless audio: `-16 LUFS` MP3 / SoundFont，配 Web Audio 兜底；合作向 AI 要友好，不要刁难玩家；连续台词加阅读消化锁（总锁 ≥ 4.2s）。
5. **交付前强制验收。**
   Mandatory before delivery: Playwright 双视口（`390x844` / `450x800`，2× DPR）关键帧截图 + 0 console 报错 / 0 资源 404 断言 + **逐张肉眼视觉自审**。构建通过 ≠ 可交付。

详见 · Details: [pitfalls/05-workflow-and-qa-gate.md](pitfalls/05-workflow-and-qa-gate.md)、[pitfalls/README.md](pitfalls/README.md)。

---

## 4. 交付后反哺 · Post-Build Feedback Loop

新 Demo 交付后，把成果回填到 `luaproxy1993/game-toolkit`：
After shipping a new demo, feed it back into `luaproxy1993/game-toolkit`:

- 新的可玩范式 → 登记进 `templates/` 对应分组，并更新 `index.json`
- 可跨模板复用的能力 → 抽成 `modules/` 模组
- 新踩到的坑 → 按症状补进 `pitfalls/`
- 更新后校验 `python3 -m json.tool index.json > /dev/null`，保持已有 `cards/` 与 `skills/` 不被破坏。

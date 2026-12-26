# Templates · 范例模板库

这里收录作者近期做出的可玩 demo，按**范式（paradigm）**分组。每个模板都是一部真实跑通、上线过的作品，可以拿来当起点做 remix / modification，也可以让 Agent 挑出最合适的范式组合。

- 逐个模板的详细条目（一句话卖点、技术栈、用到的模组、相关 skills/cards、经验要点）见分类文件：
  - [narrative-and-card.md](narrative-and-card.md) — 叙事 / 角色卡转游戏 / 点击冒险
  - [arcade-and-action.md](arcade-and-action.md) — 街机 / 竞速 / 动作
  - [voxel-and-3d-sim.md](voxel-and-3d-sim.md) — 体素 / FPV / 建造塔防 / 模拟经营
  - [companion-and-3js.md](companion-and-3js.md) — 陪伴 / Three.js 数字人
  - [mobile-and-xhs.md](mobile-and-xhs.md) — 手机竖屏 / 小红书小工具离线包
- 可组合能力模组见 [`../modules/`](../modules/README.md)，踩坑见 [`../pitfalls/`](../pitfalls/README.md)。
- 机器可读索引：[`../index.json`](../index.json)。

下表里的在线地址都在 2026-12-27 逐个请求核对过（HTTP 200）。标 **离线包** 的三个模板目前没有公开仓库和在线地址，只以本地 / 小红书小工具离线包形式存在。

## 开工前四问 · Pre-build intake

玩家往平台丢进任何素材时，Agent 先查 [`../index.json`](../index.json) 和本目录，匹配最接近的模板，**在动手制作之前**先回答四件事：

1. **长什么样** — `visual_anchor`：匹配模板的视觉锚点，附在线试玩链接或实机截图。
2. **怎么玩** — `gameplay_loop` + `modules`：核心循环，以及要外挂哪些可组合模组。
3. **多少消耗** — `estimated_cost`：大致素材数量、模型 / 媒体生成调用次数、制作时长档位（不写没有依据的金额）。
4. **实际效果** — `expected_outcome`：目标帧率、包体大小、手机竖屏适配，以及先交付的最小可玩白模切片。

玩家确认这四项后，再先出实机截图和最小白模切片，点头后才上满血美术。

## 总览

| 模板 | 范式 | 在线试玩 | 仓库 | 核心模组 | 目标平台 | 预估消耗 | 实际效果 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [Card2Game](narrative-and-card.md#card2game) | 角色卡 / 文游 → AI AVG | [Pages](https://luaproxy1993.github.io/card2game/) · [Cloudflare](https://card2game.pages.dev/) | [card2game](https://github.com/luaproxy1993/card2game) | 3DGS 舞台、SBS 透明立绘、本地存档与用量账本、单文件导出 | 手机竖屏 + 桌面 | 1 次编译 + 每回合 1 次对话；满血版按角色 / 场景追加立绘、循环视频或 3DGS | 主包约 99 kB gzip；3DGS 场景约 2.84 MB 懒加载；手机竖屏 |
| [豪门隐秘子嗣 第1季度](narrative-and-card.md#chaebol-heir-q1) | 手机叙事 / 剧情养成 | [Pages](https://luaproxy1993.github.io/chaebol-heir-q1/) | [chaebol-heir-q1](https://github.com/luaproxy1993/chaebol-heir-q1) | 叙事 UI、手机竖屏 | 手机竖屏 | 立绘与场景图若干 + 剧情文本；约半天 | 静态站点，手机竖屏 |
| [女高与魅魔](narrative-and-card.md#nugao-demo) | DokiWorlds 8 周日程养成叙事 | [Pages](https://luaproxy1993.github.io/nugao-demo/) | [nugao-demo](https://github.com/luaproxy1993/nugao-demo) | 叙事 UI、多模态素材 | 手机竖屏 | 立绘、场景、循环视频若干 + 8 周文本；约半天到一天 | 静态站点，手机竖屏 |
| [HOA: Welcome to the Neighborhood](narrative-and-card.md#hoa-welcome-to-the-neighborhood) | 英文点击冒险 | [Pages](https://luaproxy1993.github.io/hoa-welcome-to-the-neighborhood/) | [hoa-welcome-to-the-neighborhood](https://github.com/luaproxy1993/hoa-welcome-to-the-neighborhood) | 点击热点、背包、提示、存读档 | 桌面 + 手机 | 每房间 1 张场景图 + 角色物品图；约半天到一天 | 静态站点，桌面 + 手机 |
| [City Pop OutRun](arcade-and-action.md#citypop-outrun) | 伪 3D 陪伴驾驶 | [Pages](https://luaproxy1993.github.io/citypop-outrun/) | [citypop-outrun](https://github.com/luaproxy1993/citypop-outrun) | HD-2D 精灵、竖屏触控、单文件 / 小红书包 | 手机竖屏 9:16 | 4 套 Mock + 车体 3 档转向精灵 + 路边 WebP + 1 首 BGM；半天到一天 | 9:16 流畅，平路抖动 0px；单文件可派生小红书包 |
| [Street Racer 竖屏版](arcade-and-action.md#street-racer-portrait) | 16-bit 卡丁车竞速 | [Pages](https://luaproxy1993.github.io/street-racer-portrait/) | [street-racer-portrait](https://github.com/luaproxy1993/street-racer-portrait) | 竖屏 5 键触控、Web Audio | 手机竖屏 | 程序化绘制，0 外部媒体；约 20–40 分钟 | 竖屏多点触控；需 HTTP 打开 |
| [基米斗模拟器](arcade-and-action.md#hajimi-battle-simulator) | 猫梗 QTE 对战 | [Pages](https://luaproxy1993.github.io/hajimi-battle-simulator/) | [hajimi-battle-simulator](https://github.com/luaproxy1993/hajimi-battle-simulator) | 透明抠图立绘、连点 QTE | 桌面 + 手机 | 8 张立绘 + 抠图 + 音效；约 1–3 小时 | 桌面 + 手机；有小红书包版本 |
| [Smash Voxel TV](arcade-and-action.md#smash-voxel-tv) | 体素双摇杆竞技场 | [Pages](https://luaproxy1993.github.io/smash-voxel-tv/) | [smash-voxel-tv](https://github.com/luaproxy1993/smash-voxel-tv) | 体素 + InstancedMesh、竖屏双摇杆、单文件 | 桌面 + 手机竖屏 | 程序化体素，0 外部美术；约 1–3 小时 | 桌面 / 手柄 / 竖屏双摇杆；单文件 |
| [Smash Canyon Voxel](arcade-and-action.md#smash-canyon-voxel) | 户外体素双摇杆竞技场 | [Pages](https://luaproxy1993.github.io/smash-canyon-voxel/) | [smash-canyon-voxel](https://github.com/luaproxy1993/smash-canyon-voxel) | 体素 + 烘焙 AO、竖屏双摇杆、单文件 | 桌面 + 手机竖屏 | 程序化体素 + 2 首 CC BY BGM；约 1–2 小时 | 桌面 + 竖屏；单文件 |
| [Zombies Ate My Block! 90s](voxel-and-3d-sim.md#zamn-voxel-90s) | HD-2D 微体素 B 级片射击 | [Pages](https://luaproxy1993.github.io/zamn-voxel-90s/) | [zamn-voxel-90s](https://github.com/luaproxy1993/zamn-voxel-90s) | 微体素 AO、HD-2D 广告牌精灵、母带配乐 | 手机竖屏 | 微体素 + 约 46 个像素角色 + 5 首 MP3；1–2 天 | 竖屏，重场景仍稳 60fps |
| [秋谷掠影 FPV](voxel-and-3d-sim.md#voxel-fpv-valley) | 体素 FPV 无人机 | [Pages](https://luaproxy1993.github.io/voxel-fpv-valley/) | [voxel-fpv-valley](https://github.com/luaproxy1993/voxel-fpv-valley) | 合并体素网格、竖屏双摇杆 | 桌面 + 手机 | 4 张概念图 + 程序化体素；约 2–4 小时 | 约 18 draw calls，手机 DPR ≤ 1.5 |
| [暮守王国 Duskkeep](voxel-and-3d-sim.md#duskkeep-demo) | 极简 3D 建造塔防 | [Pages](https://luaproxy1993.github.io/duskkeep-demo/) | [duskkeep-demo](https://github.com/luaproxy1993/duskkeep-demo) | Three.js 低多边形、手机摇杆 | 桌面 + 手机 | 程序化低多边形，0 外部美术；约半天 | 桌面 + 手机摇杆 |
| [暮色露营 Dusk Camp](voxel-and-3d-sim.md#dusk-camp) | 俯视像素露营模拟 | [Pages](https://luaproxy1993.github.io/dusk-camp/) | [dusk-camp](https://github.com/luaproxy1993/dusk-camp) | 像素场景、昼夜光影 | 桌面 + 手机 | 像素场景与角色若干；约 2–4 小时 | 桌面 + 手机 |
| [圣诞客厅 Voxel Cat Simulator](voxel-and-3d-sim.md#voxel-cat-simulator) | 体素逗猫模拟 | **离线包**（单文件 HTML） | 暂无公开仓库 | 体素 PBR、InstancedMesh、台词洗牌袋、单文件 | 手机竖屏 + `file://` | 1 张原图 UV + 6 张表情 + 程序化 PBR 房间；半天到一天 | 单文件约 2.44 MB，Draw Calls 约 350 |
| [银杉书斋陪伴](companion-and-3js.md#silver-fir-study-companion) | Three.js 书房陪伴 | [Pages](https://luaproxy1993.github.io/silver-fir-study-companion/) | [silver-fir-study-companion](https://github.com/luaproxy1993/silver-fir-study-companion) | 3D 剖面房间、待机循环视频 | 桌面 + 手机 | 1 张定妆 + 1 套场景 + 多段待机视频；约半天 | 桌面 + 手机，相对路径部署 |
| [霍格沃茨宿舍 · 马尔福大小姐](companion-and-3js.md#hogwarts-dorm-malfoy) | Three.js 数字人陪伴 | [Pages](https://luaproxy1993.github.io/hogwarts-dorm-malfoy/) | [hogwarts-dorm-malfoy](https://github.com/luaproxy1993/hogwarts-dorm-malfoy) | 锚定帧待机循环、R2 数字人 | 桌面 + 手机 | 1 张锚定帧 + 8 段待机视频 + 1 个 3D 场景；半天到一天 | 待机 0 实时推理费用，尾帧无缝切入 |
| [Beach Stickball 沙滩棒打球](mobile-and-xhs.md#beach-stickball-xhs) | 3D 像素合作棒球 | **离线包**（小红书小工具 zip） | 暂无公开仓库 | 小红书竖屏壳、3D 像素、ES2017 打包 | 小红书小工具 | 程序化 3D 像素 + 少量角色 + 1 首 BGM；约半天 | 小红书 zip 约 1.18 MB，审计 0 error |
| [附身豪宅 Haunting Mobile](mobile-and-xhs.md#haunting-mobile-v2) | 竖屏幽灵附身惊吓 | **离线包**（本地可玩版 + world zip） | 暂无公开仓库 | 竖屏剖面场景、点选 + 技能卡 | 手机竖屏 / 小红书 | 3 版竖屏 Mock + 3 座豪宅素材；半天到一天 | 竖屏单手可玩，轻体量 |

## 怎么用

1. **人**：按范式找到最接近的模板，打开在线版玩一遍，再看它的详细条目和对应踩坑。
2. **Agent**：读 [`../index.json`](../index.json)，按 `paradigm` / `tags` / `modules` 过滤模板；要做「恋爱模拟 + 3D 可拖拽场景」这类组合时，先选主范式模板，再从 `modules` 里挑外挂能力。
3. 新 demo 做完并上线后，往对应分类文件和 `index.json` 各加一条，顺手把新踩的坑补进 `pitfalls/`。

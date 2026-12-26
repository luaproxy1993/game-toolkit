# 体素 / FPV / 建造塔防 / 模拟经营

[← 返回模板总览](README.md)

## zamn-voxel-90s

- **一句话**：*ZOMBIES ATE MY BLOCK!* — 90 年代 HD-2D 微体素 B 级片双摇杆射击，5 大关卡、29+ 种敌人、10 把日常武器。
- **范式**：HD-2D 体素动作射击。
- **在线**：[GitHub Pages](https://luaproxy1993.github.io/zamn-voxel-90s/)
- **仓库**：[luaproxy1993/zamn-voxel-90s](https://github.com/luaproxy1993/zamn-voxel-90s)
- **技术栈**：Three.js 高密度烘焙 AO 微体素环境 + 多帧像素广告牌精灵（`THREE.NearestFilter`）；5 首母带级 MP3 关卡配乐。
- **长什么样（visual_anchor）**：MagicaVoxel 式立体微缩模型质感的 90 年代郊区 / 沼泽 / 古堡 / 金字塔 / 51 区，前景是带粗描边的卡通像素角色。
- **怎么玩（gameplay_loop）**：竖屏双摇杆移动射击 → 用 10 把差异化日常武器清怪 → 救回 10 位邻居 → 点亮 3D 出口传送门 → 下一盘录像带关卡。
- **用到的模组**：[体素 + InstancedMesh + 烘焙 AO](../modules/threejs-voxel-instanced-ao.md)、[HD-2D 广告牌精灵管线](../modules/hd2d-billboard-sprite-pipeline.md)、[手机竖屏触控](../modules/mobile-portrait-touch-and-xhs-shell.md)。
- **相关 skills / cards**：[game-character-sprites](../cards/game-character-sprites.md)、[agent-sprite-forge](../cards/agent-sprite-forge.md)、[pixel-npc-sprite-maker](../skills/pixel-npc-sprite-maker/SKILL.md)。
- **预估消耗（estimated_cost）**：程序化微体素场景 + 约 46 个角色 / 怪物 / 邻居的像素原画（主角和 Boss 单独 2–4 帧，其余按 4×2 / 5×1 网格批量出图）+ 5 首母带 MP3；重资产档，约 1–2 天含多轮视觉验收。
- **实际效果（expected_outcome）**：手机竖屏大视野（FOV 56–58°）+ 2×5 零裁切武器底栏；单关 45–56 个建筑 + 300+ 地表细节仍稳 60fps。
- **经验要点**：像素动画走「分批高精原画 + Python 自动打包」；每次改版在 390×844 触屏视口跑全关卡截图并目视检查。

## voxel-fpv-valley

- **一句话**：秋谷掠影 / Autumn Viaduct FPV，体素秋谷里的 FPV 无人机模拟。
- **范式**：FPV 飞行模拟。
- **在线**：[GitHub Pages](https://luaproxy1993.github.io/voxel-fpv-valley/)
- **仓库**：[luaproxy1993/voxel-fpv-valley](https://github.com/luaproxy1993/voxel-fpv-valley)
- **技术栈**：Three.js + Vite；分块合并顶点色体素网格 + `THREE.InstancedMesh`。
- **长什么样（visual_anchor）**：1–2m 级细体素、阶梯翡翠河、横跨山谷的 9 孔石拱桥、红橙金分层秋林。先出 4 张「像实机截图」的概念图定调。
- **怎么玩（gameplay_loop）**：双摇杆控制油门 / 偏航与俯仰 / 压坡 → 加速 BOOST → 俯冲穿桥洞 → 撞山 / 桥墩 / 水面坠毁（雪花屏 SIGNAL LOST）→ 一键重新起飞。
- **用到的模组**：[体素 + InstancedMesh + 烘焙 AO](../modules/threejs-voxel-instanced-ao.md)、[手机竖屏触控](../modules/mobile-portrait-touch-and-xhs-shell.md)、[单文件打包](../modules/singlefile-and-xhs-bundler.md)。
- **相关 skills / cards**：[reverse-game-maker](../skills/reverse-game-maker/SKILL.md)、[somewhere-in-the-clouds](../cards/somewhere-in-the-clouds.md)。
- **预估消耗（estimated_cost）**：4 张概念图 + 程序化体素，0–1 段媒体；音效 Web Audio 合成；约 2–4 小时含手机触控修复。
- **实际效果（expected_outcome）**：整片山谷锁在约 18 draw calls，手机 DPR ≤ 1.5；桌面、手机竖屏 / 横屏、手柄都可玩；可导出双击即玩的单文件 HTML。
- **经验要点**：巡航模式曾把俯冲吞掉；石桥 9 个拱洞要单独做镂空通行校验；Vite 部署要设 `base: './'`。

## duskkeep-demo

- **一句话**：暮守王国（Duskkeep），受 *Thronefall* 启发的轻量极简 3D 建造塔防。
- **范式**：建造 + 塔防 + 国王亲自作战。
- **在线**：[GitHub Pages](https://luaproxy1993.github.io/duskkeep-demo/)
- **仓库**：[luaproxy1993/duskkeep-demo](https://github.com/luaproxy1993/duskkeep-demo)
- **技术栈**：Three.js + TypeScript + Vite。
- **长什么样（visual_anchor）**：极简低多边形 3D 小岛王国，10 张差异化地貌关卡。
- **怎么玩（gameplay_loop）**：白天走到发光地块建造 / 升级（3 秒内可撤销）→ 夜晚守城，骑马国王自动射箭 → 解锁兵种与国王武装 → 每日 / 每周挑战、长夜无尽。
- **用到的模组**：[手机竖屏触控](../modules/mobile-portrait-touch-and-xhs-shell.md)、[单文件与小红书打包](../modules/singlefile-and-xhs-bundler.md)。
- **相关 skills / cards**：[genre-shape](../cards/genre-shape.md)、[playertwo-skills](../cards/playertwo-skills.md)。
- **预估消耗（estimated_cost）**：程序化 Three.js 低多边形，0 外部美术媒体；约半天，含 10 关与多模式。
- **实际效果（expected_outcome）**：桌面键鼠 + 手机左下虚拟摇杆双端可玩；另有小红书小工具包版本。
- **经验要点**：建造确认与撤销窗口让手机误触成本变低。

## dusk-camp

- **一句话**：暮色露营 · Dusk Camp，俯视像素风湖畔房车露营模拟，黄昏到星空的光影流转。
- **范式**：俯视像素生活模拟 / 布置。
- **在线**：[GitHub Pages](https://luaproxy1993.github.io/dusk-camp/)
- **仓库**：[luaproxy1993/dusk-camp](https://github.com/luaproxy1993/dusk-camp)
- **技术栈**：TypeScript + Vite，GitHub Actions 自动发布 Pages。
- **长什么样（visual_anchor）**：俯视像素湖畔营地，多层流云与湖面波纹，二头身纸片人伙伴（橘猫「橘子」、柴犬「柴柴」）。
- **怎么玩（gameplay_loop）**：自由布置营地 → 看黄昏到星空的时间流转 → 和会拉伸弹跳的伙伴互动。
- **用到的模组**：[HD-2D 广告牌精灵管线](../modules/hd2d-billboard-sprite-pipeline.md)（像素角色）。
- **相关 skills / cards**：[pixelcore](../cards/pixelcore.md)、[pixelfx](../cards/pixelfx.md)。
- **预估消耗（estimated_cost）**：像素场景与角色素材若干，程序化光影；约 2–4 小时。
- **实际效果（expected_outcome）**：桌面 + 手机浏览器可玩。
- **经验要点**：氛围型模拟靠时间与光影流转撑住「想待着」的感觉，伙伴的小动作要有弹性。

## voxel-cat-simulator

- **状态**：**离线包模板** — 单文件离线 HTML，目前没有公开仓库和在线地址。
- **一句话**：圣诞客厅 Voxel Cat Simulator，竖屏体素逗猫模拟，半条命 1 低多边形风 × 用户原图 UV 换脸猫头。
- **范式**：3D 体素宠物模拟 / 互动玩具。
- **在线**：无（本地单文件 `voxel-cat-simulator.html`，兼容 HTTP 与 `file://`）。
- **仓库**：暂无公开仓库。
- **技术栈**：Three.js，Hi-DPI 抗锯齿 PBR、2048×2048 PCFSoftShadowMap、自绘暖色室内 PMREM 环境；`InstancedMesh` + `THREE.Points`；Web Audio 动森式变调电子音。
- **长什么样（visual_anchor）**：9:16 客厅中景，壁炉、沙发、圣诞树、地毯入镜；壁炉暖橘光对窗外冷蓝月光飘雪；低多边形猫头带 6 张 96×96 表情贴图。
- **怎么玩（gameplay_loop）**：逗猫棒 / 激光笔 / 撸猫 / 喂食 / 扔纸球和假蟑螂 → 猫自主巡房、追光点、扑球 → 按心情、饱腹、隐藏烦躁值切换表情和台词。
- **用到的模组**：[体素 + InstancedMesh + 烘焙 AO](../modules/threejs-voxel-instanced-ao.md)、[单文件打包](../modules/singlefile-and-xhs-bundler.md)。
- **相关 skills / cards**：[blender-agent-3d-production](../cards/blender-agent-3d-production.md)、[fun](../cards/fun.md)。
- **预估消耗（estimated_cost）**：用户原图 1 张做猫头 UV + 6 张表情贴图 + 程序化 PBR 房间；台词库 27 个池共 17,820 条由文本生成；约半天到一天，含一次视觉推倒重做。
- **实际效果（expected_outcome）**：单文件离线 HTML 约 2.44 MB；同屏百级纸球 / 假蟑螂堆叠仍流畅，Draw Calls 约 350；HTTP 与 `file://` 均 0 报错。
- **经验要点**：先锁视觉锚点（猫头与表情）再写玩法；PBR 软阴影会把 UV 猫脸打黑；连续台词要加阅读消化锁。

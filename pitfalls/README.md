# Pitfalls · 踩坑避雷库

来自作者和协作机器人近期 demo 的实战复盘：Card2Game、City Pop OutRun、ZAMN 90s、秋谷掠影 FPV、圣诞客厅猫、Beach Stickball、Smash 系列等。按**症状**查，再跳到对应条目。

## 按症状速查

| 症状 | 原因 / 修法 | 条目 |
| --- | --- | --- |
| 车体 22Hz 高频震动 | 对已投影的屏幕坐标做线性插值；改为先插值世界坐标再投影 | [04](04-performance-physics-and-audio.md) |
| 路段 / 生物群系切换闪烁 | `Math.round` 裁剪路段；改浮点投影 | [04](04-performance-physics-and-audio.md) |
| 车过坡顶浮空、进谷底下沉 | 写死车身基准高度；拆分相机坡度与车轮坡度 | [04](04-performance-physics-and-audio.md) |
| 主角脸被 PBR 阴影打黑 | UV 贴脸 + 软阴影；`receiveShadow = false` + 微弱 `emissiveMap` | [02](02-2d-3d-matting-and-lighting.md) |
| 品红边 / 紫边、绿幕残影或绿角色被抠穿 | 绿色角色不用绿幕；品红背景泛洪填充 + 1px 去边 | [02](02-2d-3d-matting-and-lighting.md) |
| 广告牌互相穿插、透明排序错乱 | `alphaTest: 0.5, transparent: false, depthWrite: true` | [02](02-2d-3d-matting-and-lighting.md) |
| 3D 升级后出现「桶形」违和感 | 2D 精灵与 3D 场景比例 / 透视不匹配 | [02](02-2d-3d-matting-and-lighting.md) |
| 车 / 角色左右朝向反了 | AI 3/4 图朝向未确认就 `flipX` | [02](02-2d-3d-matting-and-lighting.md) |
| 小红书里横屏提示死锁 | 容器锁竖屏；改 `rotate(90deg)` + 摇杆坐标映射 | [03](03-mobile-portrait-and-xhs-sandbox.md) |
| 手机竖屏推摇杆速度为 0 | 只接了一种输入事件；Pointer + Touch 都接 | [03](03-mobile-portrait-and-xhs-sandbox.md) |
| HUD 叠字、摇杆标签压住数据 | 包围盒重叠检测 + 目视截图 | [03](03-mobile-portrait-and-xhs-sandbox.md) |
| 小红书审计报错 / 旧内核白屏 | ES2017 基线、禁 `localStorage`、禁外链 | [03](03-mobile-portrait-and-xhs-sandbox.md) |
| Draw Call 爆炸、同屏卡顿 | 散装 Mesh；改 `InstancedMesh` / `THREE.Points` / 合并网格 | [04](04-performance-physics-and-audio.md) |
| 巡航时不能俯冲 | 垂直速度被下一帧覆盖；保留俯冲矢量与重力 | [04](04-performance-physics-and-audio.md) |
| 合作游戏 AI 像在刁难人 | 对抗逻辑用在合作玩法；收窄落点、放宽判定 | [04](04-performance-physics-and-audio.md) |
| 台词刷屏读不完 | 加阅读消化锁（总锁 ≥ 4.2s） | [04](04-performance-physics-and-audio.md) |
| BGM 有合成器味、循环有接缝 | 用母带级 MP3（约 -16 LUFS）+ 交叉淡化无缝循环 | [04](04-performance-physics-and-audio.md) |
| 概念图像成品，实机不像 | 概念插画 ≠ 可玩镜头；先出 3–4 张实机感 Mock | [01](01-visual-anchor-and-camera.md) |
| 灰盒 / 白模自动排队过不了视觉验收 | 白模只验玩法，视觉要对照锁定的实机 Mock | [01](01-visual-anchor-and-camera.md) |
| 2D 硬仿 3D 地形差距大 | 需要真实高低差就直接上 Three.js | [01](01-visual-anchor-and-camera.md) |
| 构建通过但线上 404 / 单文件打不开 | Vite `base: './'`；单文件内联并转义 `</script>` | [05](05-workflow-and-qa-gate.md) |
| 构建绿了就交付，实机有穿帮 | 构建通过 ≠ 可交付；截图 + 0 报错 + 肉眼自审 | [05](05-workflow-and-qa-gate.md) |

## 五步黄金流程 · 5-Step Golden Workflow

1. **锁视觉锚点**：先出 3–4 张「像实机运行截图」的 9:16 Mock，作者选定 1 张，按构图、色板、地标、HUD 反写规格。最具辨识度的核心资产（主角脸、车体、主场景）先单独迭代到认可。
2. **定技术路线与预算**：需要真实 3D 高低差就直接上 Three.js；一开始锁死 Draw Call、DPR、包体预算和目标平台（是否小红书）。
3. **模块化开发，多目标构建**：`src/` 拆模块，一套源码产出 GitHub Pages、单文件 HTML、小红书 zip。
4. **自动验收 + 肉眼自审**：Playwright 在 390×844 / 450×800（2× DPR）下跑 HTTP 与 `file://`，关键帧截图、0 console 报错、0 资源 404，再逐张目视挑刺。
5. **上线后回填**：推上线、真机试玩，把新踩的坑补进本目录，把新 demo 登记进 [`../templates/`](../templates/README.md) 和 [`../index.json`](../index.json)。

## 条目

- [01 视觉锚点与镜头](01-visual-anchor-and-camera.md)
- [02 2D/3D 抠图与光照](02-2d-3d-matting-and-lighting.md)
- [03 手机竖屏与小红书沙盒](03-mobile-portrait-and-xhs-sandbox.md)
- [04 性能、物理与音频](04-performance-physics-and-audio.md)
- [05 流程与验收门](05-workflow-and-qa-gate.md)

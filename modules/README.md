# Modules · 可组合能力模组

模组是可以**跨模板外挂**的能力块。选好一个主范式模板后，再从这里挑模组拼上去，例如：

- 恋爱模拟 / AVG 地图 + [3DGS 空间舞台](3dgs-splat-stage.md) → 主场景变成可拖拽环顾的真 3D 空间。
- 恋爱模拟 + Three.js 立体场景（参考 [银杉书斋](../templates/companion-and-3js.md#silver-fir-study-companion)、[马尔福大小姐宿舍](../templates/companion-and-3js.md#hogwarts-dorm-malfoy)）→ 可拖拽的 3D 剖面房间。
- 任意 Three.js 游戏 + [手机竖屏触控与小红书壳](mobile-portrait-touch-and-xhs-shell.md) → 小红书竖屏锁定容器里也能玩。
- 任意网页 demo + [单文件与小红书打包](singlefile-and-xhs-bundler.md) → 同时产出 GitHub Pages、单文件 HTML、小红书 zip。

| 模组 | 解决什么 | 已用于 |
| --- | --- | --- |
| [3dgs-splat-stage](3dgs-splat-stage.md) | 一张场景图 / splat 文件变成可拖拽环顾的 3DGS 背景舞台 | Card2Game 霍格沃茨大礼堂 |
| [sbs-transparent-character-idle](sbs-transparent-character-idle.md) | 透明背景的角色待机循环，叠在任意背景前，对齐 Doki 手机 HUD | Card2Game、银杉书斋、马尔福大小姐宿舍 |
| [threejs-voxel-instanced-ao](threejs-voxel-instanced-ao.md) | 体素场景的合并网格、内部面剔除、烘焙 AO、实例化合批与 Draw Call 预算 | ZAMN 90s、秋谷掠影、Smash 系列、圣诞客厅猫 |
| [hd2d-billboard-sprite-pipeline](hd2d-billboard-sprite-pipeline.md) | 批量 AI 原画 → 抠图去边 → 对齐 → 3D 场景里的像素 / 插画广告牌 | ZAMN 90s、City Pop OutRun、基米斗 |
| [mobile-portrait-touch-and-xhs-shell](mobile-portrait-touch-and-xhs-shell.md) | 9:16 竖屏构图、多点触控隔离、小红书竖屏锁定下的横屏旋转与合规 | Beach Stickball、秋谷掠影、City Pop、Smash 系列 |
| [singlefile-and-xhs-bundler](singlefile-and-xhs-bundler.md) | 一套 `src/` 产出三种交付物 | 圣诞客厅猫、City Pop、Smash 系列、秋谷掠影 |
| [local-save-and-usage-ledger](local-save-and-usage-ledger.md) | 免登录本地存档、轻存档导入导出、静默真实用量账本、额度用完后的 BYOK / CLI 交接 | Card2Game |

每个模组文件写清：适用场景、接入方式、关键参数、验收点、相关踩坑。

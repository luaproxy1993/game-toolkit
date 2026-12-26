# 手机竖屏 / 小红书小工具离线包

[← 返回模板总览](README.md)

这一组的共同点是目标平台为手机竖屏，且要能打成小红书小工具离线 zip。打包规范见 [单文件与小红书打包](../modules/singlefile-and-xhs-bundler.md) 和 [手机竖屏触控与小红书壳](../modules/mobile-portrait-touch-and-xhs-shell.md)。其他已有小红书离线包版本的模板：City Pop OutRun、基米斗模拟器、暮守王国。

## beach-stickball-xhs

- **状态**：**小红书小工具离线包模板** — 目前没有公开仓库和在线地址。
- **一句话**：Beach Stickball 沙滩棒打球，Three.js 3D 像素风的合作棒球小品。
- **范式**：3D 像素合作运动小游戏。
- **在线**：无（小红书小工具 zip，约 1.18 MB，含 `game.js`、`index.html`、`assets/bgm.mp3`、`vendor/three.min.js`）。
- **仓库**：暂无公开仓库。
- **技术栈**：Three.js 真 3D，原生 384×216 无抗锯齿 + BasicShadowMap + pixelated；esbuild 转译到 ES2017。
- **长什么样（visual_anchor）**：《A Short Hike》式锐利 3D 像素海滩球场，海浪白沫、摇曳松树、野花、跑动白尘与脚印。先量原版截图定原生像素网格和人场比例。
- **怎么玩（gameplay_loop）**：左摇杆移动 + 右按钮挥棒 → 和小狗队友合作连续接打 → 连击计数。
- **用到的模组**：[手机竖屏触控与小红书壳](../modules/mobile-portrait-touch-and-xhs-shell.md)、[单文件与小红书打包](../modules/singlefile-and-xhs-bundler.md)、[HD-2D 广告牌精灵管线](../modules/hd2d-billboard-sprite-pipeline.md)。
- **相关 skills / cards**：[pixelcore](../cards/pixelcore.md)、[game-character-sprites](../cards/game-character-sprites.md)。
- **预估消耗（estimated_cost）**：程序化 3D 像素场景 + 少量角色素材 + 1 首 BGM；约半天，含从 2D 推倒重做成 Three.js 和一轮小红书合规改造。
- **实际效果（expected_outcome）**：小红书容器内竖屏锁定下自动旋转为横屏游玩；官方审计脚本 0 error / 0 warning；Playwright 双视口（412×915 竖屏旋转 + 915×412 原生横屏）回归通过。
- **经验要点**：2D 硬仿 3D 高低差会翻车；小红书 WebView 锁竖屏，横屏提示会死锁；合作玩法的 AI 不要故意刁难玩家。

## haunting-mobile-v2

- **状态**：**离线 / 小红书包模板** — 本地可玩版 + world zip，目前没有公开仓库和在线地址。
- **一句话**：附身豪宅，竖屏幽灵附身惊吓游戏，灵感来自 Sega Genesis《Haunting Starring Polterguy》。
- **范式**：竖屏剖面场景 + 单手点选 + 惊吓技能卡。
- **在线**：无（本地可玩版）。
- **仓库**：暂无公开仓库。
- **技术栈**：网页前端，设计画布 720×1280（9:16），运行时按宽度等比缩放。
- **长什么样（visual_anchor）**：用户从三版竖屏实机图中选定的「现代新贵轻奢剖面」方案，500㎡ 两层豪宅剖面。
- **怎么玩（gameplay_loop）**：扮演绿鬼 → 单手点选家具 / 道具附身 → 用惊吓技能卡吓富豪一家 4 口 → 逼他们搬 3 次家（3 座不同豪宅）。
- **用到的模组**：[手机竖屏触控与小红书壳](../modules/mobile-portrait-touch-and-xhs-shell.md)、[单文件与小红书打包](../modules/singlefile-and-xhs-bundler.md)。
- **相关 skills / cards**：[reverse-game-maker](../skills/reverse-game-maker/SKILL.md)、[intake-intent-scope](../skills/intake-intent-scope/SKILL.md)。
- **预估消耗（estimated_cost）**：3 版竖屏实机 Mock 供挑选 + 3 座豪宅剖面与一家四口素材；约半天到一天。
- **实际效果（expected_outcome）**：竖屏单手可玩，体量轻，适合在小红书分享；视觉以锁定的 v02 截图为验收基准。
- **经验要点**：先出多版「像实机截图」的竖屏 Mock 让作者选，再反推规格；所有实现都对照选定截图验收。

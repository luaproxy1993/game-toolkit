# 叙事 / 角色卡转游戏 / 点击冒险

[← 返回模板总览](README.md)

## Card2Game

- **一句话**：把 SillyTavern PNG/JSON 角色卡或任意文游设定拖进网页，一键编译成带场景、立绘、HUD 数值、存档的可玩 AI AVG。
- **范式**：角色卡 → 游戏（Card-to-Game）/ AI 叙事 AVG，三种玩法壳（剧场陪伴 / 探索冒险 / 数值养成）× 四套视觉主题。
- **在线**：[GitHub Pages](https://luaproxy1993.github.io/card2game/) · [Cloudflare Pages](https://card2game.pages.dev/)
- **仓库**：[luaproxy1993/card2game](https://github.com/luaproxy1993/card2game)
- **技术栈**：TypeScript 前端；Cloudflare Pages Functions + KV（短链、用量账本）；DeepSeek 编译与回合对话；PixVerse 生成动态素材。
- **示范游戏**（主页「示范游戏」）：《霍格沃茨养成模拟器》（首场景霍格沃茨大礼堂为可拖拽 3DGS 空间）、《迟归人》、《林知夏 · 1204》、《The Extra Line · 狡兔屋加价单》、《Jill · 天台撤离窗口》。
- **用到的模组**：[3DGS 空间舞台](../modules/3dgs-splat-stage.md)、[SBS 透明角色待机](../modules/sbs-transparent-character-idle.md)、[本地存档与用量账本](../modules/local-save-and-usage-ledger.md)、[单文件导出](../modules/singlefile-and-xhs-bundler.md)。
- **长什么样（visual_anchor）**：手机竖屏 AI AVG，场景底图或循环视频 / 3DGS 空间舞台 + 前景透明动态立绘 + Doki 风格 HUD 数值与选项。
- **怎么玩（gameplay_loop）**：拖入角色卡或设定 → 编译成游戏 → 逐回合选择 / 自由输入 → AI 导演推进剧情与数值 → 存档 / 分享短链 / 导出单文件。
- **预估消耗（estimated_cost）**：网页端一次编译调用 + 每回合一次对话调用；满血版另加每个角色的立绘抠图与待机循环视频、每个核心场景的循环视频或 3DGS 重建。平台侧一次编译约数秒；满血媒体资产由本地 CodeAgent 制作时按角色 / 场景数计，约半天。
- **实际效果（expected_outcome）**：首页主包约 99 kB gzip；示范 3DGS 场景（大礼堂 `.splat`）约 2.84 MB，按需懒加载，不支持 WebGL2 时回退 2D；手机竖屏 + 桌面可玩，可导出单文件 HTML。
- **相关 skills / cards**：[doki-game-maker](../skills/doki-game-maker/SKILL.md)、[mesh-rpg-craft](../skills/mesh-rpg-craft/SKILL.md)、[cinematic-video-assets](../skills/cinematic-video-assets/SKILL.md)、[photo-to-3dgs](../cards/photo-to-3dgs.md)、[dialogue](../cards/dialogue.md)、[chinese-humanizer-skills](../cards/chinese-humanizer-skills.md)。
- **经验要点**：
  - 免登录、免注册：作品和进度存浏览器 IndexedDB，「我的作品」支持 `.c2g.json` 轻存档导出 / 导入。
  - 每个访客静默带体验额度，按真实用量扣减；额度用完再引导填自己的 Key 或改用本地 CodeAgent + CLI 推送。
  - 3DGS 用 Three.js + `@sparkjsdev/spark`，不需要 COOP/COEP，加载时先显示 2D 底图再淡入。
  - 中文台词必须是自然口语，不能播报场景或写成舞台说明。

## chaebol-heir-q1

- **一句话**：《豪门隐秘子嗣》第 1 季度独立手机端试玩版，深海军蓝 + 金色的豪门叙事界面。
- **范式**：手机叙事 / 剧情养成。
- **在线**：[GitHub Pages](https://luaproxy1993.github.io/chaebol-heir-q1/)
- **仓库**：[luaproxy1993/chaebol-heir-q1](https://github.com/luaproxy1993/chaebol-heir-q1)
- **技术栈**：静态 HTML/CSS/JS + `media/` 素材，`.nojekyll`。
- **用到的模组**：[手机竖屏触控](../modules/mobile-portrait-touch-and-xhs-shell.md)。
- **长什么样（visual_anchor）**：深海军蓝 + 金色的豪门叙事手机界面，带设备外壳式排版。
- **怎么玩（gameplay_loop）**：剧情推进 → 选项分支 → 数值 / 关系变化 → 进入下一幕。
- **预估消耗（estimated_cost）**：角色立绘与场景图若干 + 剧情文本；约半天。
- **实际效果（expected_outcome）**：静态站点，手机竖屏直接打开；GitHub Pages 在线可玩。
- **相关 skills / cards**：[cotny-style-narrative-ui](../skills/cotny-style-narrative-ui/SKILL.md)、[doki-game-maker](../skills/doki-game-maker/SKILL.md)、[genre-shape](../cards/genre-shape.md)。
- **经验要点**：叙事作品的 UI 要沿用已定稿的壳，不要每次重画；手机竖屏是第一目标设备。

## nugao-demo

- **一句话**：《女高与魅魔》，DokiWorlds 8 周玩法 + 多模态素材的试玩版。
- **范式**：日程养成 + 叙事。
- **在线**：[GitHub Pages](https://luaproxy1993.github.io/nugao-demo/)
- **仓库**：[luaproxy1993/nugao-demo](https://github.com/luaproxy1993/nugao-demo)
- **技术栈**：静态 HTML/CSS/JS + `media/` 素材，`.nojekyll`。
- **用到的模组**：[SBS 透明角色待机](../modules/sbs-transparent-character-idle.md)、[手机竖屏触控](../modules/mobile-portrait-touch-and-xhs-shell.md)。
- **长什么样（visual_anchor）**：海军蓝 + 粉色的校园养成叙事界面，多模态角色与场景素材。
- **怎么玩（gameplay_loop）**：按周安排日程 → 触发事件与对话 → 数值成长 → 8 周推进到结局。
- **预估消耗（estimated_cost）**：角色立绘、场景图与循环视频若干 + 8 周事件文本；约半天到一天。
- **实际效果（expected_outcome）**：静态站点，手机竖屏可玩；GitHub Pages 在线可玩。
- **相关 skills / cards**：[doki-game-maker](../skills/doki-game-maker/SKILL.md)、[mesh-rpg-craft](../skills/mesh-rpg-craft/SKILL.md)、[cinematic-video-assets](../skills/cinematic-video-assets/SKILL.md)。
- **经验要点**：日程类玩法先把 8 周循环和数值闭环定下来，再铺多模态素材。

## hoa-welcome-to-the-neighborhood

- **一句话**：*HOA: Welcome to the Neighborhood* — 新房主、五位热情邻居和一个永不休息的业主委员会，英文点击冒险喜剧。
- **范式**：点击冒险（point-and-click），动词栏 Look / Take / Use / Talk / Give，带背包、提示、存读档。
- **在线**：[GitHub Pages](https://luaproxy1993.github.io/hoa-welcome-to-the-neighborhood/)
- **仓库**：[luaproxy1993/hoa-welcome-to-the-neighborhood](https://github.com/luaproxy1993/hoa-welcome-to-the-neighborhood)
- **技术栈**：静态 HTML/CSS/JS。
- **用到的模组**：点击热点与物品守恒（见相关 cards）。
- **长什么样（visual_anchor）**：英文点击冒险界面，场景图 + 底部动词栏 + 背包。
- **怎么玩（gameplay_loop）**：Look / Take / Use / Talk / Give → 收集物品 → 和邻居对话 → 解开小区里的小麻烦；可提示、存读档。
- **预估消耗（estimated_cost）**：每个房间 1 张场景图 + 角色与物品图 + 英文文本；约半天到一天。
- **实际效果（expected_outcome）**：静态站点，桌面 + 手机可玩；GitHub Pages 在线可玩。
- **相关 skills / cards**：[novel-to-game](../cards/novel-to-game.md)、[dialogue](../cards/dialogue.md)、[experience-loop](../cards/experience-loop.md)。
- **经验要点**：点击冒险要把谜题依赖、热点命中和物品守恒分开验收，逐个房间玩通。

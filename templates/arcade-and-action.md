# 街机 / 竞速 / 动作

[← 返回模板总览](README.md)

## citypop-outrun

- **一句话**：竖屏 9:16 的 16-bit OutRun × City Pop 陪伴驾驶，伪 3D 海岸公路、4 段风景、4 个时段渐变，车辆自动巡航，可挂机听电台。
- **范式**：伪 3D 竞速 / 陪伴驾驶（companion driving）。
- **在线**：[GitHub Pages](https://luaproxy1993.github.io/citypop-outrun/)
- **仓库**：[luaproxy1993/citypop-outrun](https://github.com/luaproxy1993/citypop-outrun)
- **技术栈**：HTML + Canvas/WebGL2 五段大气层后处理；透明 WebP 车体与路边精灵；网页版接在线电台，小红书包用本地 MP3。
- **长什么样（visual_anchor）**：永井博式 City Pop 插画 × 16-bit OutRun 透视公路，晴昼 / 粉调午后 / 暮色黄昏 / 湾岸午夜四时段。先出 4 套静态视觉 Mock 定调。
- **怎么玩（gameplay_loop）**：默认自动巡航 → 屏幕下半区左右滑动变道 → 松手回到巡航并主动绕开 NPC 车 → 切换时段 / 路段 / 电台。
- **用到的模组**：[HD-2D 广告牌精灵管线](../modules/hd2d-billboard-sprite-pipeline.md)、[手机竖屏触控](../modules/mobile-portrait-touch-and-xhs-shell.md)、[单文件与小红书打包](../modules/singlefile-and-xhs-bundler.md)。
- **相关 skills / cards**：[reverse-game-maker](../skills/reverse-game-maker/SKILL.md)、[swingverse](../cards/swingverse.md)、[pixelcore](../cards/pixelcore.md)。
- **预估消耗（estimated_cost）**：4 套静态 Mock + 车体 0°/轻转/大转精灵（轻转中间角度用过渡视频抽帧）+ 路边物件若干透明 WebP + 1 首本地 BGM；网页版电台为外链流，小红书包需本地音频。约半天到一天的迭代（含手感与抖动修复）。
- **实际效果（expected_outcome）**：手机竖屏 9:16 流畅运行；平路车体抖动 0.00px；一圈约 58 秒，85.5% 为平路；单文件 `index.html` 可同时派生 GitHub Pages 版和小红书离线 zip。
- **经验要点**：透视 `1/z` 非线性插值会让车体 22Hz 高频震动，要先插值世界坐标再投影；`Math.round` 裁剪路段会让路段切换闪烁；AI 生成的 3/4 转向贴图要先确认车头朝向再写 `flipX`。

## street-racer-portrait

- **一句话**：16-bit 风格竖屏 HTML5 卡丁车竞速，1 名玩家 + 7 名 AI，金字塔沙漠赛道 3 圈。
- **范式**：街机竞速。
- **在线**：[GitHub Pages](https://luaproxy1993.github.io/street-racer-portrait/)
- **仓库**：[luaproxy1993/street-racer-portrait](https://github.com/luaproxy1993/street-racer-portrait)
- **技术栈**：HTML5 Canvas，按 720×1280 等比缩放；BGM 与音效全部 Web Audio 实时合成。
- **长什么样（visual_anchor）**：Mega Drive 时代 16-bit 俯视伪纵深赛道 + 底部操作台。
- **怎么玩（gameplay_loop）**：底部 5 键（左 / 右 / 刹车 / 加速 / 道具）→ 吃 `?` 道具箱得追踪火箭 → TURBO 每圈补 1 格 → 3 圈冲线。
- **用到的模组**：[手机竖屏触控](../modules/mobile-portrait-touch-and-xhs-shell.md)。
- **相关 skills / cards**：[genre-shape](../cards/genre-shape.md)、[fun](../cards/fun.md)。
- **预估消耗（estimated_cost）**：程序化绘制为主，0 外部媒体文件；约 20–40 分钟出可玩版，再加手感调优。
- **实际效果（expected_outcome）**：手机竖屏多点触控可用；需通过 HTTP 打开（`file://` 下部分浏览器会拦截资源）。
- **经验要点**：按住左键不抬手滑到右键即可切换转向；刹车与加速同时按时刹车优先。

## hajimi-battle-simulator

- **一句话**：基米斗模拟器 · 战神哈基米之路，化身战神哈基米打翻所有猫梗。
- **范式**：猫梗 QTE / 技能连击对战。
- **在线**：[GitHub Pages](https://luaproxy1993.github.io/hajimi-battle-simulator/)
- **仓库**：[luaproxy1993/hajimi-battle-simulator](https://github.com/luaproxy1993/hajimi-battle-simulator)
- **技术栈**：TypeScript 网页；8 只猫梗斗士均为精细抠图透明立绘。
- **长什么样（visual_anchor）**：猫 meme 透明立绘对峙的战斗台 + 技能按钮与钻石星尘槽。
- **怎么玩（gameplay_loop）**：战神车轮战（连胜 7 只，越打越强）或自由单挑 → 4 个可叠加技能共用极速冷却 → 星尘槽充满后进入 3.5 秒狂点连击 → 终结一击。
- **用到的模组**：[HD-2D 广告牌精灵管线](../modules/hd2d-billboard-sprite-pipeline.md)（透明抠图）、[单文件与小红书打包](../modules/singlefile-and-xhs-bundler.md)。
- **相关 skills / cards**：[fun](../cards/fun.md)、[pixelfx](../cards/pixelfx.md)。
- **预估消耗（estimated_cost）**：8 张角色立绘 + 抠图；音效素材若干；约 1–3 小时含手感迭代。
- **实际效果（expected_outcome）**：桌面和手机浏览器都能直接玩；另有小红书小工具离线包版本。
- **经验要点**：共用冷却末尾留输入缓冲、按钮按压回弹和闪光反馈，手感提升最直接；声音默认开启但要等首次手势后播放。

## smash-voxel-tv

- **一句话**：受 SEGA Genesis *Smash T.V.* 启发的体素双摇杆竞技场射击，多房间大地图、大量敌人、体素电视头 Boss。
- **范式**：双摇杆竞技场射击（twin-stick arena shooter）。
- **在线**：[GitHub Pages](https://luaproxy1993.github.io/smash-voxel-tv/)
- **仓库**：[luaproxy1993/smash-voxel-tv](https://github.com/luaproxy1993/smash-voxel-tv)
- **技术栈**：Three.js + Vite + vite-plugin-singlefile；程序化体素网格；Web Audio 合成音效与多轨 Sega 风 FM 芯片音乐。
- **长什么样（visual_anchor）**：俯视体素竞技场，多房间连通。
- **怎么玩（gameplay_loop）**：左摇杆移动、右摇杆瞄准自动开火 → 冲刺（带无敌与残影）→ 5 把武器切换 → 清房推进到 Boss。
- **用到的模组**：[体素 + InstancedMesh + 烘焙 AO](../modules/threejs-voxel-instanced-ao.md)、[手机竖屏触控](../modules/mobile-portrait-touch-and-xhs-shell.md)、[单文件打包](../modules/singlefile-and-xhs-bundler.md)。
- **相关 skills / cards**：[somewhere-in-the-clouds](../cards/somewhere-in-the-clouds.md)、[playertwo-skills](../cards/playertwo-skills.md)。
- **预估消耗（estimated_cost）**：程序化 Three.js 体素，0 外部美术媒体；音效与音乐程序合成；约 1–3 小时。
- **实际效果（expected_outcome）**：桌面、手柄、手机竖屏双摇杆都可用；根目录 `index.html` 为单文件，可直接下载打开。
- **经验要点**：手机竖屏用左右半屏浮动双摇杆 + 独立 DASH 键 + 底部 5 格武器栏。

## smash-canyon-voxel

- **一句话**：户外红岩峡谷、午后阳光下的体素双摇杆竞技场，*Smash TV* 的户外体素重制。
- **范式**：双摇杆竞技场射击。
- **在线**：[GitHub Pages](https://luaproxy1993.github.io/smash-canyon-voxel/)
- **仓库**：[luaproxy1993/smash-canyon-voxel](https://github.com/luaproxy1993/smash-canyon-voxel)
- **技术栈**：Three.js，约 65° 陡俯视，方向光阴影，程序化体素棕榈与绿松石水渠，7 个连通峡谷区域。
- **长什么样（visual_anchor）**：明亮午后的红岩峡谷，开阔的砂岩走位空间。
- **怎么玩（gameplay_loop）**：双摇杆移动 / 瞄准 → 冲刺 → 5 把武器 + Overdrive → 穿越 7 个区域打 Boss。
- **用到的模组**：[体素 + InstancedMesh + 烘焙 AO](../modules/threejs-voxel-instanced-ao.md)、[手机竖屏触控](../modules/mobile-portrait-touch-and-xhs-shell.md)、[单文件打包](../modules/singlefile-and-xhs-bundler.md)。
- **相关 skills / cards**：[playertwo-skills](../cards/playertwo-skills.md)、[somewhere-in-the-clouds](../cards/somewhere-in-the-clouds.md)。
- **预估消耗（estimated_cost）**：程序化 Three.js 体素，0 外部美术媒体；2 首 CC BY 3.0 摇滚 BGM（Zander Noriega，OpenGameArt）；在 Smash Voxel TV 基础上约 1–2 小时换皮与打磨。
- **实际效果（expected_outcome）**：桌面 + 手机竖屏；根目录 `index.html` 为自包含单文件，音乐放在旁边的 `audio/` 目录。
- **经验要点**：同一套双摇杆骨架换场景主题和光照，是低成本扩模板的好例子；BGM 要剪成无缝交叉淡化循环并做响度归一。

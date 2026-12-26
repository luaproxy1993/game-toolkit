# SBS 透明角色待机循环 · Side-by-side alpha character idle

## 适用场景
让角色在任意背景（静图、循环视频、3D 场景、3DGS 舞台）前「活着」：普通 MP4 不带透明通道，用左右并排（side-by-side, SBS）的方式把颜色和 alpha 放在同一帧里，前端用 shader / canvas 合成出透明角色。

## 方案
- 生成角色待机视频时输出 SBS 格式：一半是 RGB，一半是 alpha 灰度。
- 播放端用双 `<video>` 交替，避免循环切换时闪烁。
- 待机动作**贴人设、幅度小**：以轻呼吸、淡微笑为主，个性微动作稀疏穿插。大幅度、刻意的动作会被作者否掉。
- 锚定帧做法：所有待机片段首尾回到同一张锚定静帧，随机串播时无缝；玩家提问后等当前片段播到共享尾帧再切入回应，用尾帧藏住生成延迟（见 [马尔福大小姐宿舍](../templates/companion-and-3js.md#hogwarts-dorm-malfoy)）。
- 对齐 Doki 手机端 HUD：角色脚底、对话框、选项和数值条的位置沿用既有 Doki 手机 UI，不重画外壳。

## 抠图质量
- 角色本身是绿色（如绿鬼）时不要用绿幕；用品红 `#FF00FF` 背景 + 边缘泛洪填充 + 1px 去边。
- 发丝边缘的细碎杂点在整体已达约 90% 时不必反复抠，优先交付。

## 验收
- 循环首尾无跳帧、无闪烁。
- 透明边缘无彩边、无背景残色。
- 手机竖屏下角色与 HUD 不重叠。

## 相关
- [cinematic-video-assets](../skills/cinematic-video-assets/SKILL.md)
- [HD-2D 广告牌精灵管线](hd2d-billboard-sprite-pipeline.md)
- [pitfalls/02 抠图与光照](../pitfalls/02-2d-3d-matting-and-lighting.md)

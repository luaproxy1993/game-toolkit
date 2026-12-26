# HD-2D 广告牌精灵管线 · HD-2D billboard sprite pipeline

## 适用场景
3D 场景里放 2D 像素 / 插画角色和物件（ZAMN 的怪物与邻居、City Pop 的车体与路边物件、Smash 系列的角色），相机始终面向广告牌（billboard）。

## 流程
1. **批量高精原画**：主角 / Boss 单独出 2–4 帧；大量怪物和 NPC 按 4×2 / 5×1 大留白网格一次生成。
2. **Python 自动抠图**：从边界采样品红色背景做泛洪填充（flood-fill），去掉紫边（1px defringe）。
3. **对齐**：按底边 / 脚底行对齐，统一缩放到目标像素尺寸（如 64×64），再做程序化 4 帧动态，输出透明图集 + `manifest.json`。
4. **渲染参数**：像素风用 `THREE.NearestFilter`；广告牌材质用 `alphaTest: 0.5, transparent: false, depthWrite: true`，避免透明排序错误和互相穿插。
5. **预加载与反馈**：`preloadSprites()` 预加载，加地面阴影、受击闪白、方向翻转、行走挤压拉伸。

## 中间角度
直接文生图很难稳定得到「刚好 8°–10° 的轻转」。在 0° 和大幅转向之间生成一段过渡视频，抽取中间帧，再补边抠图，保证比例、尾灯、配色和底边一致。

## 朝向检查
AI 生成的 3/4 转向图要先肉眼确认实际朝向，再决定是否 `flipX`；曾经出现过左右完全反向。

## 相关
- [pixel-npc-sprite-maker](../skills/pixel-npc-sprite-maker/SKILL.md)、[game-character-sprites](../cards/game-character-sprites.md)、[agent-sprite-forge](../cards/agent-sprite-forge.md)
- [pitfalls/02 抠图与光照](../pitfalls/02-2d-3d-matting-and-lighting.md)

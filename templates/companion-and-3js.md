# 陪伴 / Three.js 数字人

[← 返回模板总览](README.md)

## silver-fir-study-companion

- **一句话**：银杉书斋的傲娇大小姐 · 书房自习陪伴，原创英伦书房 OC（艾薇·阿什福德 / Ivy Ashford）。
- **范式**：3D 场景陪伴 + 待机循环视频 + 互动对话。
- **在线**：[GitHub Pages](https://luaproxy1993.github.io/silver-fir-study-companion/)
- **仓库**：[luaproxy1993/silver-fir-study-companion](https://github.com/luaproxy1993/silver-fir-study-companion)
- **技术栈**：Three.js 3D 书斋 + 多段待机循环视频 + 对话。
- **长什么样（visual_anchor）**：英伦书房 3D 场景，前景是循环待机的角色视频。
- **怎么玩（gameplay_loop）**：进入书房 → 角色持续待机 → 点击 / 对话互动 → 切换回应。
- **用到的模组**：[SBS 透明角色待机](../modules/sbs-transparent-character-idle.md)。
- **相关 skills / cards**：[cinematic-video-assets](../skills/cinematic-video-assets/SKILL.md)、[narrative-voice-production](../skills/narrative-voice-production/SKILL.md)。
- **预估消耗（estimated_cost）**：1 张角色定妆 + 1 套场景 + 多段待机循环视频（视频生成调用）；约半天。
- **实际效果（expected_outcome）**：桌面 + 手机浏览器可玩；构建产物用相对路径（`base: "./"`），可部署在任意子路径。
- **经验要点**：陪伴类待机动作要小、贴人设，避免大幅度、刻意的动作。

## hogwarts-dorm-malfoy

- **一句话**：霍格沃茨星夜宿舍 · 马尔福大小姐，零费用待机 + 按需切入的数字人陪伴演示。
- **范式**：Three.js 剖面 3D 陪伴空间 + 像素角色 + 数字人。
- **在线**：[GitHub Pages](https://luaproxy1993.github.io/hogwarts-dorm-malfoy/)
- **仓库**：[luaproxy1993/hogwarts-dorm-malfoy](https://github.com/luaproxy1993/hogwarts-dorm-malfoy)
- **技术栈**：Three.js r186 45° 剖面宿舍（窗外星空）；双 `<video>` 零闪烁串播；R2 数字人回应。
- **长什么样（visual_anchor）**：星空月夜的霍格沃茨豪华宿舍剖面，像素风马尔福大小姐。
- **怎么玩（gameplay_loop）**：平时围绕同一张锚定静帧随机串播 8 段首尾一致的待机小动作（4 段轻呼吸淡微笑 + 4 段稀疏个性微动作）→ 玩家点快捷词 / 打字 / 语音 → 等当前片段播到共享尾帧时无缝切入带声口型回应 → 说完再落回待机。
- **用到的模组**：[SBS 透明角色待机](../modules/sbs-transparent-character-idle.md)、[3DGS 空间舞台](../modules/3dgs-splat-stage.md)（可作为背景升级方向）。
- **相关 skills / cards**：[pixverse-r1](../skills/pixverse-r1/SKILL.md)、[cinematic-video-assets](../skills/cinematic-video-assets/SKILL.md)、[narrative-voice-production](../skills/narrative-voice-production/SKILL.md)。
- **预估消耗（estimated_cost）**：1 张锚定静帧 + 8 段待机循环视频 + 1 个 Three.js 剖面场景；实时数字人只在玩家提问时调用，待机期间 0 实时推理费用；约半天到一天。
- **实际效果（expected_outcome）**：桌面 + 手机浏览器可玩；待机连续无闪烁，回应在尾帧处零跳变切入。
- **经验要点**：用待机尾帧藏住回应延迟；动作幅度要克制，保留轻微笑和轻呼吸。

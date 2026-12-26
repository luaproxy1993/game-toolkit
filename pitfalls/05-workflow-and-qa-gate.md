# 05 · 流程与验收门

## 构建通过 ≠ 可交付
`npm run build` 成功只说明能编译。交付前必须：
1. Playwright 无头浏览器在手机竖屏视口（390×844 或 450×800，2× DPR，`hasTouch: true`）和桌面视口截关键帧。
2. HTTP 与 `file://` 双模式都跑，断言 0 console / page 报错、所有资源 HTTP 200（含图片、音频）。
3. 核对调试指标：Draw Calls、帧率、抖动峰峰值、接缝误差。
4. **逐张目视截图**，对照锁定的实机 Mock 挑刺（穿帮、阴影发黑、空墙、HUD 裁切、抠图边缘）。

## 部署与导出
- GitHub Pages 子路径部署：Vite 设 `base: './'`，否则资源 404。
- 单文件导出：打包后的 CSS/JS 全部内联进 `index.html`，并转义脚本内容里的 `</script>`。
- 部分作品（如 Street Racer）在 `file://` 下会被浏览器拦截资源，需要说明用 HTTP 打开，或改成完全内联。

## 源码与平台包解耦
`src/` 只管玩法，一条流水线产出 GitHub Pages 版、单文件版、小红书 zip（esbuild ES2017 → `dist/` → 官方审计）。每次调手感都能快速复现合规包。

## 快速反馈
推 `main` 由 Actions 自动发布 Pages，作者在安卓 Chrome 真机试玩后立刻反馈手感，再快速迭代。

## 中文文案
角色台词要像人在说话，不播报场景、不写成舞台说明。可用 [chinese-humanizer-skills](../cards/chinese-humanizer-skills.md) 做去 AI 味检查。

## 相关
- [五步黄金流程](README.md#五步黄金流程--5-step-golden-workflow)
- [world-ship-qa](../skills/world-ship-qa/SKILL.md)

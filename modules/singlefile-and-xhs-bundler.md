# 单文件与小红书打包 · Single-file & XHS bundler

## 适用场景
同一个 demo 要同时交付：GitHub Pages 在线版、双击即玩的单文件 HTML、小红书小工具离线 zip。

## 结构
- 开发时模块化：`src/` 拆场景、逻辑、数据；`assets/` 放图和音频。
- 一条构建流水线产出三种目标：

| 目标 | 做法 | 注意 |
| --- | --- | --- |
| GitHub Pages | Vite 构建，`base: './'` | 子路径部署否则资源 404；可用 Actions 推 `main` 自动发布 |
| 单文件 HTML | 把打包后的 CSS/JS 全部内联进 `index.html`，贴图 / 音频转 base64 或内联 | 转义脚本内容里的 `</script>`；验证 `file://` 直接打开 |
| 小红书 zip | esbuild 转译 ES2017 → `dist/` → 官方 minitool-zip-builder 审计脚本 → zip | 0 error / 0 warning 才出包；零外链、不用 `localStorage` |

- 大数据（如台词库）按池紧凑打包成换行字符串，而不是冗长结构化 JSON；圣诞客厅猫 17,820 条台词打包后单文件仅约 2.44 MB。

## 验收
- 三种产物都跑一遍：HTTP 与 `file://` 双模式，0 console 报错、0 资源 404。
- 小红书包在创服平台模拟器和真机扫码各试一次。

## 相关
- [手机竖屏触控与小红书壳](mobile-portrait-touch-and-xhs-shell.md)
- [pitfalls/05 流程与验收门](../pitfalls/05-workflow-and-qa-gate.md)

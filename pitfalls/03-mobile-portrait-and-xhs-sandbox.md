# 03 · 手机竖屏与小红书沙盒

## 小红书锁竖屏导致横屏提示死锁
普通浏览器横屏模拟测不出来：小红书真机 WebView 锁死竖屏，「请横屏游玩」遮罩永远不会消失。删掉遮罩，改为竖屏视口下把舞台根容器顺时针 `rotate(90deg)` 全屏横屏，并映射摇杆坐标 `dx = dy_screen, dy = -dx_screen`。旋转后小红书顶部悬浮键落到横屏左侧，左右都要留安全内收。（Beach Stickball）

横屏小工具一开始就按「宿主锁竖屏」架构搭：可旋转根容器 + 旋转态坐标映射 + `pointerId` 独立追踪左右手。

## 竖屏触控失效
秋谷掠影初版手机竖屏推摇杆速度为 0。Pointer 和 Touch 事件都要接；锁 `100dvh` + `touch-action: none`，防止安卓 Chrome 下拉刷新和缩放。

## 多点触控串扰
左摇杆和右按钮 / 右摇杆必须能同时按，用 `pointerId` / `touch.identifier` 严格区分触点。

## HUD 重叠
虚拟摇杆标签曾压住 `LAT/LON` 和 `MODE`。用脚本做 HUD 元素包围盒重叠检测，再目视截图确认。

## 小红书合规与旧内核
- 禁用 `localStorage`，改用容器存储。
- `game.js` 和 `three.min.js` 都转译到 ES2017（Chrome 61 基线）。
- CSS `inset`、flex `gap`、`100dvh`、`env()` 补旧版回退。
- 禁止外链 CDN 和在线电台；音频打包本地轻量 MP3，需要「直播感」时按时间计算偏移模拟；静音时兼容后台其他音乐 App。
- 补无 JS 静态首屏与 WebGL 丢失 / 不可用兜底。
- 出包后跑官方审计脚本，0 error / 0 warning。

## 相关模组
- [手机竖屏触控与小红书壳](../modules/mobile-portrait-touch-and-xhs-shell.md)
- [单文件与小红书打包](../modules/singlefile-and-xhs-bundler.md)

# 手机竖屏触控与小红书壳 · Mobile portrait touch & XHS shell

## 适用场景
目标设备是安卓 Chrome 手机竖屏，或要发布为小红书小工具的任何游戏。

## 竖屏构图
- 竖屏不是把横屏硬裁：为竖屏单独设计机位、FOV 和 HUD。秋谷掠影竖屏开场机位拉高拉远（俯角约 -27°）并保持约 80° 水平视野；ZAMN 竖屏 FOV 56–58°。
- 锁 `100dvh`，`touch-action: none`，防止安卓 Chrome 下拉刷新和缩放。
- 同时处理 Pointer 和 Touch 事件，避免只接一种导致竖屏摇杆无响应。

## 多点触控
- 用 `pointerId` / `touch.identifier` 严格区分每个触点：左摇杆和右按钮 / 右摇杆要能同时按下。
- 双摇杆游戏常用左右半屏浮动摇杆 + 独立冲刺 / 加速键 + 底部武器栏。

## 小红书竖屏锁定
- 小红书真机 WebView 锁死竖屏，普通浏览器的横屏模拟测不出来。「请横屏游玩」遮罩会造成死锁，要删掉。
- 横屏玩法：把舞台放进可旋转的根容器，竖屏视口下自动顺时针 `rotate(90deg)` 全屏横屏；摇杆坐标同步映射 `dx = dy_screen, dy = -dx_screen`。
- 顺时针旋转后，小红书顶部返回 / 分享悬浮键会落到横屏左侧，左右两侧都要留安全内收。

## 小红书合规
- 禁用 `localStorage`，改用容器提供的存储。
- JS 转译到 ES2017（Chrome 61 基线），包括第三方库如 `three.min.js`。
- CSS 的 `inset`、flex `gap`、`100dvh`、`env()` 要补旧版回退。
- 禁止外链 CDN、外链电台和任何外部资源；音频打包本地文件。
- 提供无 JS 静态首屏，以及 WebGL 丢失 / 不可用时的兜底。

## HUD 检查
用脚本做 HUD 元素包围盒重叠检测，再目视截图确认。

## 相关
- [单文件与小红书打包](singlefile-and-xhs-bundler.md)
- [pitfalls/03 手机竖屏与小红书沙盒](../pitfalls/03-mobile-portrait-and-xhs-sandbox.md)

# 3DGS 空间舞台 · 3DGS splat stage

## 适用场景
把 AVG / 恋爱模拟 / 陪伴游戏的核心主场景（书斋、宿舍、大礼堂、房车）从平面背景升级成可拖拽环顾的真 3D 空间，前景继续叠透明动态角色。普通过场仍用静图或循环视频更轻。

## 方案
- Three.js + [`@sparkjsdev/spark`](https://github.com/sparkjsdev/spark) 渲染 `.spz` / `.splat` / `.ply`。
- **不需要 COOP/COEP 响应头**，不依赖 `SharedArrayBuffer`，GitHub Pages 和 Cloudflare Pages 都能直接跑。
- 独立懒加载分包：首页主包不背渲染器体积（Card2Game 首页主包约 99 kB gzip）。
- 加载期间先显示原 2D 底图，首帧渲染完成后平滑淡入；设备不支持 WebGL2 时静默回退 2D。

## 接入
1. 准备场景 splat 文件（单张照片转 3DGS 的流程见 [photo-to-3dgs](../cards/photo-to-3dgs.md)）。
2. 在场景数据里加一个 3DGS 地址字段（Card2Game 在 Studio 场景编辑页提供「3DGS 场景地址」）。
3. 渲染层放在背景层，角色层（SBS 透明视频 / 立绘）和 HUD 保持在其上方。
4. 拖拽环顾做**受限角度**：Card2Game 大礼堂为水平 ±12°、垂直 ±5.5°，再叠轻微呼吸晃动，避免转到重建质量差的边缘露出黑边。
5. 局内菜单提供「3DGS 空间场景：开 / 关」。

## 实例
Card2Game 示范游戏《霍格沃茨养成模拟器》首场景「霍格沃茨大礼堂」，`.splat` 约 2.84 MB，前景叠麦格教授透明动态循环，线上 0 报错。

## 验收
- 手机竖屏拖动能环顾且不露黑边；角色层不被背景遮挡。
- 关闭开关、无 WebGL2、加载失败三种情况都回到 2D 底图。
- 首屏不等待 splat 下载。

## 相关
- [SBS 透明角色待机](sbs-transparent-character-idle.md)
- [pitfalls/01 视觉锚点与镜头](../pitfalls/01-visual-anchor-and-camera.md)

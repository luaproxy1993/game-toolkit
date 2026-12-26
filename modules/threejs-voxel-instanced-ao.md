# 体素场景：合并网格 + 实例化 + 烘焙 AO · Three.js voxel instanced AO

## 适用场景
体素 / 微体素 3D 场景（射击、FPV、竞技场、宠物模拟），要求手机上流畅，同时避免「塑料方块」观感。

## 方案
1. **蓝图编译**：用 VoxelGrid / 蓝图数据描述场景，构建时编译成网格，而不是逐个方块建 Mesh。
2. **内部面剔除**：相邻体素之间看不见的面不生成。
3. **烘焙 AO**：按四邻域（4-neighbor）计算顶点环境光遮蔽，烘进顶点色；微体素 + 烘焙 AO 是把场景从塑料方块拉到微缩模型质感的关键。
4. **合批**：重复物件（树、岩石、云、纸球、道具）用 `THREE.InstancedMesh`，粒子类用 `THREE.Points`。圣诞客厅猫给纸球预分配 116 个实例槽位，超过 100 个时平滑缩小淘汰。
5. **地表**：大尺寸地表贴图（如 1024×1024 凹凸地表）+ 局部氛围点光源。
6. **预算**：一开始就锁死 Draw Call 预算。秋谷掠影整片山谷约 18 draw calls；圣诞客厅猫同屏百级堆叠约 350。手机 DPR ≤ 1.5。

## 验收
- 记录 Draw Calls 和帧率，手机竖屏下保持目标帧率（ZAMN 重场景稳 60fps）。
- 阴影不要把主角脸部或关键识别特征打黑（见 [pitfalls/02](../pitfalls/02-2d-3d-matting-and-lighting.md)）。

## 相关
- [HD-2D 广告牌精灵管线](hd2d-billboard-sprite-pipeline.md)
- [pitfalls/04 性能、物理与音频](../pitfalls/04-performance-physics-and-audio.md)

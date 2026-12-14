# 科研创新与互动系统展示对应表

## 科研勘误 · 间距熵权重扫描

原扫描脚本在 45 次 λd 扫描中误用了 `full`，导致间距权重未生效。已用 `dr_full` 重跑这 45 次，其余 90 条扫描记录保留。引用参数扫描时请使用[修正后的 135 条记录](../corrections/dereg-sweep/sweep_metrics_soft_corrected.csv)。[问题说明、补丁与验证](../corrections/dereg-sweep/README.md)

## 原始研究

原项目以容量约束的 BNOT 为基础：R_aniso（结构驱动各向异性）、R_edge（可微边缘熵）、R_dr（距离熵变分去规则化）。W 步求权重、X 步更新位置。原始 `src/saot.py` 中的 `compute_structure`, `PairAnisotropy`, `SoftCellEntropy`, `DistanceEntropy`, `RasterPowerDiagram`, `optimize_saot` 是核心实现；`src/export_demo_data.py` 导出存档点集。软件没有把求解器重写为 JavaScript。

| 创新 | 现场功能 | 能说明什么 | 不能单独证明什么 |
|---|---|---|---|
| R_aniso | Diagonal Bands；Dots；同条件 BNOT 与 SAOT；单独改变 λa | 实际存档点位置变化 | 笔触方向对齐不等于点位置自动改善 |
| R_edge | Sharp Edge；灰度背景；4× 放大；λe 扫描 | 边界附近位置与局部形态 | 没有展示 Power Cell 时不能仅凭点绘断言单元纯度提高 |
| R_dr | Diagonal Bands；固定 λa=.04、λe=.005；λd 0→32；NN CV | 存档点集近邻距离的离散程度变化 | CV 增大不等于频谱全面改善或点间距全面变好 |
| 输出原语 | Camera；Dots → Oriented Strokes | 原始 theta、coherence 可用于结构方向渲染 | 美术渲染不是额外算法实验 |
| 容量/频谱/代价 | 原始 evidence CSV、图表 | 正式定量证据 | 前端渲染耗时不等于 Python 求解耗时 |

## 精简 C 部分操作建议

保持原组时间安排，建议 C 部分约 4:30，以下是建议而非重新分配组员。无需逐个打开创作工作室。

- 0:00–0:15 说明界面是离线求解结果的交互可视化，不是实时 SAOT。
- 0:15–0:55 Diagonal Bands: BNOT → SAOT-Full → λa=.16；同点径、同 Dots；每次 Run。对照视图可显示 BNOT 基线。
- 0:55–1:35 Sharp Edge: SAOT-Full → λe=.02；同灰度背景，点击边缘移动 4× magnifier。边缘熵定量依据来自 PPT 的原始图，不宣称肉眼一定明显改善。
- 1:35–2:15 Diagonal Bands: SAOT-Full → λd=32；检查 Applied。固定 λa=.04, λe=.005，CV 0.1076→0.1456（本存档点集按浏览器算法重算）。BNOT 0.0882 作为额外基线，但改变了其他正则项。CV 为总体标准差/均值；没有测频谱，原始均匀密度频谱实验需要原图表佐证。
- 2:15–3:15 Camera: BNOT 与 SAOT-Full 相同 Dots；再切换 Oriented Strokes、Run，说明方向原语。最终实际界面没有“发送科研点集到艺术”按钮，直接在 Research Lab 完成这一环节。
- 3:15–3:45 作品短片（尚未制作）：展示 Art, Dimension, 3D, Cinema，字幕标记 Application Extensions。
- 3:45–4:30 回到 PPT，综合总结、质量/成本权衡及局限。按实际排练缩减。

## 工作室分类

直接科研证据：Research Lab。图形表达：Research Lab 的真实存档方向笔触。独立创作扩展：Art 新照片、Dimension、3D、Cinema、Gallery。源码中保留了历史科研点集转移函数，但最终科研界面没有入口，不能把它作为现场已经可用的功能。最终版未实现实时 SAOT、完整三维 SAOT 或单张照片完整重建。2D 浏览器采样不是 OT，也没有硬容量约束。

# λd 参数扫描勘误

## 错误位置与影响

基础版本为 [HAOXUAN-stack 的 a299d818](https://github.com/HAOXUAN-stack/CG_Final_structure-aware-blue-noise/tree/a299d81803e184c36e3f5ed3a2416faa7a47ce09)。原作者和子模块版本保持不变。

[run_sweep.py 的 task_run](https://github.com/HAOXUAN-stack/CG_Final_structure-aware-blue-noise/blob/a299d81803e184c36e3f5ed3a2416faa7a47ce09/src/run_sweep.py#L20-L30) 对三类扫描均调用 `full`。[saot.py 第 418 行](https://github.com/HAOXUAN-stack/CG_Final_structure-aware-blue-noise/blob/a299d81803e184c36e3f5ed3a2416faa7a47ce09/src/saot.py#L418) 只在 `dr` 和 `dr_full` 下启用 λd。因此原表中 45 条 dereg 记录实际均按零权重运行，不能用来判断间距熵的参数效应。

[修正补丁](fix.patch) 只在 dereg 扫描中调用 dr_full，保留方向和边缘两项。另两类仍用 full，显式设置 λd=0。主实验、均匀场实验和网页演示数据均未更改。

## 应引用的数据

[修正版 CSV](sweep_metrics_soft_corrected.csv) 替换[原表](https://github.com/HAOXUAN-stack/CG_Final_structure-aware-blue-noise/blob/a299d81803e184c36e3f5ed3a2416faa7a47ce09/results/sweep_metrics_soft.csv)中的 45 条 dereg 记录，保留 90 条其他记录。合计仍为 135 条。原始数据留在 upstream。请勿跨环境比较运行耗时。

采用软熵，固定 λa=0.04、λe=0.005，每张图 120 点、16 轮外迭代、权重内迭代上限 60。Sharp Edge、Directional Wave、Concentric Rings 各用种子 0、1、2。下表每档取 9 次均值。

| λd | 最近邻距离 CV | 距离熵 |
|---:|---:|---:|
| 0 | 0.293532 | 0.537149 |
| 1 | 0.292749 | 0.534964 |
| 2 | 0.308374 | 0.550427 |
| 4 | 0.296508 | 0.546346 |
| 8 | 0.298076 | 0.548037 |

[各档均值](means.csv) · [分图均值](by_image.csv) · [坐标差异](coordinate_checks.csv)

同环境下，9 组零权重结果与 full 的点坐标完全一致，36 组非零权重结果都发生变化。零权重组有 6 组 CV 与历史值略有差异，原因未确定。CV 随权重变化并不单调，不能据此认定 2 普遍最优或推断 Demo 中 λd=32 的效果。额外对照不计入 135 条扫描。

## 复核与复现

从 Studio 仓库根目录执行 `python corrections/dereg-sweep/check_sweep.py` 可核对表格。下列命令在临时副本复跑 45 条，需先初始化子模块并安装科研依赖。原子模块保持只读。

```bash
git submodule update --init upstream/saot-research
work=$(mktemp -d)
cp -R upstream/saot-research/src "$work/src"
git -C "$work" apply --check "$PWD/corrections/dereg-sweep/fix.patch"
git -C "$work" apply "$PWD/corrections/dereg-sweep/fix.patch"
mkdir -p "$work/results"
(cd "$work" && python - <<'PY'
import sys
sys.path.insert(0, "src")
from run_sweep import IMAGES, task_run
import pandas as pd
rows = [task_run((im, "dereg", v, s, True))
        for im in IMAGES for v in (0,1,2,4,8) for s in range(3)]
pd.DataFrame(rows).to_csv("results/dereg45.csv", index=False)
PY
)
echo "$work/results/dereg45.csv"
```

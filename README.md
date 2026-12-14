# SAOT Studio — Beyond the Point

Interactive research visualization and creative graphics extension for the CS460 Structure-Aware Optimal-Transport Blue Noise Sampling project.

**科研成果继承与图形应用扩展，不是新的 SAOT 求解器。** Research Lab uses recorded results from the original Python solver. The other studios implement independent browser-side sampling, geometry and rendering. The source tree reproduces the exact approved final HTML, including its limitations.

## 科研勘误 · 间距熵权重扫描

原扫描脚本在 45 次 λd 扫描中误用了 `full`，导致间距权重未生效。已用 `dr_full` 重跑这 45 次，其余 90 条扫描记录保留。引用参数扫描时请使用[修正后的 135 条记录](corrections/dereg-sweep/sweep_metrics_soft_corrected.csv)。[问题说明、补丁与验证](corrections/dereg-sweep/README.md)

## Quick start / 快速开始

Open `dist/SAOT_Studio_Final.html` in Chrome or Edge. The single HTML works without a server or AI model downloads. For a local web server, run `python -m http.server 8765` from this directory, then open `http://127.0.0.1:8765/dist/SAOT_Studio_Final.html`.

Build from source (Python 3 standard library only):

```sh
python scripts/build.py
python scripts/build.py --check
python tests/check_sources.py  # also requires Node.js for JS syntax check
```

`--check` verifies the original release SHA-256 as well as the compiled file. For an intentional source update, run `build.py`, review the new output and update the release hash explicitly after acceptance. Do not edit `dist` alone. The ordered source fragments are concatenated into one script to preserve declaration hoisting and historical overrides; they are not independently importable ES modules.

## Repository layout / 目录

```
dist/                      exact final offline HTML
web/index.template.html     HTML shell
web/styles.css              six themes, three-column fit layout
web/src/                    ordered JS source fragments
web/data/                   embedded literal assets and recorded data
web/build-manifest.json     reproducible bundling order and release hash
examples/                   paired RGB/depth PNGs and sample OBJ files
reference/pre_final_video/  supplied baseline Demo and evidence archive
upstream/saot-research/     pinned original research repository (Git submodule)
scripts/                    build and upstream retrieval
 tests/                     reproducibility and source checks
 docs/                      provenance, research mapping, source guide
```

## Original research / 原项目

Upstream: [HAOXUAN-stack/CG_Final_structure-aware-blue-noise](https://github.com/HAOXUAN-stack/CG_Final_structure-aware-blue-noise), revision `a299d81803e184c36e3f5ed3a2416faa7a47ce09`. Preserve original attribution and history. This repository adds the Studio interface and creative graphics functions. The upstream checkout contains the original Python solver, dataset scripts, metrics, experiment/sweep scripts, figures and result files. It is **not** physically included in the source ZIP: the environment could inspect it via the GitHub connector but could not download the full repository. It is linked as a pinned Git submodule in the companion Git bundle. The supplied baseline Demo, evidence CSV files and assets are included in `reference/`.

### Fetch the original repository / 获取原始研究代码

If cloned from the companion Git bundle, run:

```sh
git submodule update --init --recursive
```

If using the plain source ZIP, run `python scripts/fetch_upstream.py` with Git installed and network access. It clones and checks out the locked upstream commit in `upstream/saot-research` without modifying the Studio. The script does not add a Git link to a new repository; use the Git bundle for that.

To reproduce the research, follow the upstream README and requirements in that checkout. The original `src/export_demo_data.py` exports 120 points, 16 outer iterations, seed 0 for each of three scenes with 12 variants per scene. The Studio data remain unchanged. The separate sweep correction above includes new runs.

## Demo usage / 操作

- Research Lab: choose Diagonal Bands / Sharp Edge / Camera; pick BNOT or SAOT-Full, or a recorded regularization weight. Click Run. The three sliders snap to supported combinations. Compare, 4× magnification, grayscale density background, points/strokes and displayed NN CV support inspection.
- Art Studio: load bunny or upload an image, choose a style/quality and Run. Browser sampling is not SAOT.
- Dimension Studio: load bunny and its paired depth image or import your own pair. Relief uses height fields; depth backprojection uses a relative-depth projection; mapping is geometric, not full 3D reconstruction.
- 3D Studio: select a sample or import OBJ, choose method, density and Run; inspect mesh/wireframe/point cloud. Sampling is area-weighted random, best-candidate or normal-variation-weighted, not a 3D SAOT solver.
- Cinema Studio: 2D or 3D sample or import, Run, play/pause; motion is artistic rather than solver convergence. No AI depth estimator in final.
- Run applies pending parameters. Reset cancels the sampling worker and clears current result while retaining input; video recording has a separate lock. Advanced options are conditional. Six themes and Chinese/English UI are preserved.

## Attribution and publication / 署名与发布

The original research, original code, data and assets belong to their respective contributors. The Studio extension was produced for the course project with user-directed ChatGPT assistance. The inspected upstream tree does not expose a LICENSE file. No new license is granted for upstream content by this package. Confirm permission with HAOXUAN, teammates and third-party asset owners before public redistribution; check dataset-specific terms (including BSDS). Prefer a private repository until confirmed. Do not claim the original solver or research innovations as new Studio authorship. No personal test photos are included in the source tree. The supplied evidence includes historical records; it is not new performance data.

See [research and presentation mapping](docs/RESEARCH_AND_DEMO.md), [source map](docs/SOURCE_MAP.md), [provenance](docs/PROVENANCE.md), and [validation](docs/VALIDATION.md).

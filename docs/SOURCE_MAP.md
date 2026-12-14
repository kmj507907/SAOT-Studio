# Source map / 源码定位

The final HTML was accumulated through successive revisions. These fragments preserve ordering and exact bytes; this is a reproducible extraction, not a full clean-room rewrite. Several old functions are overridden later. Trace the last assignments/handlers to understand active behavior. `scripts/build.py` replaces data tokens and concatenates the fragments, producing the exact original release.

| Source | Main responsibility / active symbols |
|---|---|
| web/index.template.html | HTML structure, control identifiers, canvas and timeline |
| web/styles.css | viewport fit, layout, six CSS theme variables |
| web/src/01-base-2d.js | image fields, density, sampling, paint, source UI, built-in mesh literal slot |
| web/src/02-model-workspace.js | mesh normalization, model workspace, OBJ import, initial rendering |
| web/src/03-research-data-and-runtime.js | embedded evidence slots; initial research runtime and Run state, base controls |
| web/src/04-transfers-and-spatial.js | recorded transfer helpers, spatial projection, continuous relief, animation/video helpers |
| web/src/05-research-and-worker.js | active researchUI6/drawR6/getV6; run6/task6/computeModel6; cancellation token, source/compare handling |
| web/src/06-advanced-controls.js | conditional controls, 3D animation, advanced expansion state |
| web/src/07-themes-and-samples.js | six themes, sample RGB/depth, parseOBJFinal, independent animation mesh input |
| web/src/08-fit-and-bootstrap.js | fit viewport, sample preview, 2D Cinema example, initialization |
| web/data/ORIGINAL.json | all 36 archived point sets and grayscale backgrounds |
| web/data/builtinMeshes.json | exact built-in triangle mesh definitions |
| web/data/EVIDENCE.json | historical bundled convergence GIF data URIs |
| web/data/UNIFORM.json, SUMMARY.json | historical evidence tables (not active research UI panels) |
| web/data/sampleColorFinal.json, sampleDepthFinal.json | exact embedded PNG data URLs |
| examples/ | extracted matching RGB/depth and sample OBJ files for external use |
| reference/pre_final_video/demo | original/fixed baseline and archive JSON, not edited |
| reference/pre_final_video/evidence | original experiment evidence, not edited |
| upstream/saot-research/src/saot.py | upstream numerical solver, accessible after submodule retrieval |
| upstream/saot-research/src/export_demo_data.py | upstream export; all other experiment/metric scripts kept upstream |

## Contributions and boundaries

Original research contributors: solver, three regularizers, evaluation, archived points and original demo. `pre_final_video`: fixed baseline UI and archived artifacts. Studio extension: five independent workspaces, compare/magnifier adaptations, manual Run and cancellable Reset, Worker computations, photo/mesh import, 2D rendering, geometry transforms, 3D surface sampling, animation, export, sample assets, dual-language UI, themes and responsive layout. No new solver regularizer is introduced. The archive preserves the approved release; no presentation redesign or functional changes are made in this packaging step.

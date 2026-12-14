# Provenance / 来源核查

Inspected upstream repository via GitHub connector, pinned commit `a299d81803e184c36e3f5ed3a2416faa7a47ce09` (commit metadata dated 2026-12-13 UTC); tree `701b6ed2395f9d3aa937f917b6bd72ac7c4ac00d`. `src/saot.py` blob `3f28bb949f861bd7cb2e910c6ea15d0f6fd73de1`; `src/export_demo_data.py` blob `a1e53ff1ea7bcb028e5229f66d60d925594cf8e1`.

| Path in upstream | Supplied ZIP counterpart | Git blob verification |
|---|---|---|
| demo/data_diagonal_bands.json | demo/data_diagonal_bands.json | identical (23112075b2f6af3d2d60a338860e0b9423c77e1f) |
| demo/data_sharp_edge.json | demo/data_sharp_edge.json | identical (f1f34a07cf40e83be35cbd9998db64b6d08efafc) |
| demo/data_camera.json | demo/data_camera.json | different blob (upstream 7d0291f325e148e2a965a6814901d41cf3f8333f; ZIP fb61a489766e2d23d4e8e58649b2541469a18e27). All 12 variants' numeric fields match per FNV-1a fingerprint; image data URI fingerprint differs. FNV is not a cryptographic proof. |
| demo/index.html | demo/index.html | different blob (upstream ec86a5366cfc3019290b7d647e9ccfa1f75756fb; ZIP e6b596db9a6992b1873b6de5157b0a3b1d80409d) |
| demo/data_bundle.js | demo/data_bundle.js | different blob (upstream 87f3d8329d722923b4611edd8f660a18c7aae157; ZIP e535d804b6a6ee857a25b37df4987d0f77744eb6) |
| results/main_metrics_soft.csv | evidence/main_metrics_soft.csv | identical ad0301efb172f05c5d53fdbce82a61c59f24ec4d |
| results/method_summary.csv | evidence/method_summary.csv | identical caa0376223f3ebab124c417d101e18245f31383d |
| results/paired_full_vs_bnot.csv | evidence/paired_full_vs_bnot.csv | identical f8633f595e8d73988f8acede8d677d44c303c46c |
| results/paired_drfull_vs_bnot.csv | evidence/paired_drfull_vs_bnot.csv | identical 2df6c29ca56cb6c81b463e7f64ad338902c9feb1 |
| results/uniform_metrics_soft.csv | evidence/uniform_metrics_soft.csv | identical 8965ff4ff5f681002283f9113b86094685c340b6 |

All 3 final embedded JSON scene objects compare equal, field by field, to supplied ZIP JSON. No silent replacement of the Camera background. Each scene has 12 variants and 120 points per variant. Bunny sample PNGs decoded from final match provided bunny PNGs byte for byte. `dist/SAOT_Studio_Final.html` is the supplied final file, not a newly modified UI. Prior development versions and private test images are deliberately excluded.

Network limitation: container could not resolve github.com; archive fetch failed. The upstream repository is pinned as a Git submodule in the companion bundle and is not physically included in the plain ZIP. Its complete checkout and Python solver reproduction require network and dependencies. No LICENSE file found in inspected upstream tree; review permissions before public redistribution.

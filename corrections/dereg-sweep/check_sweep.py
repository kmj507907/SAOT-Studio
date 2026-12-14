"""Validate the published tables without changing the upstream checkout."""
import csv
import math
from pathlib import Path
from collections import Counter
from statistics import mean

ROOT = Path(__file__).resolve().parent
def read(name):
    with (ROOT / name).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))

def key(row):
    return row["sweep_type"], row["image"], int(row["seed"]), float(row["parameter_value"])

data = read("sweep_metrics_soft_corrected.csv")
assert len(data) == len(set(map(key, data))) == 135
assert Counter(r["sweep_type"] for r in data) == dict(anisotropy=45, entropy=45, dereg=45)
for r in data:
    assert all(math.isfinite(float(v)) for k,v in r.items() if k not in ("method","image","sweep_type"))
    assert r["method"] == ("dr_full" if r["sweep_type"]=="dereg" else "full")
rows = [r for r in data if r["sweep_type"]=="dereg"]
assert set(map(key,rows)) == {("dereg",im,s,v) for im in ("sharp_edge","directional_wave","concentric_rings") for s in range(3) for v in (0,1,2,4,8)}
for m in read("means.csv"):
    group = [r for r in rows if float(r["parameter_value"])==float(m["parameter_value"])]
    for k in m.keys()-{"parameter_value"}:
        assert math.isclose(mean(float(r[k]) for r in group),float(m[k]),abs_tol=1e-12)
checks = read("coordinate_checks.csv")
assert len(checks)==45
for c in checks:
    assert (float(c["max_abs_coordinate_change"])>0)==(float(c["lambda_d"])>0)
print("PASS: 135 unique rows, 45 corrected rows, means and coordinate checks")

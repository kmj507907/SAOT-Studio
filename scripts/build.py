#!/usr/bin/env python3
"""Reassemble the tested single-file demo from the ordered source fragments."""
from pathlib import Path
import argparse, hashlib, json
ROOT = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(); parser.add_argument('--check',action='store_true'); args=parser.parse_args()
def read(p): return (ROOT/p).read_bytes().decode('utf-8')
m=json.loads(read('web/build-manifest.json'))
js=''.join(read(p) for p in m['scripts'])
for key, spec in m['assets'].items():
    token='@@SAOT_ASSET_'+key+'@@'
    assert js.count(token)==1, key
    js=js.replace(token,read(spec['literal']))
html=read('web/index.template.html').replace('@@SAOT_JS@@',js).replace('@@SAOT_CSS@@',read('web/styles.css')).encode('utf-8')
out=ROOT/m['output']
if args.check:
    assert out.read_bytes()==html, 'Source and committed distribution differ'
    assert hashlib.sha256(html).hexdigest()==m['original_sha256'], 'Original release hash differs'
    print('PASS: byte-identical source rebuild; SHA256',hashlib.sha256(html).hexdigest())
else:
    out.parent.mkdir(exist_ok=True);out.write_bytes(html);print(out)

#!/usr/bin/env python3
"""Fetch exact upstream revision without editing local research work."""
from pathlib import Path
import json, subprocess
root=Path(__file__).resolve().parents[1]
lock=json.loads((root/'upstream-lock.json').read_text())
path=root/lock['path']; path.parent.mkdir(exist_ok=True)
def git(*args): return subprocess.check_output(['git',*map(str,args)],text=True).strip()
if (path/'.git').exists():
    if git('-C',path,'status','--porcelain'):
        raise SystemExit('Upstream checkout contains local changes; refusing checkout')
    if git('-C',path,'rev-parse','HEAD') == lock['commit']:
        print('Already at pinned upstream:', lock['commit']); raise SystemExit(0)
else:
    if path.exists() and any(path.iterdir()): raise SystemExit('Refusing to overwrite nonempty directory')
    git('clone','--no-checkout',lock['repository'],path)
git('-C',path,'fetch','origin',lock['commit'])
git('-C',path,'checkout','--detach',lock['commit'])
assert git('-C',path,'rev-parse','HEAD')==lock['commit']
print('Pinned upstream:',lock['commit'])

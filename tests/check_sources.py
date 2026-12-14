from pathlib import Path
import json,hashlib,subprocess,sys,re,tempfile,base64
root=Path(__file__).resolve().parents[1]
subprocess.run([sys.executable,str(root/'scripts/build.py'),'--check'],check=True)
orig=json.loads((root/'web/data/ORIGINAL.json').read_text()); n=0
for scene,d in orig.items():
    assert d==json.loads((root/f'reference/pre_final_video/demo/data_{scene}.json').read_text()),scene
    assert len(d['variants'])==12
    for v in d['variants']:
        assert len(v['points'])==len(v['theta'])==len(v['coherence'])==120
        n+=1
assert n==36
for key,name in [('sampleColorFinal','bunny_color_2d.png'),('sampleDepthFinal','bunny_color_depth.png')]:
    uri=json.loads((root/f'web/data/{key}.json').read_text());assert base64.b64decode(uri.split(',')[1])==(root/'examples'/name).read_bytes()
html=(root/'dist/SAOT_Studio_Final.html').read_text();js=re.search(r'<script>(.*?)</script>',html,re.S).group(1)
with tempfile.TemporaryDirectory() as tmp:
    p=Path(tmp)/'studio.js';p.write_text(js,encoding='utf-8');subprocess.run(['node','--check',str(p)],check=True)
print('PASS: 36 archived variants, 120 points each, exact sample asset match, JavaScript syntax')

"""Check the static website before a Hosting release."""
from pathlib import Path
from html.parser import HTMLParser
import json, subprocess, tempfile
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1] / 'deskready-site' / 'public'
class Scripts(HTMLParser):
    def __init__(self):
        super().__init__()
        self.current = None
        self.scripts = []
    def handle_starttag(self, tag, attrs):
        if tag == 'script':
            attrs = dict(attrs)
            if not attrs.get('src') and attrs.get('type', '') in ('', 'text/javascript', 'application/javascript', 'module'):
                self.current = [attrs.get('type') == 'module', '']
        if tag in ('script','link','img','a'):
            attrs = dict(attrs)
            src = attrs.get('src') or attrs.get('href')
            if src and (src.startswith('/assets/') or src.startswith('/services/') or src.startswith('services/')):
                path=urlsplit(src).path
                if not (ROOT/path.lstrip('/')).is_file(): raise RuntimeError(f'Missing site asset: {src}')
    def handle_data(self, data):
        if self.current is not None: self.current[1] += data
    def handle_endtag(self, tag):
        if tag == 'script' and self.current is not None:
            self.scripts.append(self.current)
            self.current=None

with tempfile.TemporaryDirectory() as tmp:
    for p in ROOT.rglob('*.html'):
        parser=Scripts()
        parser.feed(p.read_text(encoding='utf-8'))
        for i,(module,script) in enumerate(parser.scripts):
            file=Path(tmp)/('script-'+str(i)+('.mjs' if module else '.js'))
            file.write_text(script,encoding='utf-8')
            subprocess.run(['node','--check',str(file)],check=True)
    for p in ROOT.rglob('*.js'):
        subprocess.run(['node','--check',str(p)],check=True)
config=json.loads((ROOT.parent/'firebase.json').read_text())
targets={x.get('target'):x for x in config['hosting']}
assert {'desktier','tierone-prep'} <= targets.keys()
assert all(targets[t]['public']=='public' for t in ('desktier','tierone-prep'))
rc=json.loads((ROOT.parent/'.firebaserc').read_text())
assert rc['targets']['deskready-l1-2026']['hosting']=={'desktier':['desktier'],'tierone-prep':['tierone-prep']}
print('Checked all public HTML/JS and verified Hosting targets.')

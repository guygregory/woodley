"""Render the actual opening scene and the default camera pictures for Places."""
import base64
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
import os
import shutil
import subprocess
import sys
import threading

from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
os.chdir(root)
out = root / '.test-output'
out.mkdir(exist_ok=True)
dest = root / 'map' / 'assets'
dest.mkdir(exist_ok=True)
subprocess.run(['node_modules/.bin/esbuild', 'tools/previews.js', '--bundle',
                '--format=esm', '--outfile=.test-output/preview.js'], check=True)
(out/'preview.html').write_text('<base href="../"><link rel="icon" href="data:,">'
                                '<script type="module" src=".test-output/preview.js"></script>')

class Quiet(SimpleHTTPRequestHandler):
    def log_message(self,*args):
        pass

with ThreadingHTTPServer(('127.0.0.1',0), partial(Quiet,directory=str(root))) as server, sync_playwright() as api:
    threading.Thread(target=server.serve_forever, daemon=True).start()
    browser=api.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH') or shutil.which('chromium'),
                                args=['--enable-unsafe-swiftshader'])
    page=browser.new_page(viewport={'width':1400,'height':900},device_scale_factor=1)
    page.on('console',lambda m: print(m.text) if m.type=='error' else None)
    page.on('pageerror',lambda e: print(e))
    page.goto(f'http://127.0.0.1:{server.server_port}/.test-output/preview.html')
    page.wait_for_function('Boolean(window.drawPreset || window.failed)',timeout=60000)
    def render(name,*args):
        if len(sys.argv)>1 and name not in sys.argv[1:]:
            return
        raw=page.evaluate('args=>window.drawPreset(...args)',list(args))
        if not raw.startswith('data:image/webp;base64,'):
            raise ValueError(name)
        file=dest/(name+'.webp')
        file.write_bytes(base64.b64decode(raw.split(',')[1]))
        print(name,file.stat().st_size,flush=True)
    render('opening','school',1440,834,335,106)
    render('playground','school',1230,594,0,0,[781.5,740,65,356,53,2027])
    render('green-six','road',940,605,0,0,[715.3,158.5,31,133,29,2027])
    render('green-five','road',940,605,0,0,[715.3,158.5,32,239,32,2027])
    for year in (1974,2027):
        render('green-'+str(year),'road',1134,664,0,0,[734,110,48,216,57,year])
    render('cinema-parking','showcase',1230,594,0,0,[705,-551,73,326,47,2017])
    render('five-guys','showcase',1230,594,0,0,[705,-551,73,326,47,2027])
    render('cinema','showcase',1230,594,0,0,[695,-449,47,343,17,1996])
    for name in page.evaluate('window.presetNames'):
        render(name,name)
    browser.close()
    server.shutdown()

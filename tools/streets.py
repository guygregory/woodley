"""Draw registered perspective pairs with the map renderer, for all devices.

Run python3 tools/streets.py to refresh everything. Supply one or more slugs
as arguments to work on individual pictures, or --missing after an interruption.
Each pair has exactly one camera and light. Only the date, and where documented
the flood level, may differ. These are illustrations, never archive evidence.
"""
import argparse
import base64
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
from pathlib import Path
import os
import shutil
import subprocess
import threading
import time

from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parents[1]
out = root / '.test-output'
dest = root / 'map' / 'views'


class Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def draw(jobs, width=1485, height=900):
    out.mkdir(exist_ok=True)
    dest.mkdir(exist_ok=True)
    subprocess.run(['node_modules/.bin/esbuild', 'tools/streets.js', '--bundle',
                    '--format=esm', '--outfile=.test-output/public-scenes.js'], check=True)
    (out/'scenes.html').write_text('<base href="../"><link rel="icon" href="data:,">'
                                   '<script type="module" src=".test-output/public-scenes.js"></script>')
    with ThreadingHTTPServer(('127.0.0.1', 0), partial(Quiet, directory=str(root))) as server, sync_playwright() as api:
        threading.Thread(target=server.serve_forever, daemon=True).start()
        browser = api.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH') or shutil.which('chromium'),
                                      args=['--enable-unsafe-swiftshader', '--disable-dev-shm-usage'])
        page = browser.new_page(viewport={'width': width, 'height': height}, device_scale_factor=1)
        errors = []
        page.on('console', lambda m: errors.append(m.text) if m.type == 'error' else None)
        page.on('pageerror', lambda e: errors.append(str(e)))
        page.goto(f'http://127.0.0.1:{server.server_port}/.test-output/scenes.html')
        page.wait_for_function('Boolean(window.drawPicture || window.failed)', timeout=90000)
        for place, year, recipe, path in jobs:
            start = time.monotonic()
            frame = page.evaluate('args=>window.drawPicture(...args)', [place, year, recipe, width, height, .915])
            image = frame.pop('image')
            if errors or not image.startswith('data:image/webp;base64,'):
                raise RuntimeError(f'{path.name} {errors}')
            path.write_bytes(base64.b64decode(image.split(',')[1], validate=True))
            print(path.name, path.stat().st_size, round(time.monotonic()-start, 2), 's', flush=True)
        browser.close()
        server.shutdown()


if __name__ == '__main__':
    os.chdir(root)
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('ids', nargs='*')
    parser.add_argument('--missing', action='store_true')
    args = parser.parse_args()
    scenes = json.loads((root / 'research/data/scenes.json').read_text())
    unknown = set(args.ids) - {s['id'] for s in scenes} - {'green-path'}
    if unknown:
        parser.error('Unknown scenes ' + ', '.join(sorted(unknown)))
    jobs = []
    for scene in scenes:
        if args.ids and scene['id'] not in args.ids:
            continue
        for year in scene['years']:
            name = dest / f"{scene['id']}-{year}.webp"
            if args.missing and name.is_file():
                continue
            params = dict(scene['camera'])
            if str(year) in scene.get('water', {}):
                params['water'] = scene['water'][str(year)]
            jobs.append((scene['place'], year, params, name))
    if jobs:
        draw(jobs)
    if not args.ids or 'green-path' in args.ids:
        # One illustrative view across the green for the model notes.
        # Same georeferenced perspective renderer as the comparison pairs.
        name = root/'map/assets/green-path.webp'
        if not args.missing or not name.is_file():
            camera = dict(eye=[733.72362,110.61316,15.22], look=[723.98627,126.9283,8.86269],
                          fov=95, light=[-430,1110,536])
            draw([('road',2027,camera,name)],1100,825)

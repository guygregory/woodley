"""Assemble a dated Blender landscape from the same data and placements as the website."""
import argparse
import base64
import json
import os
import shutil
import subprocess
import tempfile
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from playwright.sync_api import sync_playwright
from packing import compact

ROOT = Path(__file__).resolve().parents[2]
CACHE = ROOT / '.terrain-cache'
AREAS = {
    # Whole 200 m tiles in the atlas system. Edges are west, south, east, north.
    'rivermead': (400, -200, 1200, 1200),
    'school': (400, 400, 1200, 1200),
    'road': (400, -200, 1000, 600),
    'valley': (0, -1000, 1600, 200),
    'centre': (-200, 600, 600, 1800),
    'fields': (400, -600, 2000, 1200),
    'woodley': (-800, -1200, 2400, 2000)
}


def args():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--year', type=int, default=1967)
    parser.add_argument('--area', choices=AREAS, default='rivermead')
    parser.add_argument('--weather', choices=['normal', 'dry', 'flood'], default='normal')
    parser.add_argument('--resolution', type=int, choices=(256, 384, 448, 512, 1024, 1536, 2048),
                        help='Pixels on each side of a 200 m terrain texture')
    parser.add_argument('--detail', choices=['light', 'medium', 'high'])
    parser.add_argument('--output', type=Path)
    parser.add_argument('--replace', action='store_true', help='Allow overwriting the named output')
    parser.add_argument('--cache-only', action='store_true', help='Save the intermediate files for inspection')
    p = parser.parse_args()
    if not 1820 <= p.year <= 2027:
        parser.error('Choose a model year in 1820–2027')
    if (p.weather == 'dry' and p.year != 1959) or (p.weather == 'flood' and p.year != 2007):
        parser.error('Use dry with 1959, or flood with 2007')
    p.output = (p.output or ROOT / '.test-output' / f'{p.area.capitalize()}-{p.year}.blend').resolve()
    if p.output.suffix != '.blend' or p.output == (ROOT / 'models' / 'Woodley.blend').resolve():
        parser.error('Choose a new .blend, separate from the mesh library')
    if p.output.exists() and not (p.replace or p.cache_only):
        parser.error(f'{p.output} exists. Choose --output or use --replace')
    many = p.area == 'woodley'
    p.resolution = p.resolution or (448 if many else 1024)
    p.detail = p.detail or ('medium' if many else 'high')
    return p


class Local(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def end_headers(self):
        self.send_header('Cache-Control', 'no-store')
        super().end_headers()


def collect(p, work):
    # Serve a temporary page over the loopback interface so fetch() and
    # canvas work even without access to any external sites.
    script = work / 'scene.js'
    subprocess.run([str(ROOT / 'node_modules/.bin/esbuild'), 'tools/blender/scene.js',
                    '--bundle', '--format=esm', '--outfile=' + str(script)], cwd=ROOT, check=True)
    entry = work / 'scene.html'
    entry.write_text('<base href="/"><link rel="icon" href="data:,"><script type="module" src="/' +
                     script.relative_to(ROOT).as_posix() + '"></script>', encoding='utf-8')
    with ThreadingHTTPServer(('127.0.0.1', 0), partial(Local, directory=str(ROOT))) as server, sync_playwright() as api:
        threading.Thread(target=server.serve_forever, daemon=True).start()
        try:
            browser = api.chromium.launch(executable_path=os.getenv('CHROMIUM_PATH') or shutil.which('chromium'))
            page = browser.new_page()
            page.on('pageerror', lambda e: print('Error preparing the scene', e, flush=True))
            page.goto(f'http://127.0.0.1:{server.server_port}/' + entry.relative_to(ROOT).as_posix())
            scene = page.evaluate('(p)=>window.buildScene(p)', {
                'year': p.year, 'area': p.area, 'weather': p.weather, 'bounds': AREAS[p.area],
                'pixels': {'light': .68, 'medium': 1.2, 'high': 6.6}[p.detail]
            })
            scene.update(area=p.area, detail=p.detail, resolution=p.resolution)
            print(f"{p.area} {p.year}, {len(scene['instances']):,} objects, {scene['tileCount']} tiles",
                  flush=True)
            for key in ('coordinates', 'colours'):
                (work / (key + '.raw')).write_bytes(base64.b64decode(scene.pop(key)))
            # Encode one tile at a time to cap the memory cost of the whole town.
            for i in range(scene['tileCount']):
                tile = page.evaluate('(p)=>window.groundTile(p)', {
                    'id': i, 'size': p.resolution, 'steps': 32 if p.detail == 'light' else 64})
                (work / f'{i}.png').write_bytes(compact(base64.b64decode(tile.pop('png'))))
                (work / f'{i}.json').write_text(json.dumps(tile), encoding='utf-8')
            (work / 'scene.json').write_text(json.dumps(scene), encoding='utf-8')
            browser.close()
        finally:
            server.shutdown()


def main():
    p = args()
    CACHE.mkdir(exist_ok=True)
    if p.cache_only:
        work = Path(tempfile.mkdtemp(prefix='scene-', dir=CACHE))
        print(work, flush=True)
        collect(p, work)
        return
    p.output.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='scene-', dir=CACHE) as folder:
        work = Path(folder)
        collect(p, work)
        subprocess.run([os.getenv('BLENDER', 'blender'), '--background', '--factory-startup', '-t', '3',
                        '--python-exit-code', '1', '--python', 'tools/blender/assemble.py', '--', str(work)],
                       check=True, cwd=ROOT)
        result = work / 'assembled.blend'
        print(f'Saved {p.output} ({result.stat().st_size / 1048576:.1f} MiB)')
        shutil.move(str(result), str(p.output))


if __name__ == '__main__':
    main()

"""Offline checks for the Woodley research, both classroom editions and local links."""

import hashlib
import math
import re
import xml.etree.ElementTree as ET
from functools import lru_cache
from urllib.parse import unquote, urlsplit

from pack import ROOT, build, data, related_views
import comparisons
import timeline
import media


def require(condition, detail):
    if not condition:
        raise ValueError(detail)


def index(rows):
    result = {row['id']: row for row in rows}
    require(len(rows) == len(result) and all(result), 'Duplicate or empty ID')
    return result


def links(keys, records, label):
    missing = set(keys) - records.keys()
    require(not missing, f'{label} has missing references {missing}')


def within(point, bbox):
    x, y = point
    left, bottom, right, top = bbox
    require(left <= x <= right and bottom <= y <= top, f'Point outside study area {point}')


def check_grid(frame, assets):
    asset = assets[frame['asset']]
    require(asset['source'] == frame['source'], frame)
    width, height = frame['size_px']
    e0, n0 = frame['grid_en_m']
    u0, v0 = frame['grid_px']
    sx, sy = frame['step_100m_px']

    def en(uv):
        u, v = uv
        require(0 <= u < width and 0 <= v < height, frame)
        return e0 + (u-u0)*100/sx, n0 - (v-v0)*100/sy

    for p in frame['points']:
        require([round(t/5)*5 for t in en(p['px'])] == p['approx_en_m'], p)
    for line in frame['lines']:
        d = math.dist(en(line['from_px']), en(line['to_px']))
        require(round(d/5)*5 == line['approx_length_m'], line)


@lru_cache(None)
def anchors(file):
    # Project links use simple unique headings or explicit named anchors.
    text = file.read_text(encoding='utf-8')
    names = set(re.findall(r'<a name="([^"]+)"', text))
    for heading in re.findall(r'^#{1,6} +(.+)$', text, re.M):
        names.add(re.sub(r'[^\w -]', '', heading.lower()).replace(' ', '-'))
    return names


def local_link(file, href):
    path, _, frag = unquote(href).partition('#')
    dest = (file.parent / path).resolve() if path else file
    require(dest.is_relative_to(ROOT.parent) and dest.is_file(), f'{file.name} → {href}')
    if frag and dest.suffix == '.md':
        require(frag in anchors(dest), f'{file.name} → missing section {href}')


def check_markdown(sources):
    count = 0
    register = ROOT / 'sources.md'
    for file in [ROOT.parent / 'README.md', *ROOT.rglob('*.md')]:
        text = file.read_text(encoding='utf-8')
        require(not re.search(r'\{[A-Z]\d\d[^}]*\}', text), f'Unlinked reference in {file}')
        for href in re.findall(r'\]\(([^)\n]+)\)', text):
            if not href.startswith(('https://', 'http://')):
                local_link(file, href)
                count += 1
    body = register.read_text(encoding='utf-8')
    for code, src in sources.items():
        require(code.lower() in anchors(register), code)
        section = body.split('### ' + code + '\n')[1].split('\n### ')[0]
        require(all(src[k] in section for k in ('title', 'url', 'locator', 'other_url')), code)
    return count


def main():
    source = index(data('sources'))
    atlas = data('places')
    place = index(atlas['places'])
    card = index(data('evidence'))
    event = index(data('timeline'))
    require(timeline.PATH.read_text(encoding='utf-8') == timeline.build(), 'Run python3 research/tools/timeline.py')
    trail = index(data('trails'))
    assets = index(data('maps') + data('photos'))
    views = index(data('viewpoints')['views'])
    grid = data('measurements')
    gallery = data('gallery')
    require(atlas['crs'] == grid['crs'] == data('viewpoints')['crs'] == 'EPSG:27700', 'CRS')
    require('george' not in place and 'triangle' not in place and
            place['showcase']['name']=='Showcase Roundabout' and place['bridge']['name']=='Loddon Bridge', 'Current stops')
    require(len(place) == 10, 'Check study coverage')
    for group in [place, card]:
        require([r['number'] for r in group.values()] == list(range(1, len(group)+1)), 'Number order')
    for group in (gallery, card.values(), views.values()):
        require({r['place'] for r in group} == set(place), 'Missing place')
    svg = ET.parse(ROOT / 'assets/locator.svg')
    require({a.get('data-stop') for a in svg.iter() if a.get('data-stop')} == set(place), 'SVG pins')
    for p in list(place.values()) + atlas['nearby']:
        e, n = p['easting'], p['northing']
        within((e, n), atlas['bbox'])
        links(p['sources'], source, p['name'])
        if 'chapter' in p:
            local_link(ROOT / 'README.md', p['chapter'])
            require(p['grid100m'] == f'SU {e%100000//100:03} {n%100000//100:03}', p['id'])
        else:
            require(p['place'] in place, p['name'])
    for code, s in source.items():
        for key in ('url', 'other_url'):
            if key == 'url' or s[key]:
                u = urlsplit(s[key])
                require(u.scheme == 'https' and u.hostname and not u.username, code)
    require({k for a in assets.values() for k in a['places']} == set(place), 'Picture coverage')
    for a in assets.values():
        require(a['places'], a['id'])
        links(a['places'], place, a['id'])
        f = ROOT / a['file']
        require(a['original'] == source[a['source']]['url'], f)
        require(all(a[k] for k in ('credit', 'license', 'license_url', 'alt', 'change')), f)
        require(hashlib.sha256(f.read_bytes()).hexdigest() == a['sha256'], f)
        if a['kind'] == 'map':
            x, y, w, h = a['region_px']
            require(x >= 0 and y >= 0 and w > 0 and h > 0 and
                    x+w <= a['width_px'] and y+h <= a['height_px'], f)
    for frame in grid['frames']:
        check_grid(frame, assets)
    require(event['accident']['teacher_only'], 'Construction incident must stay in teacher context')
    prev = 0
    for code, e in event.items():
        require(prev <= e['start_year'] <= e['end_year'], code)
        prev = e['start_year']
        require(e['basis'] in ('record', 'image', 'account', 'map', 'proposal', 'catalogue'), code)
        require(e['sources'] and e['places'] and e['limit'] and e['finding'], code)
        links(e['sources'], source, code)
        links(e['places'], place, code)
        for k in e['pairs']:
            require(card[k]['place'] in e['places'], code)
    for code, c in card.items():
        links(c['sources'], source, code)
        require(len(c['panels']) == 2 and c['years'] and c['originals'], code)
        for panel in c['panels']:
            require(panel['alt'] and panel['source'] in c['sources'], code)
            if panel['kind'] == 'text':
                require(panel['text'] and panel['style'], code)
            else:
                a = assets[panel['asset']]
                require(panel['kind'] == a['kind'] and panel['source'] == a['source'], code)
                require(c['place'] in a['places'], code)
    for item in [*gallery, *card.values()]:
        if 'pair' in item:
            require(card[item['pair']]['place'] == item['place'], item['title'])
        for ref in item['originals']:
            require(ref['target'] in ('url', 'other_url') and source[ref['source']][ref['target']], ref)
            require(ref['page'] is None or ref['page'] > 0, ref)
            if 'sources' in item:
                require(ref['source'] in item['sources'], ref)
    for v in views.values():
        require(card[v['pair']]['place'] == v['place'] and v['width_m'] > 0, v['id'])
        within(v['target_en_m'], atlas['bbox'])
        links(v['events'], event, v['id'])
    for t in trail.values():
        links(t['cards'], card, t['id'])
    require((ROOT/'up-close.md').read_text(encoding='utf-8') == comparisons.build(), 'Rebuild with comparisons.py')
    count = check_markdown(source)
    register = (ROOT / 'media.md').read_text(encoding='utf-8')
    require(media.updated(register) == register, 'Refresh the illustrated registers with media.py')
    require((ROOT / 'classroom/woodley.html').read_text(encoding='utf-8') == build(), 'Rebuild with pack.py')
    pdf = (ROOT / 'classroom/woodley.pdf').read_bytes()
    # The bundled ReportLab edition has uncompressed page dictionaries.
    pages = len(re.findall(rb'/Type\s*/Page\b', pdf))
    require(pages == 4 + len(card)*2, 'Rebuild the printable edition')
    # An answer page can point to a second comparison for the same place.
    # Count the links rather than accepting a single link on an index page.
    choices = related_views(data('evidence'))
    expected = [item['id'] for group in choices.values() for item in group]
    require(set(expected)=={s['id'] for s in data('scenes')}, 'Missing model comparison in teacher materials')
    found = re.findall(rb'https://woodley.guygregory.com/#scene=([a-z0-9-]+)',pdf)
    require([s.decode() for s in found] == expected, 'Check model links in the printable edition')
    sheet = (ROOT / 'classroom/shapes.pdf').read_bytes()
    require(len(re.findall(rb'/Type\s*/Page\b', sheet)) == 2, 'Check the shape card handout')
    for code in ['M16','M17','T24','T28','T39','T50']:
        url=source[code]['other_url' if code=='T50' else 'url']
        require(url.encode('ascii') in sheet, 'Rebuild the shape card links for '+code)
    print(f'OK · {len(place)} places · {len(views)} views · {len(event)} dates · {len(source)} references')
    print(f'{count} local links · {len(assets)} image hashes · {len(card)} pairs · {len(trail)} trails · {pages} pages')


if __name__ == '__main__':
    main()

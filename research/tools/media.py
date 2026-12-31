"""Refresh the two illustrated registers in media.md from the licensed files."""
from datetime import date
from itertools import groupby
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]


def read(name):
    return json.loads((ROOT / 'data' / (name + '.json')).read_text(encoding='utf-8'))


def link(text, url):
    return '[' + text.replace('|', '&#124;').replace('[', r'\[').replace(']', r'\]') + '](' + url + ')'


def source(code):
    return link(code, 'sources.md#' + code.lower())


def extract(item):
    return link(item['alt'], item['file'])


def updated(page):
    sources = {s['id']: s for s in read('sources')}
    head, body = page.split('| Original and date | Open a local extract |\n')
    middle = body[body.index('The [1820 Woodley map]'):].split('| Date and original | Credit and terms | View |\n')[0]
    tail = page[page.index('## What can go on GitHub Pages?'):]
    maps = ['| Original and date | Open a local extract |', '|---|---|']
    key = lambda row: row['source']
    for code, group in groupby(sorted(read('maps'), key=key), key):
        record = sources[code]
        label = link(record['title'], record['url']) + '<br>' + record['date'] + ' ' + source(code)
        items = '<br>'.join(extract(item) for item in group)
        maps.append(f'| {label} | {items} |')
    photos = ['| Date and original | Credit and terms | View |', '|---|---|---|']
    for item in read('photos'):
        d = item['date']
        if len(d) == 10:
            d = date.fromisoformat(d).strftime('%d %B %Y').lstrip('0')
        title = link(item['title'], item['original']) + ' ' + source(item['source'])
        credit = item['credit'] + ' · ' + link(item['license'], item['license_url'])
        photos.append(f'| {d} · {title} | {credit} | {extract(item)} |')
    return head + '\n'.join(maps) + '\n\n' + middle + '\n'.join(photos) + '\n\n' + tail


if __name__ == '__main__':
    f = ROOT / 'media.md'
    f.write_text(updated(f.read_text(encoding='utf-8')), encoding='utf-8')

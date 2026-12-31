"""Refresh the readable timeline from the same dated evidence as the map."""

import re

from pack import ROOT, data

PATH = ROOT / 'timeline.md'


def build():
    places = {p['id']: p for p in data('places')['places']}
    activities = {e['id']: e['number'] for e in data('evidence')}
    events = data('timeline')
    # The introduction and section headings are edited in Markdown.
    sections = re.split(r'(?=<a name="years-\d+">)', PATH.read_text(encoding='utf-8'))
    dates = [int(s.split('"')[1][6:]) for s in sections[1:]]
    text = [sections[0].strip()]
    for start, end, section in zip(dates, dates[1:]+[2027], sections[1:]):
        heading = section.split('|---|---|---|')[0]
        rows = [heading+'|---|---|---|']
        for e in events:
            if not start <= e['start_year'] < end:
                continue
            p = places[e['places'][0]]
            name = f"[{p['name']}]({p['chapter']})"
            if set(e['places']) == places.keys():
                name = '[All places](README.md)'
            if e['pairs']:
                name += ' · Pair ' + ', '.join(f'{activities[k]:02}' for k in e['pairs'])
            refs = ' '.join(f'[{code}](sources.md#{code.lower()})' for code in e['sources'])
            rows.append(f"| **{e['date']}**<br>{e['basis']} | {name}<br>{e['finding']} {refs} | {e['limit']} |")
        text.append('\n'.join(rows))
    return '\n\n'.join(text)+'\n'


if __name__ == '__main__':
    PATH.write_text(build(), encoding='utf-8')

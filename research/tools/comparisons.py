"""Make the linked teacher index from the same comparison data as the map."""
from pack import ROOT, data

BASE = 'https://woodley.guygregory.com/'


def build():
    places = data('places')['places']
    scenes = data('scenes')
    pins = data('scene-pins')
    kinds = {'record': 'In the evidence', 'estimate': 'Our best guess', 'artist': 'An artist’s choice'}
    activities = {row['id']: row for row in data('evidence')}
    media = {row['id']: row for row in data('maps') + data('photos')}
    first = [
        '# Woodley from the same spot',
        '',
        '[Map](' + BASE + ') · [Teacher guide](classroom/README.md) · '
        '[Research by place](README.md) · [Source register](sources.md) · [Picture credits](media.md)',
        '',
        f'Choose one of {len(scenes)} comparisons. Each opens two **reconstructions** from the same position. '
        'Ask children to point to one thing that stays and one that changes. Slide slowly. '
        'Use **Show a clue** if needed, then **Look at the evidence**. '
        'The pictures and documents in that section are the records to check. '
        'A model can suggest an answer. It cannot prove it.',
        '',
        'The teacher can open the corresponding **picture pair** in the map or use its two page numbers in '
        '[the printable pack](classroom/woodley.pdf). Preview external documents before sharing them with a class. '
        'Some of the original sheets open at full size. Use the local crop first.',
        '',
        'Choose **Evidence** to reveal numbered pins. A pin belongs to one year. If it is behind the divider, '
        'choose its name to show that year. Open a local map or photograph, then go back to the same point. '
        'A **Compare** picture gives context and may be from another date. The reference beside each clue below '
        'identifies the record to check. The newspaper source J30 is for a teacher to review privately.',
        '',
        'For a first investigation at Rivermead Primary, find the same roof on both sides of '
        '[the field comparison](' + BASE + '#scene=field-gate). Trace the grass with a finger. '
        'Find the two small fences in the later view. What could a photograph tell us that a plan could miss? '
        'Compare the view with the letter from school and the aerial photographs in [the school history](rivermead-school.md#play-on-the-grass).',
        '',
        '## Choose a place',
        '',
    ]
    details = []
    for place in places:
        key = place['id']
        group = [s for s in scenes if s['place'] == key]
        name = place['name']
        first.append(f"- [{name}](#{key}) · " + ' · '.join(
            f"[{row['title']}]({BASE}#scene={row['id']})" for row in group))
        details.extend(['', f'<a name="{key}"></a>', '', f'## {name}', '',
                        f"[Read the history]({place['chapter']})", ''])
        for view in group:
            a, b = view['years']
            card = activities[view['pair']]
            number = card['number']
            refs = ' · '.join(f'[{k}](sources.md#{k.lower()})' for k in view['refs'])
            pictures = ' · '.join(f"[{label}]({media[k]['file']})" for k, label in view['assets'])
            title = f"[{view['title']}]({BASE}#scene={view['id']})"
            activity = f"[Picture pair {number:02d}]({BASE}#pair={card['id']}&pictures=on)"
            clues = []
            for i, pin in enumerate(pins[view['id']], 1):
                doc = pin['source']
                clues.append(f"{i}. **{pin['year']} · {pin['title']}** · {kinds[pin['kind']]} · "
                             f"[{doc}](sources.md#{doc.lower()})<br>\n   {pin['text']}")
            details.extend([
                f"### {title} · {a} and {b}", '',
                f"**{view['question']}** {view['answer']}", '',
                f"**For the teacher.** {view['detail']}", '',
                '\n'.join(clues), '',
                f"{pictures} · {activity} · Pages {number*2+3}–{number*2+4}", '',
                f"Records · {refs}", '',
            ])
    methods = [
        '## What stays fixed',
        '',
        'The two renders use the same position, target, lens, image size and direction of sunlight. '
        'The 3D map opens a separate overhead view of the same site. '
        'A historic photograph may have been taken at another angle. '
        'The dates mark evidence or teaching choices. They rarely tell us the exact day something changed.',
        '',
        'The 2027 view carries the most recent evidence available by 31 December 2026 forward for classroom use. '
        'Light, small fittings, colours, cars, vegetation and water heights include estimates. '
        'Start with the [building notes](../models/evidence.md) for individual decisions and '
        '[the register](sources.md) for dates and document locations.',
        '',
        'The website and the [Blender files](../models/README.md) read the same [cameras](data/scenes.json). '
        'The files use metres. The camera conversion is documented in the [data guide](data/README.md). '
        'Different renderers produce different shadows and reflections.',
        '',
        '© OpenStreetMap contributors. © Environment Agency. Ordnance Survey extracts reproduced with the permission of the '
        '[National Library of Scotland](https://maps.nls.uk/). [Licences](../map/NOTICE.md) · [Photographers and credits](media.md).',
    ]
    return '\n'.join(first + details + methods) + '\n'


if __name__ == '__main__':
    (ROOT / 'up-close.md').write_text(build(), encoding='utf-8')

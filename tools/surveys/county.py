"""Fit one local similarity per County Series scan, using later OS maps.

The correspondences are selected by eye. The separate comparison features
measure agreement between two drawings. No model coordinates enter the fit.
Run from the repository root with python3 tools/surveys/county.py.
"""
import math

from register import HERE, ROOT, location, read, write


def solve(data, grids, verbose=False):
    frames = data['regions']
    marks = data['features']
    images = {a['id']: a for a in read(ROOT/'research/data/maps.json')}
    example = {a['source']:a for a in images.values()}
    used = set()

    def point(observation, sheet):
        frame, px, py = observation
        r = frames[frame]
        source = r['source']
        used.add(frame)
        w, h = r['size']
        x, y, rw, rh = r['region_px']
        assert 0 <= px < w and 0 <= py < h
        a = example[source]
        assert 0 <= x < x+rw <= a['width_px'] and 0 <= y < y+rh <= a['height_px']
        assert r['url'] == a['download'].rsplit('/', 4)[0] + f'/{x},{y},{rw},{rh}/!512,512/0/default.jpg'
        assert len(bytes.fromhex(r['sha256'])) == 32
        if frame in images:
            assert r['sha256'] == images[frame]['sha256']
        u, v = x + px*rw/w, y + py*rh/h
        if sheet:
            assert source == sheet
            # Complex coordinates increase up the sheet, not down the image.
            return complex(u, -v)
        return complex(*location(grids[source], u, v))

    result = {}
    for name, sheet in data['sheets'].items():
        def pairs(observations):
            return [(point(pos, name), point(marks[k]['later'], None)) for k, pos in observations.items()]
        controls = pairs(sheet['fit'])
        other = pairs(sheet['compare'])
        assert not set(sheet['fit']).intersection(sheet['compare'])
        assert len(controls) >= 4 and len(other) >= 3
        # Ordinary least squares with one scale and rotation. In particular
        # no area of the image is stretched to improve a local match.
        z = sum(a for a,b in controls) / len(controls)
        w = sum(b for a,b in controls) / len(controls)
        m = sum((a-z).conjugate()*(b-w) for a,b in controls) / sum(abs(a-z)**2 for a,b in controls)
        offset = w - m*z
        # Same x/y representation as the printed grids. Separating the
        # offset near Woodley keeps precision when placing small crops.
        en = (476000,172000)
        u, v = m.real, m.imag
        item = dict(kind='county',grid=sheet['sheet'],year=sheet['year'],origin=list(en),
                    x=[round(q,10) for q in (100/u, -v/u, (en[0]-offset.real)/u)],
                    y=[round(q,10) for q in (100/u,  v/u, (offset.imag-en[1])/u)])
        err = []
        for i, (s, dest) in enumerate(controls+other):
            p = complex(*location(item, s.real, -s.imag))
            assert abs(p-(s*m+offset)) < .00001
            if i>=len(controls):
                err.append(abs(p-dest))
        rms = math.sqrt(sum(d*d for d in err) / len(err))
        item.update(fit=len(controls),checks=len(other),rms_m=round(rms,2),max_m=round(max(err),2))
        result[name] = item
        if verbose:
            print(name, len(controls), len(other), item['rms_m'], item['max_m'],
                  ', '.join(f'{k} {d:.1f} m' for k,d in zip(sheet['compare'],err)))
    assert used == frames.keys()
    return result


if __name__ == '__main__':
    sheets = solve(read(HERE/'anchors.json'),read(HERE/'sheets.json'),True)
    write(HERE/'county.json',sheets)
    print(len(sheets), 'county sheets,',sum(s['fit'] for s in sheets.values()),'pairs and',
          sum(s['checks'] for s in sheets.values()),'comparisons')

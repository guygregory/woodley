# The landscape data

[Explore Woodley](https://woodley.guygregory.com/) · [Construction and sources by place](../../models/evidence.md) · [Research register](../../research/sources.md) · [Credits](../NOTICE.md)

These files are the data read by the atlas. The quantities below describe a model. A dated observation, a plausible period for background scenery and a known opening day carry different meanings.

## Reuse and attribution

**© [OpenStreetMap contributors](https://www.openstreetmap.org/copyright).** The derived geographical database in this directory is offered under the [Open Database Licence 1.0](https://opendatacommons.org/licenses/odbl/1-0/). The links below give its complete machine-readable files. OSM also informs the placement of features in the [model catalogue](../models/inventory.json) and [local alterations](../src/periods.js). The same terms cover the derived geographical data in the [assembled Blender landscapes](../../models/README.md) and in those files. Other rights in the original works remain with their respective owners.

**© Environment Agency copyright and/or database right 2025. All rights reserved.** The underlying Environment Agency LIDAR data are available under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). The 2025 composite combines flights made at different times. It is a modern starting point. It cannot establish ground levels or trees in the past.

Historical Ordnance Survey extracts and measurements are reproduced with the permission of the [National Library of Scotland](https://maps.nls.uk/), [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). The [extract register](../../research/data/maps.json) identifies each sheet, region, original URL and change. The original images are separate from the model database.

| Download | Contents and units |
|---|---|
| [relief.bin.gz](relief.bin.gz) | Five square elevation grids, 1,025 × 1,025 samples each at 3.125 m. See the decoding note below. |
| [buildings.json.gz](buildings.json.gz) | 12,401 fitted envelopes. Each row gives x, y, width, depth, angle in radians, model height, first display year, type, estimated frontage setback and, for larger blocks, footprint vertices. |
| [lines.json.gz](lines.json.gz) | 3,492 line records. Each row gives type, first display year, flag (0 ground, 1 deck, 2 roundabout), nominal width, OSM way ID and vertices. A route can span many records. |
| [junctions.json](junctions.json) | Lane counts, direction, turn arrows where recorded, 33 traffic signal and crossing nodes, and two bus stops on the A329. Keyed to OSM way IDs in the line records. Each fixture gives ID, type, x, y and the local direction in radians. |
| [areas.json.gz](areas.json.gz) | 309 area records. Each row gives cover, first display year, exterior ring and optional interior rings. |
| [trees.json.gz](trees.json.gz) | 15,751 candidate crowns. Each row gives x, y, estimated height and radius. These are local maxima away from roofs and roads. |
| [rivermead.json](rivermead.json) | Street groups and their plots in the atlas frame. The western court uses its own frame below. |
| [rivermead-green.json](rivermead-green.json) | [Western terraces and garages](../../models/evidence.md#the-bend-and-the-western-rows). The datum gives x, y and rotation in degrees. Each plot gives local u, v, extra rotation, ground level, type, width, depth, height and a count or design variant. Start years are inclusive and end years exclusive. |
| [inventory.json](../models/inventory.json) | Blender mesh dimensions, grid placements, time intervals and source IDs. Yaw here is in degrees. |

Vertices are flat lists of alternating x and y. Plan units are metres on the British National Grid, EPSG 27700. Add 476000 to x for easting and 172000 to y for northing. The model bounds are E 475200–478400 and N 170800–174000, a 3.2 km square. Detailed work is concentrated within the ten places. Geometry outside the square may be clipped.

### Heights

Read gzip, then little-endian signed 16-bit integers in row-major order, north to south. The first plane is modern relief in 5 cm units above a 35 m ODN datum. Each later plane stores the signed difference from the plane before it. Accumulate the planes before applying the scale. Planes used for 1995 onwards, 1973–94, 1932–72, 1849–1931 and 1820–48 have indices 0 to 4 respectively.

[Terrain preparation](../../tools/landscape/terrain.py) filters modern returns, interpolates over transport earthworks and estimates earlier floodplain levels. [Browser sampling](../src/geo.js) interpolates between vertices. The pit at Rivermead, the school pad and the earlier workings near The Moor are local adjustments. These are illustrative surfaces. A fine encoding interval does not confer survey accuracy. Do not use these data for planning, routing or flood risk decisions.

### Source and processing

1. The [Geofabrik Berkshire extract](https://download.geofabrik.de/europe/united-kingdom/england/berkshire.html) used here records **29 December 2026 at 21:22:51 UTC**. The archived PBF fingerprint (SHA-256) is `1ac568724793c7f886e98cf6019f1c146116b788a7b35dc1f79499ea684a1b8c`. The download service rotates older extracts. The committed derived files remain usable if the source snapshot is unavailable.
2. The three Environment Agency services supply the [1 m ground model](https://www.arcgis.com/home/item.html?id=f9c4694d7d5140638536c4afe4119e6d), [first return](https://www.arcgis.com/home/item.html?id=5b0eefaf165d46699a2e844c4d074971) and [last return](https://www.arcgis.com/home/item.html?id=5a412eedf4604138aeb82a0fced552ce). The larger processing extent supplies a margin for filters. [Acquisition code](../../tools/landscape/source.py) gives request coordinates and product names.
3. [Preparation](../../tools/landscape/prepare.py) projects OSM geometry, estimates façade orientation towards a road, reads the 88th percentile of last-return height relative to terrain, and uses plausible defaults at uncertain edges. Narrow and large blocks are treated separately. Drives, fences, glazing, roof forms and colours are visual interpretations. The output carries no household names or address tags.
4. [Neighbourhood phases](../../tools/landscape/phases.py) set broad display periods for the context. They do not date individual properties. The [historic geometry](../src/periods.js) then adds features absent from the modern base, including New Road, field boundaries, road approaches, former water and small buildings. A first display year is a cut for the model. It may be a survey date or a deliberately coarse estimate.

The [junction extractor](../../tools/landscape/junctions.py) reads the fixed PBF fingerprint above. Its 30 road sections include the 13 sections curving around [Showcase Roundabout](../../research/valley.md#keep-four-junctions-apart). The 2021 report [T09](../../research/sources.md#t09) describes the crossings at the cinema. [P04](../../research/sources.md#p04) shows the crossing by the inn. The [drawing code](../src/junctions.js) estimates pole offsets from the centre line and the arrangement of paint and guard rails.

To regenerate the data, use Python 3.12 or a compatible version in a clean virtual environment. Run these commands at repository root. The public site and Blender generator use the committed derived files and do not require a new data download.

```sh
python3 -m venv .terrain-cache/venv
. .terrain-cache/venv/bin/activate
python3 -m pip install -r tools/landscape/requirements.txt
python3 tools/landscape/source.py
python3 tools/landscape/prepare.py
python3 tools/landscape/junctions.py
```

For an archived local extract, pass `--extract /path/to/berkshire.osm.pbf` to the source script. Review attribution, renamed ways, clipped rings, building exclusions, age rules, density counts and the Rivermead comparison frames after any input change. A live update will not reproduce the same snapshot. Raw returns and PBF files stay under the ignored cache. The [scale checks](../../research/reconstruction.md) explain what can be read from the historical sheets.

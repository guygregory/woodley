# Woodley in Blender

[Explore the website](https://woodley.guygregory.com/) · [Evidence behind the buildings](evidence.md) · [Survey checks](../map/surveys/README.md) · [Review of 33 scenes](scene-review.md) · [Data and licences](../map/NOTICE.md)

## Download a landscape

For 2027, start at [the school](https://woodley.guygregory.com/#pair=playground). The second camera covers both play areas. The model has no football markings or goals. [The school research](../research/rivermead-school.md#play-on-the-grass) sets out what could be seen in 2019 and 2025 and what the school described in 2026. On the Loddon, use cameras 2, 3 and 4 to move from [Loddon Bridge](https://woodley.guygregory.com/#place=bridge) to either side of The George. Continue to [Showcase Roundabout](https://woodley.guygregory.com/#place=showcase).

We chose 1967 because the mapped school has two open courtyards and the new street can be traced from end to end. Both 1967 downloads start at the school. The roof finishes, door colours and planting are interpretations. See [the school on the 1967 sheet](https://woodley.guygregory.com/#sheet=courts-1967) to check what the map actually records.

| Blender file | Coverage | Cameras | Download |
|---|---|---:|---:|
| [Rivermead Road, 2027](https://woodley.guygregory.com/models/Road-2027.blend) | The green, both garage courts, the bend and the former works | 14 | 12.1 MiB |
| [School, 2027](https://woodley.guygregory.com/models/School-2027.blend) | Rivermead Primary, play areas and neighbours | 15 | 14.3 MiB |
| [Loddon, 2027](https://woodley.guygregory.com/models/Loddon-2027.blend) | The George, Loddon Bridge, Showcase Roundabout, Five Guys, cinema and station | 37 | 43.0 MiB |
| [Centre, 2027](https://woodley.guygregory.com/models/Centre-2027.blend) | Precinct, Crockhamwell Road, library, Oakwood Centre and Woodford Park | 19 | 19.5 MiB |
| [Rivermead, 1939](https://woodley.guygregory.com/models/Rivermead-1939.blend) | Opening year, with fields by the school | 9 | 11.4 MiB |
| [Rivermead, 1967](https://woodley.guygregory.com/models/Rivermead-1967.blend) | School, street and The Good Companions | 14 | 15.9 MiB |
| [Woodley, 1967](https://woodley.guygregory.com/models/Woodley-1967.blend) | Full 3.2 km square, medium detail | 26 | 47.2 MiB |
| [Fields, 1974](https://woodley.guygregory.com/models/Fields-1974.blend) | Triangle Fields, gravel workings, new roads and the railway | 16 | 32.4 MiB |
| [Loddon, 2007](https://woodley.guygregory.com/models/Loddon-2007.blend) | July flood at the crossing, garden centre, flyover and cinema | 18 | 39.1 MiB |
| [Model library](https://woodley.guygregory.com/models/Woodley.blend) | Individual models across all dates | — | 23.9 MiB |

### A few cameras to try

- **The school.** In Rivermead 1939 choose 9 for [the first day](https://woodley.guygregory.com/#scene=first). In Rivermead 1967 choose 11. In School 2027 choose 14. The last two cameras look from [the same spot on the field](https://woodley.guygregory.com/#scene=field-gate).
- **Rivermead Road.** Road 2027 opens [across the green](https://woodley.guygregory.com/#place=road&year=2027&view=476725,172137,128,23,68&card=off&labels=off). Compare the two sets of garage doors in cameras 4 and 5. In camera 6 find the rooflights beside the unchanged entrance. [Read the records](../research/rivermead-road.md#the-green-and-the-two-garage-rows). In Rivermead 1967 choose 14 for [the old yard](https://woodley.guygregory.com/#scene=yard). Camera 7 follows the [path between the trees](https://woodley.guygregory.com/#place=road&year=2027&view=476729.9,172123.6,44,72,22&card=off&labels=off). In Loddon 2027 choose 31 to see the houses from the yard and 32 to turn towards the bend.
- **The George and Showcase.** In Loddon 2027 choose 3 or 4 to look at the pub from either side. Use 18–21 for [Five Guys](https://woodley.guygregory.com/#pair=five-guys), the entrance steps, two order lanes and serving windows. Try 33 to face The George, 36 above the roundabout and 37 by the drive-through.
- **The flood.** In Loddon 2007 use 16 for the [arrows of light](https://woodley.guygregory.com/#scene=light) and 18 for the [reflected cinema](https://woodley.guygregory.com/#scene=flood). Press **F12** to see light reflected in the water. Compare with the original photographs before asking what the models get right.
- **The centre.** In Centre 2027 choose 15 for the precinct, 16 and 17 for Crockhamwell Road, 18 for the library and 19 for the café.

The 2027 files use evidence gathered up to 31 December 2026. Choose 2026 on the web timeline or pass `--year 2026` to the exporter to revisit that year.

## Working with a dated scene

The assembled landscapes are ordinary Blender files. Open one in Blender 4.3.2 or another compatible version. Every terrain texture and mesh is included. You can use the supplied cameras without running scripts or installing an extension.

- **Left and right arrows** step between cameras. Moving along the Blender timeline keeps the same historical year. The website has the interactive date slider.
- **Numpad 0** leaves or returns to the camera. Use **Home** to frame the area. In the Outliner, expand **Named places**, select a model and press **Numpad .** in the viewport to frame it.
- **F12** renders the current camera with Cycles. The solid viewport uses a packed palette and studio lighting. Cycles uses the original vertex colours and procedural materials. The web renderer has its own lighting, shadowing and surface detail.
- **Object Properties → Custom Properties** gives the record IDs, coordinates and display range for a landmark. Use the [source index](../research/sources.md) to look it up. A date in the model can be a survey or a decision date. It is never sufficient by itself to establish an opening.
- A house, tree or fence is a separate object. Meshes are shared to keep the file manageable. Choose **Object → Relations → Make Single User → Object & Data** before altering the shape of a single instance. Shadows and paths in the baked ground texture stay in place when objects move.
- For just the editable building types, [Woodley.blend](Woodley.blend) contains 327 landmark models and dated parts, plus 245 reusable models. This is the source library. Its Outliner contains older hidden versions. Unhide only the layers you want to inspect together.

The numbered views start with orthographic map cameras. Perspective views follow where the year matches a [comparison](../research/up-close.md) and both the camera and subject are inside the file. Select a perspective camera to find its web link, records and assumptions in **Custom Properties**. Its sight line and 1.65 aspect ratio are shared across dates. Its sun direction is keyed to that frame. The [sky and water](../tools/blender/daylight.py) are calculated in Cycles. Lighting, cloud shapes, water height, moving objects and colours are illustrative. The terrain is [compressed losslessly](../tools/blender/packing.py).

One unit is one metre. The Blender origin is at British National Grid **E 476800, N 172400**, 35 m above Ordnance Datum Newlyn. Add Blender X to the easting, Y to the northing and Z to 35 m. Camera widths are in metres.

## Build any year from 1820 to 2027

Use the supplied landscape database and the checked-in library. Install Node.js 22.12 or newer, Python with Playwright, Chromium and Blender. Run these commands from the repository root. The first two Python install commands can go in a virtual environment.

```sh
npm ci
python3 -m pip install playwright
python3 -m playwright install chromium
python3 tools/blender/make_scene.py --area road --year 2027
python3 tools/blender/make_scene.py --area school --year 2027
python3 tools/blender/make_scene.py --area rivermead --year 1939
python3 tools/blender/make_scene.py --area rivermead --year 1967
python3 tools/blender/make_scene.py --area fields --year 1974
python3 tools/blender/make_scene.py --area centre --year 2027
python3 tools/blender/make_scene.py --area valley --year 2027
python3 tools/blender/make_scene.py --area valley --year 2007 --weather flood
python3 tools/blender/make_scene.py --area woodley --year 1967
```

The published `Loddon` files use the `valley` area. Files go to `.test-output` unless you supply `--output path/to/file.blend`. Use `--replace` only for a generated file you intend to overwrite. The builder never writes over the source library. Set `BLENDER` or `CHROMIUM_PATH` if a binary is outside the path. The build runs on the local computer, including a temporary local server. It does not call any map service.

| Area | Coverage | Typical purpose |
|---|---:|---|
| `rivermead` | 800 × 1,400 m | The two Rivermeads and The Good Companions |
| `school` | 800 × 800 m | Campus, playing field and neighbours |
| `road` | 600 × 800 m | Former workings, farm corner and the new street |
| `valley` | 1,600 × 1,200 m | River, railway, George, tea gardens, New Road, interchange |
| `centre` | 800 × 1,200 m | Old lane, shops, library and park |
| `fields` | 1,600 × 1,800 m | Eastern fields and the Bader Way |
| `woodley` | 3,200 × 3,200 m | Entire study area and all ten places |

**Detail and memory.** Choose `--detail high`, `medium` or `light`. Choose `--resolution 1024` for 1,024 pixels along each 200 m square. The default for the whole study area is medium and 448 pixels. Other areas default to high and 1,024 pixels. High includes denser street furniture, fences and the closer house and tree models. The camera presets are from the map. The complete-area view looks straight down. Border objects are included by centre and may extend past the crop.

**Dates.** The year controls the full landscape and available features. Some camera names refer to the site as it is known today. Try 1932 before the school, 1939 at its opening, 1959 for the farm, 1965 for the first new junction and 1967 for the court and street comparison. Use `--weather dry` only in 1959 or `--weather flood` in 2007. The ordinary-water view is the default for standalone files.

**Checks.** Verify a saved scene with

```sh
blender -b .test-output/Rivermead-1967.blend --python-exit-code 1 --python tools/blender/check_scene.py
```

This reopens the file independently. It checks image packing, the 200 m tiles, dated landmarks, mesh dimensions, National Grid positions, camera framing and timeline markers. To change the models themselves see the [library export notes](../README.md#run-check-and-publish). Save manual changes separately before regenerating.

## Attribution

The files include a Blender text block with credits. Geography © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright). [Derived data](../map/data/README.md) under [ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/). © Environment Agency copyright and/or database right 2025. All rights reserved. LIDAR Composite under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/). Historical survey interpretation after Ordnance Survey sheets reproduced with permission of the [National Library of Scotland](https://maps.nls.uk/) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). See the [source register](../research/sources.md) and [map transformations](../map/surveys/README.md).

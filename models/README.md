# Woodley in Blender

[Explore the website](https://woodley.guygregory.com/) · [Evidence behind the buildings](evidence.md) · [Survey checks](../map/surveys/README.md) · [Data and licences](../map/NOTICE.md)

## Download a landscape

For 2027, start at [the school](https://woodley.guygregory.com/#pair=playground). The second camera covers both play areas. The model has no football markings or goals. [The school research](../research/rivermead-school.md#play-on-the-grass) sets out what could be seen in 2019 and 2025 and what the school described in 2026. On the Loddon, use cameras 2, 3 and 4 to move from [Loddon Bridge](https://woodley.guygregory.com/#place=bridge) to either side of The George. Continue to [Showcase Roundabout](https://woodley.guygregory.com/#place=showcase).

We chose 1967 because the mapped school has two open courtyards and the new street can be traced from end to end. Both 1967 downloads start at the school. The roof finishes, door colours and planting are interpretations. See [the school on the 1967 sheet](https://woodley.guygregory.com/#sheet=courts-1967) to check what the map actually records.

| Blender file | Coverage | Cameras | Download |
|---|---|---:|---:|
| [School, 2027](https://woodley.guygregory.com/models/School-2027.blend) | Rivermead Primary, the grounds and nearby streets, high detail | 7 | 12 MiB |
| [Loddon, 2027](https://woodley.guygregory.com/models/Loddon-2027.blend) | Loddon Bridge, The George, Showcase Roundabout, cinema and Five Guys, high detail | 17 | 38 MiB |
| [Rivermead, 1967](https://woodley.guygregory.com/models/Rivermead-1967.blend) | School, street and pub at high detail | 8 | 16 MiB |
| [Woodley, 1967](https://woodley.guygregory.com/models/Woodley-1967.blend) | The full 3.2 km square, medium detail | 16 | 48 MiB |
| [Model library](https://woodley.guygregory.com/models/Woodley.blend) | Individual models across all dates | — | 2.6 MiB |

In **Loddon 2027**, choose camera 6 to see how the cinema, restaurant and junction fit together. Cameras 7–10 show [Five Guys](https://woodley.guygregory.com/#pair=five-guys), the entrance steps, two order lanes and serving windows. Use 13 and 14 for the cinema. The two 2027 files use evidence gathered up to December 2026. Choose 2026 on the web timeline or pass `--year 2026` to the exporter to revisit that year.

## Working with a dated scene

The assembled landscapes are ordinary Blender files. Open one in Blender 4.3.2 or another compatible version. Every terrain texture and mesh is included. You can use the supplied cameras without running scripts or installing an extension.

- **Left and right arrows** step between cameras. Moving along the Blender timeline keeps the same historical year. The website has the interactive date slider.
- **Numpad 0** leaves or returns to the camera. Use **Home** to frame the area. In the Outliner, expand **Named places**, select a model and press **Numpad .** in the viewport to frame it.
- **F12** renders the current camera with Cycles. The solid viewport uses a packed palette and studio lighting. Cycles uses the original vertex colours and procedural materials. The web renderer has its own lighting, shadowing and surface detail.
- **Object Properties → Custom Properties** gives the record IDs, coordinates and display range for a landmark. Use the [source index](../research/sources.md) to look it up. A date in the model can be a survey or a decision date. It is never sufficient by itself to establish an opening.
- A house, tree or fence is a separate object. Meshes are shared to keep the file manageable. Choose **Object → Relations → Make Single User → Object & Data** before altering the shape of a single instance. Shadows and paths in the baked ground texture stay in place when objects move.
- For just the editable building types, [Woodley.blend](Woodley.blend) contains all 92 landmark models including historical alternatives, plus 139 reusable models. This is the source library. Its Outliner contains older hidden versions. Unhide only the layers you want to inspect together.

One unit is one metre. The Blender origin is at British National Grid **E 476800, N 172400**, 35 m above Ordnance Datum Newlyn. Add Blender X to the easting, Y to the northing and Z to 35 m. Camera widths are in metres.

## Build any year from 1820 to 2027

Use the supplied landscape database and the checked-in library. Install Node.js 22.12 or newer, Python with Playwright, Chromium and Blender. Run these commands from the repository root. The first two Python install commands can go in a virtual environment.

```sh
npm ci
python3 -m pip install playwright
python3 -m playwright install chromium
python3 tools/blender/make_scene.py --area rivermead --year 1967
python3 tools/blender/make_scene.py --area centre --year 1974
python3 tools/blender/make_scene.py --area valley --year 2007 --weather flood
python3 tools/blender/make_scene.py --area woodley --year 2027
```

Files go to `.test-output` unless you supply `--output path/to/file.blend`. Use `--replace` only for a generated file you intend to overwrite. The builder never writes over the source library. Set `BLENDER` or `CHROMIUM_PATH` if a binary is outside the path. The build runs on the local computer, including a temporary local server. It does not call any map service.

| Area | Coverage | Typical purpose |
|---|---:|---|
| `rivermead` | 800 × 1,400 m | The two Rivermeads and The Good Companions |
| `school` | 800 × 800 m | Campus, playing field and neighbours |
| `road` | 600 × 800 m | Former workings, farm corner and the new street |
| `valley` | 1,600 × 1,200 m | River, railway, George, tea gardens, New Road, interchange |
| `centre` | 800 × 1,200 m | Old lane, shops, library and park |
| `fields` | 1,400 × 1,600 m | Eastern fields and the Bader Way |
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

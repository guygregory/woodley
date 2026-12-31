# How to use the research data

[Research guide](../README.md) · [Teacher’s guide](../classroom/README.md) · [Spatial conventions](../reconstruction.md) · [Attribution](../media.md)

These are UTF-8 JSON files. Identifiers are stable within a file. Use the lower-case `id` values for navigation and upper-case source IDs for citations. An event and a pair can both be called `first-day`. The type of the reference matters. Numbers on the locator identify **places**, numbers in the teacher’s guide identify **pairs**.

## Connect a place, a date and a picture

For the southern end of Rivermead Road, open [viewpoints.json](viewpoints.json) at `bend`. Its `place` is `road`. Select the `named-junction` event in [timeline.json](timeline.json). It links to `name` in [evidence.json](evidence.json). Panel B refers to `road-clue-1965` in [maps.json](maps.json). The source is [M11](../sources.md#m11), the September 1965 revision, printed in 1966. The teacher can open the whole sheet and the related auction record.

For the school, `school-block` includes two separate 1939 events, `visit` and `first-day`. Both lead to the pair `first-day`, which uses very short extracts and links to [the page](../sources.md#s01). A picture of that page is not included in the repository. See [the permissions notes](../media.md#what-can-go-on-github-pages).

| File | What it holds | How to use it |
|---|---|---|
| [places.json](places.json) | 10 numbered places and 10 related points in British National Grid metres. | Use `chapter` relative to the research directory. `osm` values beginning w and n denote OpenStreetMap way and node identifiers. `grid100m` gives a square, not a point at its centre. `bbox` runs west, south, east, north. |
| [viewpoints.json](viewpoints.json) | 17 north-up camera frames. | Each view sets a target easting and northing, suggested width, focus, place, initial pair and selected events. They are viewing suggestions. They impose no surveyed boundary. |
| [timeline.json](timeline.json) | 355 observations and leads, including earlier notes. | `start_year` and `end_year` are inclusive bounds for finding **evidence**. Show `date`, `basis`, `finding`, `limit` and `sources` together. Match on membership in `places`. `pairs` can be empty. Keep `teacher_only` entries collapsed and away from pupil activities. |
| [sources.json](sources.json) | 657 reference entries, also readable as [the register](../sources.md). | `by`, `title`, `date`, `kind`, `url`, `locator`, optional `other_url` and ISO `accessed`. S35 and S37 refer to different material inside the same PDF. Entries are not a count of independent witnesses. |
| [maps.json](maps.json) | 98 crops from 30 historic OS sheets. | Match by `id`. `original` is the viewer. `download` is the NLS IIIF request, `region_px` is left, top, width, height on the full scan. `width_px` and `height_px` describe the full image. The downloaded JPEG is reduced. |
| [photos.json](photos.json) | 68 licensed photographs, 1962–2025. | The record distinguishes the original description page from the image download. Keep the photographer, title, date, source, change note and licence with the picture. |
| [measurements.json](measurements.json) | 6 checks on scale and position from 3 pairs of OS extracts. | Pixel coordinates apply to the supplied image of `size_px`. Each grid step is 100 m. `points` and `lines` give estimates to 5 m. See [method and limitations](../reconstruction.md#check-the-street-too). |
| [evidence.json](evidence.json) | 33 classroom pairs with a question, hint, answer, follow-up, teacher note, panel descriptions and original records. | `years` includes contextual dates used by the reader’s filter. Panels are map, photo or text. Some text panels include a labelled reconstruction. Its image key is `model`, its scene date is `model_year` and `model_pair` can override the image key for the return link. The printed date of the document stays in `label`. A text panel labels the kind of extract or retelling. `asset` resolves to a map or photo. |
| [scenes.json](scenes.json) | 33 [3D comparisons](../up-close.md) across ten places. | Each record links one pair to two model years, a shared camera, evidence pictures and source IDs. Optional `related` values let other activities about the same site use that comparison too. The map uses the separate orthographic bookmark. |
| [scene-pins.json](scene-pins.json) | 83 feature clues in the 33 scenes. | Each scene ID gives the numbered clues in order. The percentages `x` and `y` measure right and down from the top left of the full 33∶20 frame. Check the point at its own `year`. The `source` is the primary record. An optional `image` from the scene supplies a local enlargement or comparison. |
| [gallery.json](gallery.json) | 67 selections for the **Originals** menu at all 10 places. | Each group has a `place`, linked `pair`, `title`, teacher `cue` and records. In both gallery and evidence, resolve each original’s `target` field against its source entry, then add the PDF `#page=` fragment when present. |
| [trails.json](trails.json) | 8 short lessons. | Use the ordered `cards` list of pair IDs, read the `aim` and close with `finish`. A pair can belong to several trails. |

In `scenes.json`, eye and target are in metres east and north from E 476000 N 172000. Height is relative to 35 m ODN. The horizontal field of view is in degrees. Subtract 800 from the first coordinate and 400 from the second for the centred Blender scene. The light is a WebGL direction in east, up, south order. The renderer uses `water` to choose the plane for reflections. Flood surfaces belong to the landscape. Their local heights and extents are illustrative. The renderer uses one camera for both dates of a comparison, even where only a field appears in the first view.

After editing dated entries or changing a numbered stop or pair, run `python3 research/tools/timeline.py` from the project root. This keeps the readable timeline in sync with the map. Rebuild the [classroom editions](../classroom/README.md) too.

Keep the semantics of [each date](../timeline.md). For example, an object proposed in 1984 should never appear automatically in every frame from that year on. Add a separate date or interval for construction when a source establishes it. Do not interpolate between conflicting records. The classroom data includes selected material suitable for young children. The full timeline includes teacher background.

Check every pin again if its camera or geometry changes. Classify the claim as `record` for a feature visible or stated in the evidence, `estimate` for a reasoned reconstruction or `artist` for an illustrative choice. The source of an artistic choice documents its setting. Use a different date only with wording that makes the gap clear. Run `python3 research/tools/comparisons.py` after editing and check the regenerated teacher index.

## Linking to the teacher index

Append `#records&place=school&q=1939` to the saved HTML file to open the two log entries or `#records&pictures&place=road` for the street images. The index searches locally. The timeline uses the numeric year bounds. The register searches the wording of dates, titles, institutions and locator notes. A place selection in the register draws on linked events, images, place records and classroom material. Use **All places** to include background sources. On each image the `places` array selects topics for that extract. Other extracts from the same sheet may cover different stops.

## Rebuilding the classroom pack

Run from the repository root. The HTML build and offline consistency checks use Python’s standard library. They read committed images and data only. The reader needs no build step for normal use.

```sh
python3 research/tools/pack.py
python3 research/tools/check.py
```

For the PDF, the tested setup uses Python 3.12, ReportLab 4.4.9, Pillow 13.0.0, CairoSVG 2.9.1, system Cairo, Open Sans and DejaVu Serif. Install in a virtual environment if needed. On Debian the system packages include `libcairo2`, `fonts-open-sans` and `fonts-dejavu-core`. Set `OPEN_SANS` and `DEJAVU` to the respective font directories if they are elsewhere.

```sh
python3 -m pip install reportlab==4.4.9 Pillow==13.0.0 CairoSVG==2.9.1
python3 research/tools/make_pdf.py
python3 research/tools/check.py
```

[pack.py](../tools/pack.py) combines [the reader template](../tools/reader.html.in), the full timeline and register, all 75 images and [the locator](../assets/locator.svg). The PDF builder uses the same class materials. It lays out four introductory pages and two per pair. The same command makes the separate [A4 shape activity](../classroom/shapes.pdf), with a teacher guide and four sets of cut-out cards. Give every new question a manual check on a projector and inspect the printable pages. The classroom guide, research chapters, timeline, register, permissions ledger and JSON are maintained together. Editing an output HTML file alone will lose the edit on rebuild.

The [check script](../tools/check.py) checks local files, hashes, cross-references, date bounds, card and place coverage, measurement arithmetic, internal Markdown links, page count and the current HTML build. It does not verify a historical interpretation, ongoing rights or the availability of external sites. For new evidence, test the original links, read the document, note any access limit, add the source locator, update both human and machine-readable records and rebuild the editions.

## Reuse

The HTML and PDF include the credited pictures and map extracts they need. Other items are **links only**. Each local image has a SHA-256 checksum, relative `file` path, source ID, credit, licence link, change note and alternative description. Use `source` to reach its full reference. Retain the [individual credits](../media.md) and © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright) for the locator and related data under ODbL 1.0. Project hosting does not confer a single licence on all sources.

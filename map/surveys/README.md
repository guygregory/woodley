# Fitting historic maps to Woodley

[School and courts, 1967](https://woodley.guygregory.com/#sheet=courts-1967) · [Rivermead Farm, 1959](https://woodley.guygregory.com/#sheet=farm-1959) · [The new turn, 1965](https://woodley.guygregory.com/#sheet=junction-1965) · [The shopping rows, 1974](https://woodley.guygregory.com/#sheet=shops-1974)

Find **Classroom → Historic overlays** or choose **Overlay** beside a map. Ask children to follow the ink with a finger. Switch to **Model**. Can they point to the same two courtyards? Fade the ink back and change the year below. Which is older, the tennis courts or the buildings on that side of the school? Check the two dated sheets together before deciding.

All **97 map extracts** have overlays. The 71 later extracts are from 21 National Grid sheets. The 26 earlier extracts are from nine County Series sheets. The evidence differs. The grid checks compare printed lines. The [earlier checks](#before-the-national-grid) compare landmarks on two drawings. Use each for a classroom discussion, never for navigation, property or construction.

Each extract opens with the camera pointing straight down. Changing the model year leaves the original ink in place. Where a survey spans years, we start at the last year of the range and label the range separately. For the map with 1938 additions the base survey dates from 1932. A date of survey, a date of revision, a publication date and the date an event took place can all be different.

## Find a clue

Try [the school](https://woodley.guygregory.com/#sheet=school-1938-additions&clue=on), [Rivermead Road](https://woodley.guygregory.com/#sheet=road-clue-1965&clue=on) or [the roundabout](https://woodley.guygregory.com/#sheet=roundabout-1974&clue=on). Each of the 97 overlays offers a question, a closer scan, a reveal ring and a comparison year. The link retains the question and hides the solution. The edition date is distinct from the comparison year.

[clues.json](clues.json) is keyed by original picture ID. Each entry identifies the source, question, answer, comparison year and a second IIIF crop from the same scan. The four target values are horizontal centre, vertical centre, horizontal radius and vertical radius in 300ths of the parent crop width or height, measured from the upper left. The separate region is an absolute pixel box in the full source scan. Changing the reading window leaves the registration of the parent image unchanged. [Checks](../../tests/check.py) verify the parent region, containment of the ring, source ID and file hash. The [credits](../NOTICE.md) apply to both sizes.

## What can a grid check tell us?

**The checks below describe the fit to printed grid lines.** A road edge, tree or wall can be several metres from its apparent position. Differences can result from line thickness, scan distortion, different survey conventions, roof overhangs and estimated shapes. The checks use other parts of the same scan. They do not measure ground accuracy or verify a reconstruction built from that survey. For example the 1967 school is modelled using M13 itself. The 1959 map, contemporary written sources and later plans provide other ways to check the interpretation. Do not use the overlays for boundaries, construction or navigation.

1. Identify the original sheet and its north-west grid corner in British National Grid metres (EPSG:27700). Use the scan pixel coordinates of the [library regions](../../research/data/maps.json). The displayed image can be much smaller than its original region.
2. Sample three horizontal and three vertical narrow strips from each full scan. Within each strip, look for dark marks persisting across neighbouring scan lines close to the expected 100 m spacing. [Controls](controls.json) retains each raw strip region, SHA-256 hash, fixed cross-coordinate and the observed pairs of grid index and full-scan pixel coordinate. The tool can omit weak or inconsistent lines.
3. For each direction, use only the two outer strips. Fit a common pixel pitch by least squares within strips, then derive the shear from the two intercepts. The x and y scales may differ slightly.
4. Retain the central strips for checking. Convert the one-dimensional residuals to metres using the corresponding fitted pitch. The table reports the combined root mean square and maximum absolute mismatch for **283 withheld line readings**, separate from **559 fitting readings**.
5. Convert the region’s three corners to the current screen frame. The browser moves and scales the original image using those vectors. Keep the camera vertical to avoid parallax between rooftops, the relief surface and a printed plan.

In [sheets.json](sheets.json), let `x = [a,b,c]`, `y = [d,e,f]`, `origin = [E0,N0]`. With `u,v` measured in the **full scan** from its upper left corner, rightwards and downwards, the equations are

```
E = E0 + 100 (u − b v − c) / a
N = N0 − 100 (v − e u − f) / d
```

[register.py](../../tools/surveys/register.py) recomputes the coefficients offline using only the Python standard library and checks them against the rounded positions in the [original Rivermead work](../../research/data/measurements.json). From the repository root run `python3 tools/surveys/register.py` then `python3 tools/surveys/county.py` and `npm run build`. The automated checks compare the stored coefficients to a fresh fit. To audit image readings independently, [readings.py](../../tools/surveys/readings.py) needs Pillow, NumPy and SciPy. Run `python3 tools/surveys/readings.py PATH_TO_SAMPLES` to check original unmodified strip responses, or list individual IIIF region URLs where absent. Follow the library’s usage terms. The narrow strips are omitted from this repository.

## The scans and withheld checks

Ordnance Survey. Reproduced with the permission of the [National Library of Scotland](https://maps.nls.uk/) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Selected regions are cropped, reduced and aligned for display. [Full image register](../../research/media.md) · [Source notes](../../research/sources.md) · [Other data licences](../NOTICE.md).

| Original | Sheet and series | Survey or revision and publication | Fit | Checks | RMS (m) | Largest (m) |
|---|---|---|---:|---:|---:|---:|
| [M08](https://maps.nls.uk/view/144796856) | SU7671NE A · 1:1,250 | surveyed Oct 1959, pub. 1960 | 23 | 12 | 0.109 | 0.197 |
| [M09](https://maps.nls.uk/view/144796901) | SU7672SE A · 1:1,250 | surveyed Aug 1959, pub. 1960 | 24 | 10 | 0.172 | 0.271 |
| [M10](https://maps.nls.uk/view/144796886) | SU7672NE A · 1:1,250 | surveyed Sep 1959, pub. 1960 | 24 | 12 | 0.159 | 0.277 |
| [M11](https://maps.nls.uk/view/144796859) | SU7671NE B · 1:1,250 | rev. Sep 1965, pub. 1966 | 23 | 12 | 0.113 | 0.216 |
| [M12](https://maps.nls.uk/view/144796904) | SU7672SE B · 1:1,250 | rev. May 1967, pub. 1968 | 23 | 9 | 0.215 | 0.400 |
| [M13](https://maps.nls.uk/view/144796889) | SU7672NE B · 1:1,250 | rev. May 1967, pub. 1968 | 23 | 11 | 0.134 | 0.214 |
| [M14](https://maps.nls.uk/view/188724384) | SU7672-SU7772 AA · 1:2,500 | rev. 1967 to 1968, pub. 1969 | 59 | 30 | 0.315 | 0.748 |
| [M15](https://maps.nls.uk/view/144796862) | SU7671NE C · 1:1,250 | surveyed Oct 1959, rev. Jul 1974, pub. 1975 | 24 | 12 | 0.121 | 0.196 |
| [M16](https://maps.nls.uk/view/144796874) | SU7671SE A · 1:1,250 | surveyed Oct 1959, pub. 1960 | 22 | 12 | 0.145 | 0.209 |
| [M17](https://maps.nls.uk/view/144796877) | SU7671SE B · 1:1,250 | surveyed Oct 1959, rev. Jul 1974, pub. 1975 | 24 | 12 | 0.101 | 0.154 |
| [M18](https://maps.nls.uk/view/188724381) | SU7671-SU7771 AA · 1:2,500 | rev. 1959 to 1965, pub. 1967 | 61 | 32 | 0.414 | 1.032 |
| [M19](https://maps.nls.uk/view/144796943) | SU7673SW A · 1:1,250 | surveyed Aug 1959, pub. 1960 | 22 | 12 | 0.144 | 0.229 |
| [M20](https://maps.nls.uk/view/144796946) | SU7673SW B · 1:1,250 | rev. Jan 1966, pub. 1966 | 23 | 11 | 0.129 | 0.201 |
| [M21](https://maps.nls.uk/view/144796949) | SU7673SW C · 1:1,250 | surveyed 1959, rev. Mar 1974, pub. 1974 | 24 | 12 | 0.129 | 0.189 |
| [M23](https://maps.nls.uk/view/144796865) | SU7671NW A · 1:1,250 | surveyed Oct 1959, pub. 1960 | 22 | 12 | 0.106 | 0.150 |
| [M24](https://maps.nls.uk/view/144796868) | SU7671NW B · 1:1,250 | rev. Jul 1965, pub. 1966 | 24 | 12 | 0.146 | 0.222 |
| [M25](https://maps.nls.uk/view/144796871) | SU7671NW C · 1:1,250 | surveyed Oct 1959, rev. Jul 1974, pub. 1975 | 23 | 12 | 0.101 | 0.182 |
| [M28](https://maps.nls.uk/view/144796895) | SU7672NW A · 1:1,250 | surveyed 1959, pub. 1960 | 24 | 12 | 0.086 | 0.143 |
| [M29](https://maps.nls.uk/view/144796898) | SU7672NW B · 1:1,250 | rev. 1967, pub. 1968 | 23 | 12 | 0.196 | 0.320 |
| [M30](https://maps.nls.uk/view/144796778) | SU7572NE A · 1:1,250 | surveyed 1959, pub. 1960 | 22 | 12 | 0.178 | 0.269 |
| [M31](https://maps.nls.uk/view/144796781) | SU7572NE B · 1:1,250 | rev. 1968, pub. 1969 | 22 | 12 | 0.084 | 0.133 |

## Before the National Grid

Ask the class to point to the fields on [the 1932 school map](https://woodley.guygregory.com/#sheet=school-1932). Switch to [the sheet with additions in 1938](https://woodley.guygregory.com/#sheet=school-1938-additions). Can they find a black shape and the word School? With this ink still in place, change the model to 1939. Look at [the two days in June](https://woodley.guygregory.com/#pair=first-day&pictures=on). The mark on a map and the day pupils started are different clues.

A second example is [the old pit and the windpump](https://woodley.guygregory.com/#sheet=gravel-1932). Find the group at the south-west corner of the working. Compare [the later farm label](https://woodley.guygregory.com/#sheet=farm-1959). The two readings for the main building are about **4.6 m apart**. Similar positions do not prove that the occupier, use, name or fabric stayed the same.

### What was measured

1. Read small extracts of each full scan. [anchors.json](anchors.json) lists the matched features by name. Each observation is the region name and the horizontal and vertical pixel reading on that region. Its entry gives the OS reference, full-scan pixel rectangle, dimensions of the response, NLS IIIF URL and SHA-256. The first coordinate is measured from the left and the second from the top. Each reading is a manual estimate. The measurement samples are available at their original URLs. The 97 teaching images are in the [picture register](../../research/media.md).
2. On the later sheets convert each reference point to British National Grid using the printed grid fit above. Examples include the junction by The Chequers, the ends of a surviving field boundary near Norton Road and the railway over the Loddon. The 3D model supplies no coordinates for this step. A building can be extended and a road can be widened. We dropped ambiguous matches including the block at The Chequers and the southern turn into Colemans Moor.
3. On each earlier scan match four to seven features to the later points. Solve for translation, rotation and a single uniform scale by least squares. In complex notation the full-scan pixel is `z = u − iv`, the later grid position is `w = E + iN`, and the equation is `w ≈ mz + c`. This is a **local approximation** over the illustrated area. It is unsuitable for extending across Berkshire.
4. **49 pairs** set these fits. **36 other pairs** are for comparison. The table gives two-dimensional distances between the early and later map readings. We reviewed correspondences during trial fits, so these are internal checks. The comparisons can include a real change, generalisation at small scale, print or scanning distortion and our uncertainty about what the marks represent. Check points are clustered, especially on the north sheets. Features at the edge of a crop can differ by more than these numbers. Some features and surveys are used in several comparisons.
5. The largest gap, **11.22 m**, is at the road crossing of the Loddon on the 1871–72 sheet. A large difference here could include change to the bridge itself. No single difference measures how far a structure moved. The table below is separate from the one-dimensional printed line checks above.

Run `python3 tools/surveys/county.py` from the repository root to recompute [county.json](county.json) and print every comparison. The [calculation](../../tools/surveys/county.py) uses Python's standard library. It writes the same pixel-to-grid format as the later sheets. Run `npm run build` to include the new results on the site. Ordnance Survey. Reproduced with the permission of the [National Library of Scotland](https://maps.nls.uk/) under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Selected regions are cropped, reduced, measured and aligned for display.

| Original | Try an extract | Survey or revision and publication | Fit | Other pairs | RMS (m) | Largest (m) |
|---|---|---|---:|---:|---:|---:|
| [M01](https://maps.nls.uk/view/102339995) | [Berkshire Sheet XXXVIII · 1:10,560](https://woodley.guygregory.com/#sheet=lanes-1871-72) | surveyed 1871 to 1872, pub. 1883 | 5 | 3 | 6.81 | 11.22 |
| [M02](https://maps.nls.uk/view/104198023) | [Berkshire XXXVIII.5 · 1:2,500](https://woodley.guygregory.com/#sheet=land-1898) | rev. 1898, pub. 1899 | 5 | 3 | 4.70 | 6.66 |
| [M03](https://maps.nls.uk/view/104198020) | [Berkshire XXXVIII.5 · 1:2,500](https://woodley.guygregory.com/#sheet=land-1910) | rev. 1910, pub. 1912 | 5 | 3 | 4.24 | 6.34 |
| [M04](https://maps.nls.uk/view/104197993) | [Berkshire XXXVIII.1 · 1:2,500](https://woodley.guygregory.com/#sheet=school-fields-1910) | rev. 1910, pub. 1912 | 4 | 3 | 3.78 | 5.21 |
| [M05](https://maps.nls.uk/view/104198017) | [Berkshire XXXVIII.5 · 1:2,500](https://woodley.guygregory.com/#sheet=gravel-1932) | rev. 1932, pub. 1933 | 5 | 4 | 3.73 | 4.55 |
| [M06](https://maps.nls.uk/view/104197990) | [Berkshire XXXVIII.1 · 1:2,500](https://woodley.guygregory.com/#sheet=school-fields-1932) | rev. 1932, pub. 1933 | 4 | 3 | 3.55 | 4.29 |
| [M07](https://maps.nls.uk/view/97792282) | [Berkshire Sheet XXXVIII.NW · 1:10,560](https://woodley.guygregory.com/#sheet=school-1938-additions) | 1932, additions 1938, pub. c. 1944 | 7 | 6 | 5.73 | 9.03 |
| [M26](https://maps.nls.uk/view/97792237) | [Berkshire Sheet XXXVIII.NW · 1:10,560](https://woodley.guygregory.com/#sheet=school-1898) | rev. 1898, pub. 1900 | 7 | 5 | 3.75 | 5.47 |
| [M27](https://maps.nls.uk/view/97792267) | [Berkshire Sheet XXXVIII.NW · 1:10,560](https://woodley.guygregory.com/#sheet=school-1932) | rev. 1932, pub. ca. 1934 | 7 | 6 | 4.41 | 7.09 |

### Reading the small marks

The [six supplementary extracts and 19 readings](details.json) use the existing County Series fits. These points help position the scenery. They play no part in fitting or checking the sheets. Each small image below is an OS extract from the National Library of Scotland, selected and reduced under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Read from the top left. Decimal places make the calculation repeatable, while the actual differences between maps are measured in metres.

- **Follow the line.** In the [1932 pit yard](https://map-view.nls.uk/iiif/2/10419%2F104198017/10350,3080,905,805/!512,512/0/default.jpg) find the word Windpump. A thin line leads to a tiny mark above it, around pixel 223,246. This gives E 476706.3 N 172032.6. The separate tank sign to the north-east is around 406,140. The map gives no tower height. On the [north side of the pit](https://map-view.nls.uk/iiif/2/10419%2F104198017/10450,2010,981,1254/!512,512/0/default.jpg) we have interpreted some irregular outlines as possible standing water. Their colour, depth and extent are estimates.
- **Which group?** [Plot 416 in 1910](https://map-view.nls.uk/iiif/2/10419%2F104198020/9880,3273,1573,1480/!512,512/0/default.jpg) and the corresponding group in 1932 lie beside the road. Find the number 415a on [this wider view](https://map-view.nls.uk/iiif/2/10419%2F104198017/10087,3296,1633,1493/!512,512/0/default.jpg). The building just above it was further south-east. This second group is close to the [1959 farm label](https://woodley.guygregory.com/#sheet=farm-clue-1959). It carries no farm name on this 1932 extract.
- **Cross the road.** Start at [field 349](https://map-view.nls.uk/iiif/2/10419%2F104197990/9670,7920,2953,1833/!512,512/0/default.jpg). Follow its northern edge west to Loddon Bridge Road. [Lane’s Farm](https://map-view.nls.uk/iiif/2/10419%2F104197990/9914,7663,787,1138/!512,512/0/default.jpg) stood on the other side of the road. The separate marks put one building near E 476625 N 172899 and ranges on three sides of a yard to the south. Their doors, cart bays, roof materials and heights are reconstructed.

## What we changed after aligning the sheets

These readings locate selected features in British National Grid metres. They describe where the model puts an object or a bend. Decimal places allow a reader to reproduce the placement without implying sub-metre accuracy. For an overlay, move the slider all the way to the map before looking at the model.

| Compare | Find in the reconstruction | Limit |
|---|---|---|
| [M28](https://woodley.guygregory.com/#sheet=north-lake-1959) and [M30](https://woodley.guygregory.com/#sheet=islands-1959) | Follow the bank across E 476000, then the three islands. | The count of teal comes from a written account. The shoreline is read from a different year. |
| [M29](https://woodley.guygregory.com/#sheet=antrim-1967) and [M31](https://woodley.guygregory.com/#sheet=cartmel-1968) | The new roads meet at the sheet edge in place of part of North Lake. | Separate revision dates. No single survey fixes the precise dates of filling. |
| [M06](https://woodley.guygregory.com/#sheet=courts-1932) and [M19](https://woodley.guygregory.com/#sheet=hall-1959) | Courts near E 476187 N 173437. Later hall centred near E 476346 N 173386. | Location of the earlier army hut remains unproved. |
| [M08](https://woodley.guygregory.com/#sheet=farm-1959) and [M11](https://woodley.guygregory.com/#sheet=junction-1965) | The farm group near E 476734 N 171986, a change to the plot edges, then the new junction. | The name, the buildings and road construction have separate histories. There is no inferred demolition date for an individual outbuilding. |
| [M09](https://woodley.guygregory.com/#sheet=yard-1959) and [M12](https://woodley.guygregory.com/#sheet=street-1967) | The oval near E 476735 N 172223, the long sheds around E 476779 N 172169, a spur east, rows of garages and a gap west of Rivermead Road. The [tree symbols](https://woodley.guygregory.com/#sheet=trees-1967) are represented near E 476778 N 172106 and E 476783 N 172113. | Symbols locate trees approximately. No claim is made about their species, age, modern survival or the purpose of the oval. |
| [M10](https://woodley.guygregory.com/#sheet=school-1959) and [M13](https://woodley.guygregory.com/#sheet=school-1967) | Two short buildings near E 476734 N 172746 precede the long narrow blocks extending south to N 172676. The outside courts are centred near E 476885 N 172799. | The two open spaces within the main building are distinct from the outside tennis courts. We cannot assign each classroom permission to a particular block. |
| [M23](https://woodley.guygregory.com/#sheet=new-road-1959), [M24](https://woodley.guygregory.com/#sheet=new-road-1965) and [M25](https://woodley.guygregory.com/#sheet=new-road-1974) | New Road and its irregular gardens north of the tracks. One building lay near E 476328 N 171758. The southern edge of Lismore Close also changed. | Dotted lines on the early sheet are a clue to layout. Completed houses are reserved for the next scene. |
| [M16](https://woodley.guygregory.com/#sheet=reading-road-1959) and [M17](https://woodley.guygregory.com/#sheet=roundabout-1974) | A road with long plots, small ponds and then a circle near E 476763 N 171381. | The 1974 circle has neither the later south arm nor the carriageways running through its middle. This is well south of the Bader Way roundabout. |
| [M08](https://woodley.guygregory.com/#sheet=railway-1959) and [M15](https://woodley.guygregory.com/#sheet=ramps-1974) | A small backwater, the railway across the Loddon, then two levels of roads and the earlier loop. | The maps constrain the plan. Elevations, the earlier approaches and the exact line of river works remain estimates. |
| [M19](https://woodley.guygregory.com/#sheet=gardens-1959) and [M21](https://woodley.guygregory.com/#sheet=pool-1974) | Long gardens, the edge of a car park, printing works near E 476203 N 173233 and a pool near E 476264 N 173195. | This pool is separate from Addington’s. A later library drawing shows a different site arrangement. |

The [dated way and building filters](../src/surveyed.js), [modelled features](../src/periods.js), [crossings](../src/crossings.js) and [Blender placements](../../tools/blender/catalogue.py) implement these choices. All modelled colours, vegetation, domestic fittings and moving traffic are interpretations. Refer to the [model notes](../../models/evidence.md) before using a particular change as a classroom fact.

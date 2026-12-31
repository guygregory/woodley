# Fitting historic maps to Woodley

[School and courts, 1967](https://woodley.guygregory.com/#sheet=courts-1967) · [Rivermead Farm, 1959](https://woodley.guygregory.com/#sheet=farm-1959) · [The new turn, 1965](https://woodley.guygregory.com/#sheet=junction-1965) · [The shopping rows, 1974](https://woodley.guygregory.com/#sheet=shops-1974)

Find **Classroom → Historic overlays** or choose **Overlay** beside a map. Ask children to follow the ink with a finger. Switch to **Model**. Can they point to the same two courtyards? Fade the ink back and change the year below. Which is older, the tennis courts or the buildings on that side of the school? Check the two dated sheets together before deciding.

We offer 36 extracts covering all eleven places, drawn from the 17 Ordnance Survey National Grid sheets below. Each extract opens with the camera pointing straight down. Changing the model year leaves the survey fixed. Two sheets have revision ranges. We start the model at the last year in the range and keep the range visible on the map. Empty areas and the edges of sheets need particular care. Earlier county maps use a different system and remain separate in **Explore evidence**.

## What can a grid check tell us?

**The checks below describe the fit to printed grid lines.** A road edge, tree or wall can be several metres from its apparent position. Differences can result from line thickness, scan distortion, different survey conventions, roof overhangs and estimated shapes. The checks use other parts of the same scan. They do not measure ground accuracy or verify a reconstruction built from that survey. For example the 1967 school is modelled using M13 itself. The 1959 map, contemporary written sources and later plans provide other ways to check the interpretation. Do not use the overlays for boundaries, construction or navigation.

1. Identify the original sheet and its north-west grid corner in British National Grid metres (EPSG:27700). Use the scan pixel coordinates of the [library regions](../../research/data/maps.json). The displayed image can be much smaller than its original region.
2. Sample three horizontal and three vertical narrow strips from each full scan. Within each strip, look for dark marks persisting across neighbouring scan lines close to the expected 100 m spacing. [Controls](controls.json) retains each raw strip region, SHA-256 hash, fixed cross-coordinate and the observed pairs of grid index and full-scan pixel coordinate. The tool can omit weak or inconsistent lines.
3. For each direction, use only the two outer strips. Fit a common pixel pitch by least squares within strips, then derive the shear from the two intercepts. The x and y scales may differ slightly.
4. Retain the central strips for checking. Convert the one-dimensional residuals to metres using the corresponding fitted pitch. The table reports the combined root mean square and maximum absolute mismatch for **235 withheld line readings**, separate from **468 fitting readings**.
5. Convert the region’s three corners to the current screen frame. The browser moves and scales the original image using those vectors. Keep the camera vertical to avoid parallax between rooftops, the relief surface and a printed plan.

In [sheets.json](sheets.json), let `x = [a,b,c]`, `y = [d,e,f]`, `origin = [E0,N0]`. With `u,v` measured in the **full scan** from its upper left corner, rightwards and downwards, the equations are

```
E = E0 + 100 (u − b v − c) / a
N = N0 − 100 (v − e u − f) / d
```

[register.py](../../tools/surveys/register.py) recomputes the coefficients offline using only the Python standard library and checks them against the rounded positions in the [original Rivermead work](../../research/data/measurements.json). From the repository root run `python3 tools/surveys/register.py` then `npm run build`. The automated checks compare the stored coefficients to a fresh fit. To audit image readings independently, [readings.py](../../tools/surveys/readings.py) needs Pillow, NumPy and SciPy. Run `python3 tools/surveys/readings.py PATH_TO_SAMPLES` to check original unmodified strip responses, or list individual IIIF region URLs where absent. Follow the library’s usage terms. The narrow strips are omitted from this repository.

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

## What we changed after aligning the sheets

These readings locate selected features in British National Grid metres. They describe where the model puts an object or a bend. Decimal places allow a reader to reproduce the placement without implying sub-metre accuracy. For an overlay, move the slider all the way to the map before looking at the model.

| Compare | Find in the reconstruction | Limit |
|---|---|---|
| [M08](https://woodley.guygregory.com/#sheet=farm-1959) and [M11](https://woodley.guygregory.com/#sheet=junction-1965) | The farm group near E 476734 N 171986, a change to the plot edges, then the new junction. | The name, the buildings and road construction have separate histories. There is no inferred demolition date for an individual outbuilding. |
| [M09](https://woodley.guygregory.com/#sheet=yard-1959) and [M12](https://woodley.guygregory.com/#sheet=street-1967) | The oval near E 476735 N 172223, the long sheds around E 476779 N 172169, a spur east, rows of garages and a gap west of Rivermead Road. The [tree symbols](https://woodley.guygregory.com/#sheet=trees-1967) are represented near E 476778 N 172106 and E 476783 N 172113. | Symbols locate trees approximately. No claim is made about their species, age, modern survival or the purpose of the oval. |
| [M10](https://woodley.guygregory.com/#sheet=school-1959) and [M13](https://woodley.guygregory.com/#sheet=school-1967) | Two short buildings near E 476734 N 172746 precede the long narrow blocks extending south to N 172676. The outside courts are centred near E 476885 N 172799. | The two open spaces within the main building are distinct from the outside tennis courts. We cannot assign each classroom permission to a particular block. |
| [M23](https://woodley.guygregory.com/#sheet=new-road-1959), [M24](https://woodley.guygregory.com/#sheet=new-road-1965) and [M25](https://woodley.guygregory.com/#sheet=new-road-1974) | New Road and its irregular gardens north of the tracks. One building lay near E 476328 N 171758. The southern edge of Lismore Close also changed. | Dotted lines on the early sheet are a clue to layout. Completed houses are reserved for the next scene. |
| [M16](https://woodley.guygregory.com/#sheet=reading-road-1959) and [M17](https://woodley.guygregory.com/#sheet=roundabout-1974) | A road with long plots, small ponds and then a circle near E 476763 N 171381. | The 1974 circle has neither the later south arm nor the carriageways running through its middle. This is well south of the Bader Way roundabout. |
| [M08](https://woodley.guygregory.com/#sheet=railway-1959) and [M15](https://woodley.guygregory.com/#sheet=ramps-1974) | A small backwater, the railway across the Loddon, then two levels of roads and the earlier loop. | The maps constrain the plan. Elevations, the earlier approaches and the exact line of river works remain estimates. |
| [M19](https://woodley.guygregory.com/#sheet=gardens-1959) and [M21](https://woodley.guygregory.com/#sheet=pool-1974) | Long gardens, the edge of a car park, printing works near E 476203 N 173233 and a pool near E 476264 N 173195. | This pool is separate from Addington’s. A later library drawing shows a different site arrangement. |

The [dated way and building filters](../src/surveyed.js), [modelled features](../src/periods.js), [crossings](../src/crossings.js) and [Blender placements](../../tools/blender/catalogue.py) implement these choices. All modelled colours, vegetation, domestic fittings and moving traffic are interpretations. Refer to the [model notes](../../models/evidence.md) before using a particular change as a classroom fact.

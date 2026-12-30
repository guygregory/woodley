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

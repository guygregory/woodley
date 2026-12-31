# Reconstructing Woodley at scale

[Research](README.md) · [Timeline](timeline.md) · [Viewpoints](data/viewpoints.json) · [Scale readings](data/measurements.json) · [Outstanding checks](checks.md)

Start with two views of the same school, twenty years and twenty-eight years after it opened. The roofs are not drawn, yet the two spaces enclosed by the wings give a surprisingly good way to check the size of a model.

## A first measurement at Rivermead

**Update for the 3D map.** Compare [the school directly with the 1967 sheet](https://woodley.guygregory.com/#sheet=courts-1967). The [overlay calibration](../map/surveys/README.md) extends these early hand measurements across 17 National Grid sheets. It keeps the original readings for comparison. The teaching estimates below are still rounded.

| September 1959 | May 1967 |
|---|---|
| [![Two courts, the long wing near the top grid line and an outside court to the right](assets/maps/school-1959.jpg)](https://maps.nls.uk/view/144796886) | [![Two courts, the outside court, additional blocks and new housing to the south](assets/maps/school-1967.jpg)](https://maps.nls.uk/view/144796889) |

OS, SU7672NE A and B, 1:1,250, cropped. Reproduced with the permission of the [National Library of Scotland](https://maps.nls.uk/) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Click either image to check the graticule and margins on the full sheet. [M10](sources.md#m10) [M13](sources.md#m13)

In the **downloaded 1959 JPEG**, count from the top left. Vertical grid lines near x = 30, 211 and 392 correspond to E 476700, 476800 and 476900. The horizontal lines around y = 121 and 302 correspond to N 172800 and 172700. So 181 pixels span 100 m. On the top range the outside edges are roughly 155 pixels apart. That gives 155 × 100 / 181 ≈ **86 m**, or **85 m** to the nearest five. The white courts have centres about **25 m** apart. Try the 1967 map independently. The January 2026 existing roof plan gives roughly **84 m** for the long range by its own printed scale bar. The roof and ground outlines can legitimately differ. [M10](sources.md#m10) [M13](sources.md#m13) [S12](sources.md#s12)

### Check the street too

| What to compare | Scale in each supplied extract | Approximate grid position, east then north | What it tests |
|---|---|---|---|
| [Farm, 1959](assets/maps/farm-1959.jpg) and [junction, 1965](assets/maps/junction-1965.jpg) | 257 pixels / 100 m in each | 476735, 171985 | The irregular block beside the farm name and the later shape agree to the resolution of this check. The 1965 T-junction is roughly 476805, 171965. [M08](sources.md#m08) [M11](sources.md#m11) |
| [Yard, 1959](assets/maps/yard-1959.jpg) and [street, 1967](assets/maps/street-1967.jpg) | About 155–156 pixels / 100 m | 476735, 172220 | The little oval south of Norton Road is a better position check than the changing boundaries of the yard. Its purpose is unresolved. [M09](sources.md#m09) [M12](sources.md#m12) |
| Two school courts, above | 181 pixels / 100 m in each | West 476770, 172780 · east 476795, 172780 | Both spaces persist through the map revisions. A planning application point between them is a site locator. [M10](sources.md#m10) [M13](sources.md#m13) [S14](sources.md#s14) |

The [six measurement records](data/measurements.json) give the exact extracts, pixel readings and reference intersections. For a sample at `(u,v)`, anchor `(u₀,v₀)` on grid point `(E₀,N₀)`, with respective pixels per 100 m `sx,sy`, use

```text
E ≈ E₀ + (u − u₀) × 100 / sx
N ≈ N₀ − (v − v₀) × 100 / sy
```

Use the stored image size, never a browser thumbnail. Positions are rounded to the nearest five metres. Allow several metres for visual selection, small scan distortions, map conventions and ambiguous centres. Agreement between revisions can reflect retained linework. It cannot tell us whether a particular wall survived. These are checks on scale and orientation, with no measured error bound or implied right to enter land.

## A single coordinate frame

| Setting | Proposed convention |
|---|---|
| Horizontal | OSGB36 / British National Grid, EPSG:27700. Easting and northing in metres. Keep full grid coordinates in source data. |
| Study window | SW 475720, 171140 · NE 477860, 173720. About 2,140 m across and 2,580 m north to south. Allow a buffer for longer views. This is a framing choice, with town and parish boundaries deliberately crossing it. |
| Local origin | E 476800, N 172400. In Blender, 1 unit = 1 m. X = E − 476800, Y = N − 172400, Z up. For the school marker the local horizontal pair is (−24, 376). |
| Vertical | Use one future height source tied to Ordnance Datum Newlyn. Record each period’s terrain, road deck and water levels separately. Until measured, flag heights as estimates. The locator has no heights. The roughly 3 m bank in section 2.1.3 of the Addington assessment is a local relative difference. [S32](sources.md#s32) |
| Web | Keep a local metre origin. For a Y-up glTF viewer the Blender axes (X,Y,Z) become (X,Z,−Y) on export. Confirm the exporter has already made the change before applying any rotation. Check a 100 m test segment and the direction of north on import. |

The [locator](assets/locator.svg) uses a 1,070 × 1,290 drawing box. SVG x = (E − 475720) / 2 and y = (173720 − N) / 2. Scale on a screen depends on its size. Numbered labels use leaders where needed. Read the actual grid point from [places.json](data/places.json). The school and road markers are about 707 m apart in a straight line. The school address is Loddon Bridge Road.

The present-day drawing uses the 29 December 2026 Berkshire extract via Geofabrik. Selected OpenStreetMap roads, railways, water, school grounds and land cover were transformed from longitude and latitude to the grid with pyproj, clipped and simplified for display (typically 0.6–1.4 m), then drawn with symbolic widths. It omits detail, including some composite features. Markers also use listed building and council grid references where identified. Keep the **© [OpenStreetMap contributors](https://www.openstreetmap.org/copyright)** credit and ODbL 1.0 terms. Use a properly registered base for measuring alignments. [M22](sources.md#m22) [S14](sources.md#s14) [B01](sources.md#b01) [C11](sources.md#c11) [C23](sources.md#c23)

### Do the sheets meet?

- Start with the detailed National Grid sheets. Each of **SU7671NE**, **SU7672SE** and **SU7672NE** has a 500 × 500 m neatline. The western and eastern limits are 476500 and 477000. From south to north the limits are 171500–172000, 172000–172500 and 172500–173000. [M08](sources.md#m08) [M09](sources.md#m09) [M10](sources.md#m10) [M11](sources.md#m11) [M12](sources.md#m12) [M13](sources.md#m13)
- Register each full scan using distributed grid intersections, with additional intersections held out for testing. Record source, coordinate system, transformation, residual vectors and worst error for each sheet. Reject a registration that displaces a road edge across a plot or a building across a street. Recheck against an independent source before treating a discrepancy as a historical change.
- **172000 cuts right through the story.** In 1959 the northern survey was in August and the southern one in October. The southern revision dates to September 1965, the northern one to May 1967. Use different date badges across that join. Add the wider 1967–68 sheet as a cross-check. [M08](sources.md#m08) [M09](sources.md#m09) [M11](sources.md#m11) [M12](sources.md#m12) [M14](sources.md#m14)
- Earlier county sheets need independent alignment. Prefer several surviving road intersections, demonstrably stable buildings and railway features. Check for shifted bridges, river diversions and church replacements first. For enclosure plans use their own compass and chain scale. One surveyor’s chain is 20.1168 m. Keep uncertain parcel lines approximate even after rectification. [E01](sources.md#e01) [E02](sources.md#e02) [M01](sources.md#m01) [M02](sources.md#m02) [M06](sources.md#m06) [M27](sources.md#m27)
- Treat an oblique photograph as a perspective view. Match camera and skyline before inferring relative heights. Never drape it flat onto terrain. Record the time of a flood as a separate condition. [H04](sources.md#h04) [H05](sources.md#h05) [P01](sources.md#p01) [P03](sources.md#p03) [P05](sources.md#p05) [P06](sources.md#p06) [P19](sources.md#p19)

## What should change with time?

These are **comparison stops** for the first simplified release. The complete [timeline](timeline.md) remains available between stops. A range can have a separate date per place. Selecting a year without a survey should show which observation was used, or an explicit gap. Preserve the camera even when a landmark has yet to appear.

| Stop | Supported change to look for | Do not assume |
|---|---|---|
| Earlier notes · 1719–1796 | Inn, bridge records, heath and several centres of settlement. [B20](sources.md#b20) [B01](sources.md#b01) [E07](sources.md#e07) [E08](sources.md#e08) | A measured 1790 town model. |
| 1820 and c. 1843 | Enclosure plans on the two banks, route to the crossing, road towards the future precinct. [E01](sources.md#e01) [E02](sources.md#e02) [L02](sources.md#l02) | A single survey date or that every coloured area was grass. |
| 1849 | Railway over the river. [L05](sources.md#l05) [B15](sources.md#b15) | A station at the bridge. |
| 1871–72 | Lanes, chapel, farms, market inn, railway and river in one survey. [M01](sources.md#m01) | The scale resolves every cottage. |
| 1898 and 1910 | Field 393, old building group and Lane’s Farm. Check the riverside boat house. [M02](sources.md#m02) [M03](sources.md#m03) [M04](sources.md#m04) [M26](sources.md#m26) | Later pit boundaries and street names. |
| 1932 | Gravel workings, long plots, memorial ground and tea gardens. School plot still open. [M05](sources.md#m05) [M06](sources.md#m06) [M27](sources.md#m27) | That all the valley pits were one water body. |
| 1938–39 | Addition on the map, contract and opening log. Cottage gardens and the older farm opposite. [M07](sources.md#m07) [A04](sources.md#a04) [S01](sources.md#s01) [A19](sources.md#a19) | The black symbol gives an accurate roof plan. |
| 1940–45 | School shelters in the records, 1944 aerial coverage and a VE Day party in Norton Road. [A06](sources.md#a06) [H01](sources.md#h01) [H02](sources.md#h02) [H03](sources.md#h03) [L02](sources.md#l02) [L12](sources.md#l12) | Every shelter was built exactly as proposed. |
| 1950 and 1956 | Stud and fields by the railway. Good Companions completion and Coronation Hall opening. [H04](sources.md#h04) [H05](sources.md#h05) [B23](sources.md#b23) [C19](sources.md#c19) | The pub first served customers in its completion month. |
| 1959 | Farm, yard, school, town, bridge and railway. Offer June and November observations at The Moor. [M08](sources.md#m08) [M09](sources.md#m09) [M10](sources.md#m10) [M16](sources.md#m16) [M19](sources.md#m19) [M23](sources.md#m23) [T21](sources.md#t21) | A single water level throughout the year. |
| 1961–62 | Planning and school drainage records. Use proposals as optional outlines. [R15](sources.md#r15) [A10](sources.md#a10) | A finished street or a specific road adoption date. |
| 1965–66 | Named southern street. Norton Works lots. East shopping row and surviving church opposite. [M11](sources.md#m11) [R02](sources.md#r02) [M20](sources.md#m20) | The later western houses already exist. |
| 1967–68 | Open frontage, two tree symbols, a changing school perimeter, demolition of the old church and The Moor. [M12](sources.md#m12) [M13](sources.md#m13) [M14](sources.md#m14) [C02](sources.md#c02) | A later tree is the same tree. |
| 1970–73 | Change of school use, clock gift, motorway openings begin. [A12](sources.md#a12) [S37](sources.md#s37) [C01](sources.md#c01) [T06](sources.md#t06) | One exact first day for primary pupils. |
| 1974–75 | Paired shops, posts, new ramps, southern circle and loss of New Road. [M21](sources.md#m21) [M15](sources.md#m15) [M17](sources.md#m17) [M25](sources.md#m25) | This is the current group of four junctions. |
| 1979 | Public opening of Dinton Pastures. [T20](sources.md#t20) | All present paths, lakes or boundaries are in place. |
| 1984–87 | Library approval, station, Redwood Lake in the decade, model of the business park. [C09](sources.md#c09) [T12](sources.md#t12) [T21](sources.md#t21) [T14](sources.md#t14) | The model was built as shown or the library opened in 1984. |
| 1990–97 | Plans for film, parking and flood storage. Cinema opening 15 November 1996. [T24](sources.md#t24) [T25](sources.md#t25) A change of road designation. [T10](sources.md#t10) [T07](sources.md#t07) | Planning consent dates a first screening. |
| 2002–06 | Oakwood proposal and later accounts, two schools sharing a field, business park and station pictures. [C20](sources.md#c20) [C22](sources.md#c22) [C32](sources.md#c32) [S03](sources.md#s03) [S31](sources.md#s31) [P17](sources.md#p17) [P18](sources.md#p18) | The approval gives the opening date. |
| 21–22 July 2007 | Offer a temporary flood layer at bridge, inn, fields and flyover. [P01](sources.md#p01) [P03](sources.md#p03) [P05](sources.md#p05) [P06](sources.md#p06) [P19](sources.md#p19) | A measured flood extent or permanent lake. |
| 2008–09 | Addington move anticipated, then reported. Retain the Rivermead block. [S39](sources.md#s39) [S40](sources.md#s40) | Buildings were demolished the day the pupils left. |
| 2010–19 | Northern redevelopment decisions, relocated park and ride, 2019 school exterior and existing library elevations. [S22](sources.md#s22) [S23](sources.md#s23) [T11](sources.md#t11) [S02](sources.md#s02) [C12](sources.md#c12) | The old secondary building disappeared with Addington. |
| 2020–27 | Precinct garden, stalls, clock, outdoor cover, school roofs and play areas. Five Guys exterior by December 2025, trading from January 2026. Carry the evidence into 2027. [T49](sources.md#t49) [T50](sources.md#t50) [S44](sources.md#s44) [S46](sources.md#s46) [C07](sources.md#c07) [P11](sources.md#p11) [P12](sources.md#p12) [C28](sources.md#c28) [S12](sources.md#s12) [S14](sources.md#s14) [C30](sources.md#c30) [C31](sources.md#c31) | A future hub or proposed canopy is already in use. |

## Viewpoints and detail

[Seventeen overhead camera frames](data/viewpoints.json) cover all ten places. Begin directly overhead, north up. Keep the same centre and width while changing date. Move to an oblique view only after checking height and orientation. At the historic road crossing look towards the railway and viaduct to show the difference between over and under. At Oakwood keep the other hall in frame until the class can distinguish the two.

For each model element record evidence separately for **position**, **shape**, **appearance**, **use** and **date**. For example, the 1959 school has a mapped footprint, a log for its original use and a later photograph suggesting materials. Only the first two bear directly on the older story. A confidently placed building can still have an estimated roof. [M10](sources.md#m10) [S01](sources.md#s01) [S02](sources.md#s02)

- **Seen in a dated record** · solid outline and a direct route to the map, drawing, photo or words.
- **Estimated** · a restrained hatched edge, text label and the reason for the estimate. Carrying an observation forward to an unobserved year counts.
- **Proposed** · optional, unfilled outline on a separate layer with a decision date. A design does not automatically enter the built scene.
- **Unknown** · leave the feature unmodelled or show an explicitly unresolved area. Never imply bare ground just because records are missing.

[Open questions](checks.md) · [How pupils see the evidence](plan.md) · [Data guide](data/README.md)

# Street scene review

Reviewed the two pictures for each of the 33 registered cameras at the ten existing places. The years are display dates. The last frame labelled 2027 carries forward evidence available by December 2026. No building, play item or vehicle should be dated by reading a model picture alone.

The [camera catalogue](../research/data/scenes.json) gives the years, caption, sources, angle, field of view and light for each pair. [Model notes](evidence.md) cover the interpretation of surveys, archive images and plans. The pictures use one camera per row, even when nothing occupies the later building plot. An elevated view is a teaching aid. Street traffic, shadows, individual plants and small surface finishes are illustrative.

| No. | Camera | What to check when the scene changes |
|---|---|---|
| 01 | field-gate | Raised the view so the white roof no longer hides the climbing frame. Check the separated play areas. Keep the playing field unmarked. |
| 02 | first | Open land becomes the school. Both courtyards should be legible from the north-east. |
| 03 | courts | Keep the tennis nets distinguishable from the site fence, with classrooms on the later site. |
| 04 | back-windows | Keep the rear extension distinct from the older window bays and the changed roof. |
| 05 | chapel | Check the pointed roof against clear sky. The earlier field should be open. |
| 06 | wind | Keep the farm in view behind the windpump. Do not project later housing backwards. |
| 07 | new-neighbours | Grade the drive to the threshold, keep its full width open through the hedge and follow its slope with the wheels. Look for the old house behind the pair. |
| 08 | road-gap | Frame the same little brick building on the right. Describe its visible double doors without inferring a garage. Check the new west side across the road. |
| 09 | yard | Stacks and workshops give way to housing. The shared court and its entrance need to read at both dates. |
| 10 | bend | Compare the bend and its verges with the later estate paths and rooflines. |
| 11 | arches | Check both parapets, water beneath the arches and the absence of later railings in the old view. |
| 12 | inn | Check the landing and boat house clear the bridge, and the chimney, sashes and eaves stay aligned across refits. |
| 13 | low | Refine the terrain under and beside the railway. The road and narrow pavement need to pass inside the splayed walls. The warning plates belong to the later picture. |
| 14 | rail-bridge | Keep the train on the track and the arches open to the river. |
| 15 | corner | Keep the corner frontage registered through refits. Check period vehicles sit on the sloping forecourt. |
| 16 | moor | Keep the open works visible where the former farm stood. |
| 17 | concrete | Move beyond the foreground branches so the road crossing and lorry are clear. Keep the bend and both banks. |
| 18 | timber | Move the sight line towards the water to see the full sweep of the later timber rails past the near tree. |
| 19 | circle | Check the older island against the later approaches and cinema. Vehicle positions are illustrative. |
| 20 | loop | Check the approach road and loop against the railway from the same aerial position. |
| 21 | light | Inspect the passage beneath the overpass and the water reflection. Keep the flood confined to its own picture. |
| 22 | platform | Check the platform edge, trains and later overhead structure. |
| 23 | nursery | Retain the shared roofs and access. Verify the flood recedes in the second picture. |
| 24 | flood | Check reflections and entrance lettering against the later dry car park. |
| 25 | shutters | Allow passing vehicles to clear the near foreground. Keep the 2025 barrier, later planting and drive-through visible. |
| 26 | stage | Move past a cropped lamp and basket. Compare the original road with the later stage. |
| 27 | time | Retain the clock as a reference point beside changing stalls and paving. |
| 28 | refill | Check the blue point against the same low wall and shopfronts. |
| 29 | cottages | Compare the front windows and dormer against changes to the enclosure and neighbours. |
| 30 | church | Keep the older hall in view beside the later worship space. |
| 31 | books | Verify the later glass entrance is visible across the parking bays. |
| 32 | cafe | Check the approach and canopy at the centre against the open earlier site. |
| 33 | poppies | Keep the line of the path and reveal the poppies against the gates. |

## Repeatable checks

Run `npm run check` after rebuilding. Tests cover landmark position and dimensions through every year, the separation between bridge and boat house, camera height above ground, the mesh edges and clearance under the low arch, tyres on two sloping drives and the rejection of very steep traffic positions. These checks cover particular risks. A visual review still matters for sight lines, evidence and minor intersections.

Run `python3 tools/streets.py` to redraw the pairs, or pass a camera name to redraw just that pair. For a change to a shared feature, redraw all affected dates. In Blender use the corresponding perspective cameras in the assembled landscapes. The web renderer has its own light, contact shadows, foliage and water shader. Only incidental through traffic is kept ten metres back from a street camera.

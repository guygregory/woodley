// A clue for each of the ten locations and a short explanation of each
// model. Evidence of a feature and evidence of its exact form are separate.
import {asset,link} from './collection.js';
import {overlayLink} from './surveys.js';
import {act,esc,icon,label,outbound} from './html.js';

export const landmarks={};
function note(keys,title,body,specimen,record){
  for(const key of keys.split(' '))landmarks[key]={title,body,specimen,record};
}

note('SeniorSchool','The school with two courtyards','The 1959 map puts two open spaces inside a long building. Its long side measures about 85 m. The model spans 84.7 m. The opening is recorded on 6 June 1939. The later roof drawing helps with the outline. The brick colour and windows are estimates.','courts-1959','S12');
note('SouthExtensions','The southern additions','Compare the edge facing the field with the existing roof plan. Several small parts project beyond the old wall. The model groups changes into one later phase.','school-1967','S12');
note('PlayTunnels','The zigzag tunnels','Three pale tubes bend twice in the school photograph. The September 2026 letter calls these tunnels in the KS1 play area. Their joins and height are estimated. Look for the open field on the older map.','school-1967','S44');
note('TyreSteps','Count the tyres','The high photograph shows six dark rings in two staggered rows next to the zigzag. We have estimated the sizes and carried the last photographed arrangement into the 2027 view.','school-1967','S44');
note('PlayTower','A little tower','The lower photograph shows a ladder and raised platform. The small roof, slide profile, rungs and colours are interpreted. We cannot date the installation.','school-1967','S44');
note('ClimbingNet YellowBar','Inside the east fence','Compare the bar and sloping climbing frame in the field-side view from 2019 with the later aerial photograph. The number of rungs and details of the net are estimated.','school-1967','S44');
note('PlayBoat','A boat on the grass','The school names a boat and a trail play area. A boat shape shows just beyond the play enclosure. We estimate its size, colours and benches. The trail layout is unknown.','school-1967','S46');
note('FieldShelter','The white roof by the grass','A light roof with rows of narrow posts and yellow wraps stands south of the climbing frame. Its placement is estimated from the photographs and surface heights. It is separate from the proposed nursery canopy.','school-1967','S44');
note('WestGazebo EastGazebo MiddleGazebo','Shelters beside the playground','Look between the grass and the classrooms. The 2019 view shows a small open shelter. Later views and surface heights suggest three on the edge of the paving. Their timberwork is interpretive.','school-1967','S44');
note('SchoolPanels','Panels round the courts','Dark rows on the roofs flank the two inner courtyards. Compare the aerial photograph with the 1967 outline. The module count and roof details are estimated.','courts-1967','S44');
note('EastAnnexe','The L-shaped block','On the 1959 survey, start at the right-hand end of the long school building. Look beyond it for a separate L. Its roof height and room uses are uncertain.','courts-1959');
note('EastBlock','The short eastern range','Find the short rectangle immediately south of the L on the later survey. Its position is clearer than its purpose.','courts-1967');
note('TwoCourts','The outside tennis courts','Two rectangles sit side by side beyond the buildings. We used their mapped enclosure and standard line markings. The colour and nets are imagined.','school-1959');
note('WestBlock WestStore','The short western buildings','Look along the left edge of the grounds. The two short shapes were here before the longer strips. A rectangle on a map cannot tell us what was taught inside.','school-1959');
note('WestRange WestEnd','The new long buildings','Compare the west edge of the playing field in 1959 and 1967. The longer shapes appear on the later map. We cannot match each one to a particular classroom application.','school-1967','S37');
note('AddingtonNorth','A second school to the north','The site report describes Addington next door. We represent it with low buildings. The layout and first year shown are approximate.','school-1967','S32');
note('PoolHall','Addington’s pool','A school inspection mentions a pool. The block is an illustration of a possible enclosure. The location, size and roof are uncertain.','school-1967','S38');
note('Chapel','The chapel on the lane','Look at the entrance and roof in the photograph. The chapel helps us find the school site even on an earlier map. The model carries some later details back in time.','chapel-2004','L10');
note('LanesFarm LanesBarn LanesEast LanesWest','A yard behind the road','The early map calls this New Farm. Later sheets say Lane’s Farm. Look for a yard with buildings round it. The 1938 sale catalogue lists an orchard and outbuildings. The open sheds and tree positions are our guesses.','school-fields-1932','A19');
note('RivermeadFarm','The name before the road','Look for the words Rivermead Farm beside a small group of shapes. The name was there by 1959. The drawing gives a position but little detail about the roof.','farm-1959');
note('FarmBarn','The outbuildings by the bend','Find the small marks near the top edge. Only parts of this group are clear on the sheet. The model uses low sheds.','farm-clue-1959');
note('BuildersYard','The yard beside the new houses','Find two long, narrow shapes next to the uneven ground. The yard survives into the survey showing new houses. The map does not tell us what the oval was for.','yard-1959','R02');
note('Windpump','A windpump near the pit','Trace the thin line up from the word Windpump to a tiny shape by the roadside group. The tower, blades, height and exact position are estimates. The tank is separately marked to the north-east.','gravel-1932');
note('PitTank','A small square by the track','Look for the word Tank at the foot of the gravel pit. The square gives a location. We do not know the material, height, contents or whether it was connected to the windpump.','gravel-1932');
note('PitShed','A long mark by the track','A narrow building appears south of the track. We have shown open bays, but cannot tell from the map how the building was used.','gravel-1932');
note('Plot416','A bend and a small group','A group of shapes is tucked into a bend on plot 416. Follow the same bend on the later map. We cannot tell the number of homes or their uses from the outline.','land-1898','M05');
note('LowerHouse LowerSheds','Before we see the farm name','Look for the small block and short row just below the windpump. They lie close to shapes by the later Rivermead Farm label. The earlier sheet alone cannot give them that name or prove they are the same buildings.','gravel-1932','M08');
note('Turnpike','The older road bridge','A sloping top is suggested by an old view. We do not know the exact spans of the road crossing. The railway came later.','bridges-1871-72','B15');
note('FirstWidening','Work on the bridge','The archive describes a 1917 specification. It gives a clue to the changes being planned. The date shown for this width is provisional.','tea-gardens-1932','B07');
note('LoddonBridge','A road across the water','Look for the railings in the flood photograph. The bridge works are documented, but the finished width and completion year still need checking.','bridge-water-2007','B08');
note('BrickRailwayArch','Under the railway','Look at the curve of the brickwork. We have estimated the spans between the piers. The height of the tracks comes from the raised ground either side of the river.','bridge-arch-2015','E05');
note('GardenCourt','The long garden enclosure','Follow the water south from the bridge. The 1932 map labels one tennis court here. Its marked lines are estimates.','tea-gardens-1932');
note('SouthCourt','Where was the second court?','The 1939 and 1942 lists both describe two courts. We have put them end to end within the old enclosure. Their arrangement is uncertain.','tennis-1932-river','B13');
note('TeaRooms','A café by the river','The sale description mentions living rooms above the café. The building chosen, veranda, colours and tables are our interpretation.','tea-gardens-1932','B13');
note('DanceHall','Room to dance','A 1939 sale description lists a detached club with a dance hall. This building shows one possible location, size and roof.','tea-gardens-1932','B13');
note('Cubicles','Can you count the doors?','The 1942 catalogue lists thirty bathing cubicles. We show three groups of ten so we can count them. The colours, rows and exact position are guesses.','tea-gardens-1932','B14');
note('TheGeorge','The George at Loddon Bridge','Start at the big chimney. Count three groups of windows facing the road. A fanlight sits above the central door. The listing dates the core to the eighteenth century. The model takes its dimensions from the 2019 elevations. Earlier details are estimates.','george-2016','B27');
note('InnReturn','Two roofs by the river','The listing and the existing south-east elevation show two hips. The 1959 outline already turns back into the yard. The bay windows have changed. Their earlier shape is uncertain.','crossings-1959','B27');
note('InnNorth','The range behind the pub','The maps show a separate range. The later wing joins it to the inn. Look for the projecting riverside entrance in the 2019 drawings. The model groups more than one change together.','george-2016','B28');
note('InnSign','Find the name twice','Look at the gable by the tall chimney and the letters above the door. The street photograph shows the sign and hanging baskets. Letter styles, sign decoration and flower colours are approximations.','george-2016','P04');
note('GardenWillow','Branches above the water','The photograph shows leaves hanging down beside the tables in July. This tree stands for the riverbank willows. Its location, shape and height are estimates.','tables-2007','P03');
note('InnDeck','A terrace above the bank','The 2019 survey shows a raised deck. Look at page 7 of the design statement to see the rail, steps, flood wall and tables. The pub roof and timber deck are separate pieces of the model.','george-2016','B05');
note('Stable','The yard behind the inn','A second range is mapped behind the inn. The open bays, doors and uses of the individual rooms are estimated.','crossings-1959','B01');
note('RiversideTables','The garden under water','Compare the legs of the tables in July 2007 with the terrace in the later plan. Furniture can move. The row is illustrative. Neither the depth nor the extent of the flood was measured from the photograph.','tables-2007','B28');
note('BoatHouse RowingBoat','A little boat house','Can you spot the words by the bridge? They tell us there was a boat house. The boat, its colour and exact mooring are imagined.','tea-gardens-1932');
note('GoodCompanions','The corner by the pub','Find the big building, then the nearby post office. A planning card records completion in July 1956. We have used a later view to estimate the roof and window pattern.','corner-1959','B23');
note('Parasols','Tables on the corner','The modern view gives clues to the pub garden. The number and colours of the parasols can change.','road-corner-2014','B25');
note('RedTelephone','A phone on the map','Find the tiny letters TCB. They stand for telephone call box. We have chosen red for the model. The map does not tell us its colour.','post-1959');
note('FiveGuys','What changed in the car park?','The bare steel frame was visible in September 2025. In December you could see the sign. The restaurant opened on 26 January 2026. Look for the red walls, steps and ramp. The number of bins, roof equipment and finishes are estimates.','roundabout-1974','T50');
note('OrderLanes','Two lanes under one roof','Follow two cars towards the curved roof. The plan shows a place to order in each lane. The order screens and supporting ribs are drawn from the design. Cars are examples.','roundabout-1974','T42');
note('HeightBar','Will it fit?','Look at the red frame above the drive. The plan shows two gaps below a single bar. Its exact shape and installation date are estimated.','roundabout-1974','T45');
note('RestaurantPole','Above the traffic','The December photograph shows this high sign before the restaurant opened. The drawing gives its height as eight metres. The angle is estimated.','roundabout-1974','T49');
note('DriveGuide','Which way?','The January photograph shows an arrow in a planted island. Where would you go to order from a car? Where would you walk instead?','roundabout-1974','T50');
note('Cinema','A roof made of glass','Follow the long bright roof between the brick walls. Look at the little map on the opening advert. Can you find the circle that helps us get here? The walls and high entrance follow measurements and photographs. The ramps and railings are estimates.','roundabout-1974','T24');
note('UpperScreens','Two more screens','Look at the pale walls over the red bricks at each end. The plan shows where two new screens could go. A cinema history says 2000. Council approval is dated June 2001. We show the extra height from 2002 as an estimate.','roundabout-1974','T27');
note('OriginalLetters','Red letters on the canopy','In the December 1999 photograph the old name ran across the white band. Look above the doors and trace the triangle at the top. We have guessed some details of the frames.','roundabout-1974','T28');
note('CinemaLetters SideSigns','What changed above the doors?','Find the purple strip below the word Showcase. Can you still see the triangle over the doors? The proposed signs and the later photograph differ in small details. We use plain lettering.','roundabout-1974','T30');
note('TriangleStation','The new station','Trains passed here for many years before there was a station. The first year shown follows the reported 1986 opening. The shelters and platform details are estimates.','station-2005','T12');
note('Chequers','The inn before the shops','Look for The Chequers near the junction. The older survey gives the footprint. Its windows and roof are an interpretation.','chequers-1959','C01');
note('StJohnBosco OldHall','Across the lane from the inn','The map places the church and hall on the other side of the road. The history of the church helps date their use. We have guessed the appearance of the rear buildings.','chequers-1959','C02');
note('EastChequers PrintRow','The first shopping row','The 1966 revision shows a new row on the east side. We have divided the block into shops. Their widths and displays are estimates.','shops-1966','C01');
note('WestCorner WestArcade SouthArcade SouthParade','Two sides to the precinct','The 1974 map has rows on both sides. A later photograph helps with the covered walk. The number of shops in the model is illustrative.','shops-1974','P09');
note('Clock','The market clock','Look up at the clock above the shoppers. Its modern shape is much clearer in the picture than on a street plan. We have estimated how it looked in earlier years.','clock-2025','C01');
note('Market','Market day','Look for the stall covers. We have used a photograph of one market day. Where the stalls stand can change.','stalls-2022');
note('RoadsideCottage','Water for the cottages','The maps and written account describe cottages and wells. We can show the settlement and long plots, but we cannot point to a particular well with confidence.','well-1871-72','C36');
note('SwimmingPool','A pool by the car park','Find the long rectangle labelled Swimming Pool, away from the school. The survey shows its position. Its depth, finishes and exact date of removal are unknown.','pool-1974');
note('PrintingWorks','The printing works','Find the labelled block across the yard from the pool. The shape on the map gives an outline. The roof and machinery are uncertain.','pool-1974');
note('LibraryParade MarketStore','Buildings behind the shops','Compare the back of the shopping row with the car park. The model groups several units. Entrances and individual uses have changed.','pool-1974','M22');
note('AdviceBuilding','An office beside the library','The planning history refers to advice services here. We have used a modern footprint and an estimated start for this version of the building.','pool-1974','C10');
note('SmallWorkshop','A smaller building','The current plan gives the footprint of this small building. We do not know its exact date or early use.','pool-1974','M22');
note('Library','The library roof','The earlier map shows a very different site. The existing north elevation drawn in 2019 helps us model the roof. The opening date is unresolved. We show a possible later stage from 1987.','pool-1974','C12');
note('RoofPanels','New equipment on the roof','The 2022 application mentions solar panels and two heat pumps. Some work was already in place. We have estimated the arrangement.','pool-1974','C13');
note('OakwoodCentre','The newer building in the park','Find the shapes of the roof in the photograph. The earlier hall stands further east. We have used the later photograph for earlier views too.','oakwood-2025','C20');
note('CafeCover','Shelter by the café','The later report gives evidence for a cover. Its size, frame and first year in the model are approximate.','oakwood-2025','C28');
note('CoronationHall','The earlier hall','A souvenir programme dates the opening to 1956. Look for the hall on the 1966 map, east of the later Oakwood Centre. We have estimated the earlier exterior.','hall-1966','C19');

// When the key is opened without choosing a building, choose a comparison
// that will also work before construction and for landscape-only locations.
const local={
  road:y=>y<1932?['land-1898','Follow the lane. Can you find a street called Rivermead yet?']:
    y<1959?['gravel-1932','Trace the uneven edges of the gravel pit. The depth is an estimate.']:
    y<1965?['farm-1959','Find the farm name. Where will the street meet the old road?']:
    y<1967?['junction-1965','Look at the meeting point of the two roads. Where is the farm name now?']:
    ['street-1967','Follow the new road from the bottom. Look for a gap on the west side, facing the houses.'],
  school:y=>y<1938?['school-fields-1932','Find the field behind the lane. Where could a school fit?']:
    y===1938?['school-1938-additions','The school is marked in the additions. Its opening is recorded in June 1939.']:
    [y<1967?'courts-1959':'courts-1967','Find the two open spaces inside the school. Compare the shapes at the eastern end.'],
  bridge:y=>y<1849?['bridges-1871-72','The road bridge came first. Which crossing had still to be built in your model year?']:
    y>=1932&&y<1959?['tennis-1932-river','Look south of the road on the other bank from the inn. Trace the long enclosure.']:
    y===2007?['bridge-water-2007','Compare the railings with the water. How high has the river risen here?']:
    [y<1974?'crossings-1959':'crossings-1974','Find the railway. Which way could you go under it?'],
  companions:y=>[y<1967?'post-1959':'corner-1967','Trace the pavement past the pub and the post office. Can you find the letters TCB?'],
  fields:y=>y===2007?['floodplain-2007','Look for water among the trees. What can you still see sticking out?']:
    y>=1995?['bader-way-2012','Find the road between the trees. Triangle Fields is a local name for this area.']:
    [y<1967?'stud-1959-65':'moor-1967-68','Look for the wet parts of the meadow. Ponds can change even within one year.'],
  showcase:y=>y<1974?['reading-road-1959','Trace Reading Road between the long gardens. Where could the roundabout fit?']:
    ['roundabout-1974','Try to follow the road through the middle of the circle. Today you can. What is different on the old survey?'],
  precinct:y=>y<1965?['chequers-1959','Find the inn. What can you see across the road?']:
    y>=2022?['clock-2025','Look for the clock. Can you match its shape to the model?']:
    [y<1974?'shops-1966':'shops-1974','Count the rows of shops. Look for a way to walk between them.'],
  crockhamwell:y=>y<1967?['well-1871-72','Find the old road and follow the bend. Can a place name tell us exactly where to dig for water?']:
    ['route-1974','Try to follow the line of the older lane through the shopping area. Where would a car have to stop?'],
  library:y=>[y<1974?'gardens-1959':'pool-1974','Use Headley Road to find the same ground. Which clues show what came before the library?'],
  oakwood:y=>y<1956?['tennis-1932','What could you play in the park? Trace a rectangle.']:
    [y<2004?'hall-1966':'oakwood-2025','Find the earlier hall on the edge of the park and look west. Where is the newer building?']
};
export function objectName(key){
  return key.replace(/([a-z])([A-Z])/g,'$1 $2').replace('Builders Yard','Builder’s yard')
    .replace('Lanes ','Lane’s ').replace('Plot416','Plot 416');
}
export function evidenceClue(s,model){
  const n=landmarks[model];
  const image=model==='SeniorSchool'&&s.v.year>=1967?'courts-1967':n?.specimen;
  const [id,body]=n?[image,n.body]:
    s.id==='school'&&s.pair==='playground'?['school-1967','Find the field on the old map. Open the school photo to count the tunnels and tyres. The 2026 letter names the boat and the tunnels. The photograph gives us their shapes.']:
    s.id==='bridge'&&s.pair==='tables'?[s.v.year===2007?'tables-2007':'george-2016','Find The George beside Loddon Bridge. Where could the water reach?']:
    s.id==='showcase'&&s.pair==='five-guys'?['roundabout-1974','Find the land beside the circle. Compare the parking rows in the 2017 survey with the two lanes on the later plan. Check the red signs against a photograph.']:
    s.id==='showcase'&&s.pair==='cinema'?['roundabout-1974','Find the circle that was here before the cinema. Compare the triangular window in two later photographs. Look for the change in the letters below it.']:
    s.id==='showcase'&&s.pair==='arrows'?['flyover-2007','Find the arrows reflected in the flood. This is north of the circle.']:
    s.id==='showcase'&&s.pair==='ramps'?[s.v.year<1974?'new-road-1965':'ramps-1974','Follow the railway north of the roundabout.']:
    local[s.id](s.v.year);
  const a=asset.get(id),source=link.get(a.source);
  const rec=n?.record&&link.get(n.record);
  const play=s.id==='school'&&(s.pair==='playground'||['S44','S46'].includes(n?.record));
  const diner=s.id==='showcase'&&(s.pair==='five-guys'&&!n||['FiveGuys','OrderLanes','HeightBar','RestaurantPole','DriveGuide'].includes(model));
  const cinema=s.id==='showcase'&&s.pair==='cinema'&&!n;
  const title=n?.title||(diner?'Two routes through the car park':cinema?'Above the doors':play?'Look along the grass':'What can we check?');
  const date=a.title?a.date.slice(0,4):source.date;
  const caption=(a.title||'Ordnance Survey')+' · '+date;
  const displayTitle=a.kind==='photo'?'Open photograph':'Open survey';
  return '<section class="clue-proof"><h3>'+esc(title)+'</h3><p>'+esc(body)+'</p>'+
    '<button class="map-choice" '+act('asset',id)+'><img src="research/'+a.file+'" alt="">'+
    '<span>'+label(a.source+' · '+date)+'<b>'+displayTitle+'</b><small>'+esc(a.alt)+'</small></span>'+icon('zoom',18)+'</button>'+
    '<div class="actions">'+overlayLink({asset:id,label:caption})+
    (diner?outbound(link.get('T38').url,'T38 · Car park in 2017','arrow-text')+
      outbound(link.get('T45').url,'T45 · Lane plan','arrow-text')+
      outbound(link.get('T49').url,'T49 · Building in December','arrow-text')+
      outbound(link.get('T50').other_url,'T50 · Find the arrow','arrow-text'):
      cinema?outbound(link.get('T28').url,'T28 · December 1999','arrow-text')+
      outbound(link.get('T30').url,'T30 · December 2023','arrow-text'):
      play?outbound(link.get('S44').url,'S44 · School from above','arrow-text')+
      outbound(link.get('S44').other_url,'Look from the field','arrow-text')+
      outbound(link.get('S46').url+'#page=4','S46 · School letter','arrow-text'):rec?outbound(rec.url,rec.id+' · '+(rec.kind.includes('Catalogue')?'Read catalogue':'Check record'),'arrow-text'):'')+'</div></section>';
}

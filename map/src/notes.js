// A clue for each of the ten locations and a short explanation of each
// model. Evidence of a feature and evidence of its exact form are separate.
import {asset,link} from './collection.js';
import {fresh} from './files.js';
import {overlayLink} from './surveys.js';
import {act,esc,icon,label,outbound} from './html.js';

export const landmarks={};
function note(keys,title,body,specimen,record){
  for(const key of keys.split(' '))landmarks[key]={title,body,specimen,record};
}

note('StopNorth','Look for number 1','A photo shows a tall yellow bus here. Find the little blue number on the end of the long red shelter. Count the hoops on top. The length is a guess.','gold-500','J38');
note('StopSouth','The second stop','Which shelter has the shorter roof? Both roofs bend like half a wheel. In an old photo water covers the ground here. The size is a guess.','rain-500','J35');
note('RiverQuays','Along the edge','Find the narrow strips to walk beside the water. Look for the trees on the far side of the bridge.','river-viaduct','V97');
note('PaintedPiers','Colour on the concrete','Spot the blue paint beside the river. Look for more colourful walls in a picture taken ten years later.','river-viaduct','V96');
note('WinterPiers','A second picture','The wall colours are our idea. Look in the photograph for the real patterns. Can you find their shapes again in the water?','winter-piers','J07');
note('NorthFlyover SouthFlyover','Two roads in the air','Look along the narrow gap. Sunlight came through it and hit the water. Can you find the shape of an arrow?','flyover-2007','V95');
note('RiverFeeder','Over the river','Count the concrete walls that hold up the road. The old road in front slopes down to meet the ground.','river-viaduct','V96');
note('CurvedSlip','Find the bend','A map shows a road that curved off the junction to join the high road. The shape of the bank under it is our estimate.','ramps-1974','M15');
note('BusSlip','Which way for the bus?','The bus had a special road to Reading. Look by the red lamp. Can you point to the lowest of the three roads?','slip-road','V98');
note('SteppedDepot','A roof in stripes','From a plane you could see a striped roof across the road from the station. The shape matches a map from 1987. The doors and windows are estimates.','train-1987','V84');
note('OfficeSquare','Follow the path','Cars can park under the path. Look for a gap between the hedge and the building and see if you can find the columns.','bridge-hotel','V85');
note('Hotel','A building with a belt','Look for the dark line just below the roof. Can you find it again after the name on the front has changed?','bridge-hotel','V87');
note('FirstHotelName','The green sign','The old sign says Holiday Inn. Find where it fits between the rows of windows above the little wing.','bridge-hotel','V88');
note('LaterHotelName','A new name','In 2021 the hotel reopened as the Crowne Plaza. Which windows can you still see on the older building?','bridge-top','V90');
note('SouthOffices NorthOffices','A strip of shade','Find the strips that shade some of the windows. The position of each one is an estimate. Trace the edges of the blocks on the plan.','bridge-top','V93');
note('Pavilion','At the end of the path','A low building sits at the far end of the path. Can you count the corners on the plan? The chairs outside are our guess.','bridge-top','V94');
note('DeckWorks','Where are the cars?','Look down from the white steps. A photograph shows bare ground, cabins and a train. We have had to guess what it looked like as work went on.','deck-work','V68');
note('UpperDeck','Two floors for cars','Follow the arrows on the top floor. The plans show two long slopes. Can you spot them both? The number of cars is a guess.','deck-work','V66');
note('WharfedaleBridge','A bridge with a bend','Walk across the white bridge with your eyes. The drawing shows trees on top. Look at the photo. Can you see any? The bridge goes over a road.','bridge-top','V73');
note('LinesideRange','One roof steps up','Look beside the little station. One end of the next roof is higher. The shape is clearest in a picture taken during building work in 2021. Its earlier appearance is a guess.','deck-work','V68');
note('StationForecourt','Where can we cross?','The plan has a little island for a bus to turn around. A photo shows wide white stripes leading into the car park. Some of the path and trees are guesses.','deck-work','J46');
note('BusShelter','Look for 500','A white bus used to go to Loddon Bridge. Later a blue bus went to the station. Can you find the same number on both buses? The shelter roof and colours are estimates.','service-500','V83');
note('GlowHouse','Two pointed roofs','Find the tall house in the old garage photograph. Count the two little roofs. Metal or wooden brackets held up its windows.','garage-1959','V25');
note('GlowGarage Globes GlassGable','Lights over the pumps','A photograph shows three petrol pumps. Each one has a round light. Can you find the tall pump and the two short ones?','garage-1959','V25');
note('GarageLink GlowExtension PowerRoom BackGarage NewWorkshop','Trace the grey shape','A garage grew between two maps. Can you point to the wide part at the back? Where could cars drive in?','garage-1974','M25');
note('OneIsland','A cover for the pumps','A dotted line on the map suggests a bigger shelter near the road. We have had to guess the colours.','garage-1974','M25');
note('CarRoof CarRooms FirstShowroom CarOffice','A pointed roof','This garage had flat roofs and a little pointed roof. The measured drawings and a photograph help us tell them apart.','garage-1974','V28');
note('CarWindows','Cars in the window','Photographs show wide windows beneath a long sign. Could you see a car from the other side of the road?','garage-1974','V27');
note('WindowBoards','A search for bats','Someone looking for bats took photos in 2013. Find the boards covering the windows of the empty showroom.','garage-1974','V29');
note('HighWorkshop','A roof that stayed','The taller workshop behind the showroom kept its roof when the front changed. Point to it in the photos and the drawings.','garage-1974','V31');
note('BikeRoom DealerFlags','From cars to motorbikes','Motorbikes lined up outside the new glass front for a birthday party. What can you see behind them in the photo?','garage-1974','V35');
note('FillingRoof GreenRoof YellowRoof FillingPylon GreenPylon YellowPylon','How many pumps?','A drawing from 1998 shows three pairs of pumps under a large roof. The colours changed as different firms sold petrol.','garage-1974','V26');
note('FuelShop FuelStore WashBay','A shop behind the pumps','There is a shop and a place to wash cars. Look at the roof beside the petrol pumps. Can you spot the open ends?','garage-1974','V34');
note('RiverPunt','Summer on the Loddon','A local resident remembered that you could hire a punt from The George in summer. Look at its flat ends. We have imagined its size and the place where you might have found it.','bridges-1871-72','V23');
note('StudHouse','A farm with two names','A 1930 directory and a 1932 map call this Loddon Bridge Farm. In 1939 a horse breeder is listed at Loddon Stud. We keep the main house in the same place. The front and roof are estimates.','stud-1959-65','V15');
note('FarmCourt FarmSheds','Count the long roofs','Find the farm on the 1952 sale plan. Follow the narrow strip across the railway towards the yard. Some buildings on the plan look like an older map.','farm-drive-1965','V18');
note('StudSheds','Seen from the air','A photographer looked down over the railway in 1950. In the middle you can see a pale wall, dark roofs and a narrow lane. The doors and the number of horses are estimates.','pheasantry-1965','V16');
note('Pheasantry','Who lived in the little boxes?','A survey names a pheasantry. A pheasant is a bird with a long tail. We have drawn low shelters with a row of pens on each side. The map shows no roof heights.','pheasantry-1965','M18');
note('ColemansFarm','A house by the gravel works','A map puts the house at the top of the yard. The 1953 sale catalogue lists a photograph. We have only seen the catalogue entry, so the windows and roof are estimates. Local history dates the loss of the house to 1970.','farmyard-1932','R19');
note('WestCartShed','An angled row','Find the sloping building just inside the gate. It keeps much the same line on the later map. We have imagined the open bays.','farmyard-1932','M14');
note('CrossBarn FarmWings','Find the cross','Look for two long arms that make a cross on three maps. On the later map much of the upright arm has gone. We cannot tell the use of each room.','farmyard-1932','M14');
note('MoorWorks SandBelt','A belt between two tanks','Find the words Sand and Gravel Works. The dots show where the belts ran. Our frames, shed, piles of gravel and the year the machines went away are estimates.','conveyors-1968','M14');
note('BaderBridge','The high road','Look along the river. The little white shape on the high bridge looks like a lorry. We have guessed its shape and what holds up the road.','high-water','J40');
note('WoodenSteps','The path under water','See how the steps slope down. Now look at the picture. Can you see where the path goes next? These steps are an estimate. The map shows the river at its usual height.','water-steps','J41');
note('MeadowBridge','Follow the timber handrail','Look along the bridge and then from the bank. Both pictures show a gentle rise. Laser readings suggest about a metre up to the middle. The date this span first appeared is uncertain.','timber-2009','V02');

note('SeniorSchool','The school with two courtyards','The 1959 map puts two open spaces inside a long building. Its long side measures about 85 m. The model spans 84.6 m. The opening is recorded on 6 June 1939. The later roof drawing helps with the outline. The tall hall and lower roofs follow modern height readings. The earlier windows and colours are estimated.','courts-1959','S12');
note('EarlierFront','Can you see the step?','The drawing from 2000 shows a short step along the top of the brickwork, between two rows of classroom windows. We have carried the same shape back to the old school. Early photographs would help us check it.','school-1967','D80');
note('SouthExtensions','Which wall came forward?','On the 2005 plan both rooms already reach out towards the grass. Count four tall windows on the nearer one. Neither planning decision gives an exact building date.','school-1967','D82');
note('SmallHall','A smaller space in the west','In 2000 a room fills part of one open court. Inspectors mention two halls in 2003. Compare the different sizes of the two open spaces.','courts-1967','D80');
note('GlassRoof','A little roof of glass','In 2005 a small square is shaded on the plan. Later photographs show a roof here with glass and pale bars. Its width and the date it went up are uncertain.','courts-1967','D82');
note('SchoolGate CoveredStand','Along the short wing','Look for silver hoops across the gateway and a tall brick chimney above the tiled roof. We can see a green curved roof inside the yard. Its use and the stands underneath are guesses.','courts-1967','S11');
note('CourtPlanting','Through the windows','The courtyard photograph shows paving, plants and a small green patch between the walls. The planting is an estimate. Look for the small windows above the tall ones.','courts-1967','S11');
note('PlayHouse','Two sizes of house','On the green mat, look for a pink playhouse with blue shutters. The photo shows the little house in front of a much bigger building. We do not know where the house was moved next.','school-1967','D84');
note('PlayTunnels','The zigzag tunnels','Three pale tubes bend twice in the school photograph. The September 2026 letter calls these tunnels in the KS1 play area. Their joins and height are estimated. Look for the open field on the older map.','school-1967','S44');
note('TyreSteps','Count the tyres','The high photograph shows six dark rings in two staggered rows next to the zigzag. We have estimated the sizes and carried the last photographed arrangement into the 2027 view.','school-1967','S44');
note('EastBox WestBox LowTable LeftSeat RightSeat','A box or a seat?','Two long blue boxes hold plants. There is a low yellow square near the steps. We can see it from above. We cannot tell what is in it.','school-1967','S44');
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
note('AddingtonNorth','Which roof was called Ash?','A surveyor watching for bats called the main Addington building “Ash”. The little map with that report picks out its long pitched roof. We carry its shape back to the 1970s as an estimate.','school-1967','D88');
note('AddingtonEast','Where did the courts go?','A plan from 2000 shows another building where we saw the tennis courts. It has an open space in the middle too. We do not know the exact year the courts went.','courts-1967','D80');
note('AddingtonWest','A corner in the car park','Find the L beside the large tree. On the site survey a path bends around its branches. The roof and windows are estimates.','school-1967','D85');
note('EastPortable','Count the little windows','Look at page 17. There is a long row of white windows on one side. On the other side three doors break the row. A later survey shows a long rectangle here.','school-1967','D90');
note('LinkedRoom','A small link','A narrow passage joins this small room to the larger building. We matched the plan with the later site survey. The wall colour is estimated.','school-1967','D91');
note('PoolHall','Where was the pool?','Children used a pool at Addington. The site report describes a bank beside the pool buildings. This roof is a possible location. We cannot tell which room held the water.','school-1967','S32');
note('GardenSquare GardenRow','A new road by the school','Look for the gable ends in the street drawings. A tall tree stands beside some of the new homes where there was once another school. There are records of new homes here from 2013.','courts-1967','D93');
note('GardenLoop FieldTerrace','The loop with a garden inside','Houses now stand on the east side of the old school grounds. Compare the two long rows on the plan with the rows of roofs. Colours and garden divisions are estimates.','courts-1967','D92');
note('Chapel','Five pointed windows','Count the tall windows on the sunny side. Each has little diamonds in the glass. Find the point at the top of the spire. The five windows are in the list of special features.','chapel-2004','D97');
note('ChapelRail ChapelWall','What is beside the road?','In 1969 there were iron railings with points like little spears. In the 2004 photo we see a little brick wall. The exact year it changed is a guess.','chapel-2004','L09');
note('ChapelPorch ChapelReturn ChapelLeanTo','A roof that leans','Look at the low roof by the spire. The old pointed windows are now inside an office. A plan helps us draw the new rooms. We have guessed when the roofs changed.','chapel-2004','D98');
note('ChapelHall ChapelHallEnd','A hall next door','Look for the plain double doors across the yard. A short hall was on the map in 1959. The rooms behind it opened on 11 July 1970. We have estimated the join in the roof.','chapel-2004','K32');
note('LanesYard','A cart by the sheds','What could a cart have carried? The sale list mentions an orchard. We added a cart and trough to suggest how a farm could work. The picture on the map shows the buildings.','school-fields-1932','A19');
note('LanesSouth','A missing roof','The old map shows another range beside the yard. It is gone on the 1932 map. We know the shape on the ground. We have guessed the doors, roof and colours.','school-fields-1910','M04');
note('LanesFarm LanesStack','Look for the wide house','The shape of the house matches across four maps. You can still see a house with a red roof in the same spot. We think some walls may be old. The maps cannot tell us for sure.','lanes-1959','K07');
note('GreatCedar','A giant by the path','A cedar tree stood by the front door. Look at the 2019 photograph. How far do the branches reach? The charity says it took the tree down in 2021 after branches broke.','lanes-1967','K08');
note('CedarFirst CedarArch CedarBungalows','What can you see through the arch?','Look for small houses through the brick arch. The charity built homes here in two groups. We know the years. We have guessed which walls changed each time.','lanes-1967','K07');
note('LanesBarn LanesEast LanesWest','A yard behind the road','The early map calls this New Farm. Later sheets say Lane’s Farm. Look for a yard with buildings round it. The 1938 sale catalogue lists an orchard and outbuildings. The open sheds and tree positions are our guesses.','school-fields-1932','A19');
note('RivermeadFarm','The name before the road','Look for the words Rivermead Farm beside a small group of shapes. The name was there by 1959. Keep your finger on the little steps in the outline. Can you find them on the next map? The roof uses clues from much later heights.','farm-1959');
note('BendHouse','A shape that stayed','The little steps in this roof outline are still on the 1974 map. Compare them with the shape beside the farm name in 1959. We have kept one model, but the maps cannot tell us which walls are old.','bend-1974','M08');
note('YardEntrance','A roof beside the yard','Find the building just below the round end of the road. Look again on the later map. What new shapes can you see beside it? We have guessed the doors, roof and windows.','norton-loop-1959','M12');
note('BendPairs','Two homes under one roof','Look for two front doors under a long roof. Compare the empty field with the first short rows. Later drawings helped us imagine the windows and garage doors.','junction-1965','D65');
note('StreetPairs','The houses by the bend','Follow the road north. A small square marked El Sub Sta sits near a pair of homes. Can you find the gap before the next group?','street-1967','M12');
note('EastHouses','Count the little steps','Look on the east side for groups with a little step at the front. Some have two numbers in one half. We can follow the roof line but the map cannot show us all the rooms.','street-1967','M12');
note('GarageCourts','Nine doors and seven doors','Find the two rows of small rectangles. One has nine spaces and one has seven. How would you drive between them? The colour of the doors is our guess.','garage-court-1967','M12');
note('WestPairs','Filling the gap','Look across the road from the first few homes. In 1967 the map still left a space here. Later maps show the fronts set back from the street. We are unsure of the year they appeared.','street-1967','R24');
note('Terraces','Five homes by the road','Count the front doors. Can you find a group of three and a pair? Follow the short paths back to the road.','street-1967','D77');
note('WestGarages','Which row is longer?','Find the flat roofs. A local photo shows the dark felt that keeps out the rain. Count six doors on one side and five on the other. We guessed the paint colours.','street-1967','D77');
note('SouthTerrace','Why does the roof take a step?','Find four homes under one roof and two under the next. Follow the path to the front doors. Which pair sticks out towards the green?','street-1967','R25');
note('NorthTerrace','Facing the green','Find one path across the grass. The smaller paths lead to front doors on both sides. Which two doors share a path?','street-1967','D77');
note('EarlierFronts','Two short roofs','Find two little roofs in front of the long roof. A report tells us that people had added rooms here by 2013. We had to guess their exact shape.','street-1967','R25');
note('GreenFront','Windows in a roof','Look for two panes of glass in the low roof. Why might you put windows up there? A drawing shows them and a later report tells us the room was built.','street-1967','R44');
note('NorthAddition','The end of the row','Look at the house nearest the road. Can you trace the extra roof at its side? A plan helped us guess the shape.','street-1967','R48');
note('OldLeanTo','A low glass roof','Look at the end of the row. Can you spot the little glass room? An old drawing shows it here. Try the latest year to see what changed.','street-1967','D67');
note('SouthAddition','One more roof','Look at the end of the pair. Find a roof just below the long one. A plan shows two floors here. We are unsure when they were built.','street-1967','R45');
note('GardenRoom','A room by the garden','Look behind the end house. Can you see a small flat roof? We used a drawing to guess how this room might look.','street-1967','R46');
note('Carpenters','A courtyard in place of the yard','Find the two sheds on the old map. Now count the new roofs. The plans kept some of the old walls around the new homes. The exact building year and the surviving walls are uncertain.','yard-detail-1967','D71');
note('FarmBarn','The outbuildings by the bend','Find the small marks near the top edge. Only parts of this group are clear on the sheet. The model uses low sheds.','farm-clue-1959');
note('BuildersYard','The yard beside the new houses','Find two long, narrow shapes next to the uneven ground. Can you still see the yard on the next map? Later records call this a timber yard. We have guessed how the wood was stacked.','yard-1959','R02');
note('Windpump','A windpump near the pit','Trace the thin line up from the word Windpump to a tiny shape by the roadside group. The tower, blades, height and exact position are estimates. The tank is separately marked to the north-east.','gravel-1932');
note('PitTank','A small square by the track','Look for the word Tank at the foot of the gravel pit. The square gives a location. We do not know the material, height, contents or whether it was connected to the windpump.','gravel-1932');
note('PitShed','A long mark by the track','A narrow building appears south of the track. We have shown open bays, but cannot tell from the map how the building was used.','gravel-1932');
note('Plot416','A bend and a small group','A group of shapes is tucked into a bend on plot 416. Follow the same bend on the later map. We cannot tell the number of homes or their uses from the outline.','land-1898','M05');
note('LowerHouse LowerSheds','Before we see the farm name','Look for the small block and short row just below the windpump. They lie close to shapes by the later Rivermead Farm label. The earlier sheet alone cannot give them that name or prove they are the same buildings.','gravel-1932','M08');
note('Turnpike','The older road bridge','A sloping top is suggested by an old view. We do not know the exact spans of the road crossing. The railway came later.','boat-house-1910','B16');
note('FirstWidening','Work on the bridge','Can you trace the narrow road past the boat house? There was a plan for work on the bridge in 1917. We have estimated when the work was finished.','boat-house-1932','B07');
note('WideCrossing','A wider road','Compare the little road beside the boat house with the wide road on the later map. The two rows of marks come from a photograph with no firm date.','bridge-phone-1959','B17');
note('GreenRail','What colour are the railings?','A photograph taken during the July flood shows a dark green railing and the edge of the bridge above the brown water.','bridge-water-2007','P01');
note('BridgePhone','Calling home','Look for the little letters T C B across the road from The George. They tell us about a telephone call box. We have guessed its shape and colour.','bridge-phone-1959','M08');
note('LoddonBridge','A road across the water','Look for the railings in the flood photograph. The bridge works are documented, but the finished width and completion year still need checking.','bridge-water-2007','B08');
note('LowArch','A road under the tracks','Which vehicles could fit below the arch? The gap is on the oldest map. We used a later photograph to help us draw the shape.','arch-1959','M08');
note('ArchPlates','Two triangles','Look for two triangles and a stripe across the top. The signs help drivers to check if a tall vehicle will fit.','arch-1974','J29');
note('QuarterPost','Two little letters','Can you find the tiny letters MP? They mark a post that helped people on the railway measure distance. We have guessed its shape.','arch-1959','J28');
note('RailOverRoad','A road beneath the trains','A new opening let cars pass under the tracks. Look at the older map. Was there a road here before? We have guessed the shape of the supports.','railway-1959','T06');
note('BrickRailwayArch','Big and little arches','Find a little arch at the end of the snowy path. The old drawing suggests a big opening with two smaller ones on either side. The sizes and hidden brickwork are estimates.','rail-walk-2000','B15');
note('RoadResidence','A house near the old road','The survey marks this house 656. Find the new road in 1974. What has happened to the house and its garden?','river-ponds-1959','M17');
note('RiverYard','A yard beside the river','Several little blocks are drawn almost touching here. The number is a map clue. The shapes of the doors are guesses.','boat-house-1910','M03');
note('GardenCourt','A long strip of grass','The 1932 map says Tennis Grounds. We show a net for the game. The map cannot tell us how many nets there were.','tennis-grounds-1932','M05');
note('SouthCourt','Where was the second court?','The 1939 and 1942 lists both describe two courts. We have put them end to end within the old enclosure. Their arrangement is uncertain.','tennis-grounds-1932','B13');
note('TeaRooms','A building beside the river','Look for the short side of an L. The 1939 list mentions a café with rooms above. This is one possible place for it. The use in other years is uncertain.','river-ponds-1959','B13');
note('GardenTerrace','A place for tea','Imagine sitting at a little table in the shade. Our striped roof and chairs are guesses. A sale list mentions a tea or dance room in 1928.','tea-gardens-1932','K73');
note('DanceHall','The long part of the L','The map gives us a long shape beside a smaller one. A 1939 list mentions a club with a dance hall. This is one possible place for the music.','river-ponds-1959','B13');
note('TeaBungalow','A small home by the drive','A bungalow appears in the 1928 list. A later survey shows number 660. We cannot be sure it was the very same home.','river-ponds-1959','K73');
note('SmallGreenhouse','A place for plants','The 1942 list includes a greenhouse and an orchard. We know the names. We have had to imagine the panes of glass and the places of the trees.','tea-gardens-1932','B14');
note('DivingBoards','A spring above the water','The 1939 list mentions diving boards. We had to choose a place for them and guess how high to make them. Stay away from the river today.','tennis-grounds-1932','B13');
note('Cubicles','Can you count the doors?','The 1942 catalogue lists thirty bathing cubicles. We show three groups of ten so we can count them. The colours, rows and exact position are guesses.','tea-gardens-1932','B14');
note('TheGeorge','The George at Loddon Bridge','Start at the big chimney. Count three groups of windows facing the road. A fanlight sits above the central door. The listing dates the core to the eighteenth century. The model takes its dimensions from the 2019 elevations. Earlier details are estimates.','george-2016','B27');
note('InnReturn','Two roofs by the river','The listing and the existing south-east elevation show two hips. The 1959 outline already turns back into the yard. The bay windows have changed. Their earlier shape is uncertain.','crossings-1959','B27');
note('InnNorth','The range behind the pub','In 1999 the lower roofs are already here. Look for the small gable and grey roof at the back. An extra floor was suggested. The inspector said no in August 2000.','inn-snow-2000','K64');
note('EarlyLights RiverBays','Windows facing the river','Look at the shape below each of the two roof peaks. A bay sticks out from the wall. The old view suggests bays, but we cannot date the little panes of glass.','inn-snow-2000','B16');
note('HangingBoard','A sign on a post','Can you find the pale post by the old bridge? We can see it in a postcard, but cannot read the words on the sign. The lettering here is imagined.','boat-house-1910','B16');
note('InnPorch GreenBoard','Signs and a side door','Look for the low roof on posts. An old picture shows a different board by the road. We have estimated its lettering and colours.','sign-2015','K68');
note('RiverFence','The river edge','Count the chimneys under the snow. Below them a low railing follows the bank. The view does not tell us when it was first put there.','inn-snow-2000','K66');
note('TimberScreen','Wood by the river','Can you see the short wall of boards from the bridge? Find it again in the summer picture. The length of the screen and spacing of the roof timbers are estimates.','inn-summer-2022','K69');
note('Courtyard BlueParasols','A shady seat','Blue parasols stand by the road. The garden on the other side has wooden chairs and strings of lights. These are things we can move. Look for them in the pictures.','inn-summer-2022','K72');
note('InnSign','Find the name twice','Look at the gable by the tall chimney and the letters above the door. The street photograph shows the sign and hanging baskets. Letter styles, sign decoration and flower colours are approximations.','george-2016','P04');
note('GardenWillow','Branches above the water','The photograph shows leaves hanging down beside the tables in July. This tree stands for the riverbank willows. Its location, shape and height are estimates.','tables-2007','P03');
note('InnDeck','A terrace above the bank','The 2019 survey shows a raised deck. Look at page 7 of the design statement to see the rail, steps, flood wall and tables. The pub roof and timber deck are separate pieces of the model.','george-2016','B05');
note('Stable','The yard behind the inn','A second range is mapped behind the inn. The open bays, doors and uses of the individual rooms are estimated.','crossings-1959','B01');
note('RiversideTables','The garden under water','Compare the legs of the tables in July 2007 with the terrace in the later plan. Furniture can move. The row is illustrative. Neither the depth nor the extent of the flood was measured from the photograph.','tables-2007','B28');
note('BoatHouse RowingBoat','A little boat house','Find the words Boat House below The George. The map tells us where to look. We have guessed the look of the boat, the roof and the landing.','boat-house-1932','M05');
note('GoodCompanions','The corner by the pub','Find the big building, then the nearby post office. A planning card records completion in July 1956. We have used a later view to estimate the roof and window pattern.','corner-1959','B23');
note('CornerFrames CornerRefit','Two sets of windows','Count the six top windows above the door. The white frames in the earlier photograph are dark in the later view. Does the roof change too? The colour in 1956 is an estimate.','corner-1959','D02');
note('PubGarden','Seats by the grass','There are two swing seats and long tables in the garden photograph. We have guessed the positions on the lawn.','road-corner-2014','D02');
note('Parasols','Tables on the corner','The modern view gives clues to the pub garden. The number and colours of the parasols can change.','road-corner-2014','D05');
note('RedTelephone','A phone on the map','Find the tiny letters TCB. They stand for telephone call box. We have chosen red for the model. The map does not tell us its colour.','post-1959');
note('FiveGuys','What changed in the car park?','The bare steel frame was visible in September 2025. In December you could see the sign. The restaurant opened on 26 January 2026. Look for the red walls, steps and ramp. The number of bins, roof equipment and finishes are estimates.','roundabout-1974','T50');
note('OrderLanes','Two lanes under one roof','Follow two cars towards the curved roof. The plan shows a place to order in each lane. The order screens and supporting ribs are drawn from the design. Cars are examples.','roundabout-1974','T42');
note('HeightBar','Will it fit?','Look at the red frame above the drive. The plan shows two gaps below a single bar. Its exact shape and installation date are estimated.','roundabout-1974','T45');
note('RestaurantPole','Above the traffic','The December photograph shows this high sign before the restaurant opened. The drawing gives its height as eight metres. The angle is estimated.','roundabout-1974','T49');
note('DinerFence','Is it open yet?','The sign was up in December 2025, but a metal fence was still there. We have guessed how far it went. The report says the doors opened in January 2026.','roundabout-1974','T49');
note('DinerBins DriveGuide','Which way?','The January photograph shows an arrow in a planted island. Where would you go to order from a car? Where would you walk instead?','roundabout-1974','T50');
note('CinemaRecess CinemaATM','Money by the doors','A plan shows a small cash machine by the doors. Look for a tiny rectangle beside the big glass windows.','roundabout-1974','J22');
note('FirstCafe','A new door on the left','A café opened beside the cinema. The drawing shows seats outside. Look for the high sign and the red strip over the door.','cinema-dry','J23');
note('CoffeeFront','A bigger café','The builder could move the windows forward. Point to the new place for the high red sign. The exact year of the move is a guess.','cinema-dry','J24');
note('ProgrammeBoards','What could you watch?','A large white board was high up on the side wall. It told people which films they could see. The little marks on our board are made up.','cinema-flood','T28');
note('LitBoards','A bright screen outside','An old white board has become a dark display. Look for the lamps above it. The pictures on our display are made up.','cinema-dry','T30');
note('Cinema','A roof made of glass','Follow the long bright roof between the brick walls. Look at the little map on the opening advert. Can you find the circle that helps us get here? The walls and high entrance follow measurements and photographs. The ramps and railings are estimates.','roundabout-1974','T24');
note('UpperScreens','Two more screens','Look at the pale walls over the red bricks at each end. The plan shows where two new screens could go. A cinema history says 2000. Council approval is dated June 2001. We show the extra height from 2002 as an estimate.','roundabout-1974','T27');
note('OriginalLetters','Red letters on the canopy','In the December 1999 photograph the old name ran across the white band. Look above the doors and trace the triangle at the top. We have guessed some details of the frames.','roundabout-1974','T28');
note('CinemaLetters SideSigns','What changed above the doors?','Find the purple strip below the word Showcase. Can you still see the triangle over the doors? The proposed signs and the later photograph differ in small details. We use plain lettering.','cinema-dry','T30');
note('RaisedGable','Steps up to the door','The drawing shows a floor above the ground and little windows in the roof. This is a different house from the white one in the flood picture.','river-ponds-1959','K77');
note('NurseryHouse','Windows in a roof','Count the four little windows. They have their own roofs. This house later became an office. Can you find the long lower part too?','nursery-house-2007','K84');
note('TallGardenSign PotDisplay','Find the white house','Look for the hanging baskets and a tall sign. The water made a picture of the sign. Can you point to the reflection?','nursery-house-2007','K79');
note('NurseryShop NurserySign','A low roof over the shop','Find the words on a long green board in the photograph. In July 2007, water covered the ground in front.','garden-flood-2007','K80');
note('NurseryGlass PlantBenches','Lots of little roofs','An inspector saw a greenhouse and plants here. Our model shows rows of little ridges and open space between the buildings. The plants are guesses.','garden-cars-2009','K85');
note('GardenEntrance','A curved top','Here is the older green panel. The entrance now has an arched sign and a covered way. How could it help people on a wet day?','garden-cars-2009','K96');
note('FishShop','Behind the big shop','A sign in the 2007 picture mentions fish. A separate building appears behind the main one on the plan. The date when it first opened is uncertain.','nursery-house-2007','K85');
note('ShopPlay','A little tower','This summer picture shows a play area behind a low fence. We have guessed when the play equipment came and went.','garden-play-2008','K81');
note('WestShop WestPaint','Beside the play tower','The same light roof can be seen above two different shop fronts. Can you spot the lower part of the roof in the drawing?','garden-play-2008','K87');
note('AnimalSign','New letters at the shop','In the 2008 picture the wall is pale. In the 2021 photograph there is a dark wall with bright orange letters.','garden-play-2008','K88');
note('Valet','Two little roofs','How many cars could fit under these covers? Find the main road beside them. The positions of the screens are estimates.','garden-cars-2009','K90');
note('Depot Sheds','A row of tiny roofs','In 2024 there were sheds and greenhouses on display. The earlier storage buildings are very hard to see in the old air pictures.','garden-cars-2009','K95');
note('DisplayRoom ShopReturn','A longer shop','A tall gable sits beside a lower dark wall. Look at the two views in the file. Can you spot a fence that used to be there?','garden-cars-2009','K94');
note('TriangleStation BRSigns','A station on stilts','See the wooden boards beside the train. Look below them. What holds them up? The platforms are in a photo from January 1987. We use a reported opening year of 1986.','train-1987','V38');
note('PlatformStairs','Which way up?','From the ticket office, follow the steps to the train for London. Which way would you go to catch the train to Reading?','station-steps','V42');
note('BookingOffice','Where can we get a ticket?','Look through the windows. Count the green seats. The little building is just over 15 metres long. We have guessed how it looked at first.','ticket-hall','V41');
note('LaneArch DividedArch','Two paths, one arch','Long before the station, a lane ran under the railway to a farm. Look for the fence in the new photo. Which side leads to a platform? The fence is a later clue.','arch-2021','V43');
note('StationSigns TactileStrip','Where should we wait?','Compare the two photos. There is a yellow line now. Can you spot the bumpy paving near the edge? We do not know the year it was put in.','platform-2014','V40');
note('Chequers','The inn before the shops','Look for the white walls, shutters and high sign by the road. A photograph shows their shapes. We guessed the pattern on the sign.','bosco-1959','D57');
note('EastLodge','The lodge in the trees','Can you follow each slope up to the top? A picture shows a roof with many sides. We have guessed the measurements and the walls behind the gate.','town-1898','C34');
note('StJohnBosco','An opening-day picture','Look above the people for three high windows and a small tiled roof over the entrance. The photograph helps with the front of the church.','bosco-1959','C33');
note('Presbytery OldHall','Across the lane from the inn','Follow the line of buildings behind the church. Find the hall and look for the school on the older map. The walls and roofs here are estimates.','bosco-1966','C02');
note('EarlyBank','A bank beside the hall','Look for a bank across the street from the first shops. We can see where its walls were on the plan. The sign and roof are estimates.','shops-1966','M20');
note('EastChequers','A wall full of holes','Find a pale screen above the shops. It appears when cars could park outside and again after the cars have gone.','screen-2008','C06');
note('PrintRow','Where the shops bend','Look along the line of upper windows. The row changes direction where the street bends. The signs and displays change more often.','square-2020','D38');
note('WestCorner SouthArcade','Two sides to the precinct','The 1974 map has shops on both sides. Count the brick piers in the photograph. The doors and shop colours are estimates.','shops-1974','P09');
note('WestArcade','A covered walk','The brick piers let you walk from one shop to the next under cover. The first Waitrose had another door at the back.','window-2012','D39');
note('WestRidge','Look up at the roof','The low roofline in the old photograph changes to a long ridge. We first include it in the year of a later picture.','clock-2025','D44');
note('FirstWaitrose','A shop with two doors','The old shop had doors on the shopping street and the car park. Which way do the cars face in the older photograph?','shops-1974','D39');
note('FrozenFood','A different name','People remember where the first supermarket stood because a frozen food shop later used this building. The lettering here is an estimate.','ice-2015','D47');
note('GabledShops','A pointed roof','Look for the little triangle above the shops. Follow its outline in the front view on the plan.','shops-1974','D51');
note('WoodleyHouse','Windows in a roof','Count the little roofs over the windows. The height comes from a recent survey. The earlier roof may have looked different.','shops-1974','D53');
note('SouthParade','A later row','The old map still shows homes. The design statement dates this row to the 1990s. We use the middle of that decade as an estimate.','shops-1974','D55');
note('Waitrose','A bigger shop','In May 1983 the shop moved across the street. Look for its wide tiled roof. The trolley line and side rooms follow later photographs.','shops-1974','D39');
note('RedBox','Find the red postbox','Can you see a small red postbox near the clock? A survey marked a postbox here before the photograph was taken.','clock-2025','D32');
note('Sail','A small white sail','Look for the play space and its curved roof. Count its high corners. A bigger cover stands further along the street.','clock-2025','D32');
note('Refill BedShrubs','Fill a bottle','A blue post has a little metal spout. Can you see a bottle shape below it? The shops behind it help us find the right side of the wall.','clock-2025','J43');
note('ParadeBoards','Names behind the trees','A photo of the new water tap also caught three shop names. We use them to help us put the tap in the right place.','clock-2025','J43');
note('GardenWall','A wall for four trees','Roots were pushing up the paving. Look for the curved brick wall. It leaves room for soil all round the trees.','clock-2025','C07');
note('Stage','Space to perform','This bigger sail shelters a low stage. Find the slope at the side and the patterns in the screen. The small shapes are estimates.','clock-2025','D34');
note('Clock','The market clock','Look up at the clock above the shoppers. Its modern shape is much clearer in the picture than on a street plan. We have estimated how it looked in earlier years.','clock-2025','C01');
note('Market','Market day','Look for the stall covers. We have used a photograph of one market day. Where the stalls stand can change.','stalls-2022');
note('RoadsideCottage OldShed','Homes on the bend','The photograph shows one tiny dormer in a sloping roof. The older map gives the two homes different names. We can compare the plots but cannot point to a well.','rose-1959','K12');
note('CottageWing CottageRear','Is the roof still the same?','The same pair faces the road. Can you see a small shape joined on at the back? We have used the maps, roof heights and photographs to estimate the later wings.','rose-1967','K14');
note('FostersPair','Two cottages and a name','Look by Fosters Lane. The 1959 map puts the name Crockham Well Cottage here. Which part is deeper? Can you find the two smaller squares behind?','fosters-1959','M28');
note('FostersFront FostersPorch','Shutters and chimneys','Find two chimneys in the photograph. The dark panels by the windows are shutters. The side additions are estimates based on drawings, a photograph and roof heights.','fosters-1967','K13');
note('MainHall HallLights','Let in more light','The first church had narrow windows facing one way. In 1985 extra windows were cut into the wall. Find the red door and trace the stepped wall.','church-side-2014','K30');
note('UpperHall UpperHallBefore UpperHallAfter','The old Scout Hut','The scouts met here. People call it the Upper Hall now. Look behind the building to see small high windows. Builders made them bigger in 2015.','methodist-1967','K24');
note('StennerRoom','A place to meet','By the late 1970s there was another small room on the north side. We matched the room plan to the roof. The year is approximate.','church-side-2014','K30');
note('ChristChurch','How did the roof get up there?','The builders made the frame on the ground. Then a crane lifted it. Count the long windows under the pyramid. Can you see another roof beside it?','church-2005','K28');
note('SanctuaryGlass SouthGlass','A lake in a window','The two corner windows tell stories about Woodley. Their colours here are estimates. Look at the original glass in the pictures to see a kingfisher, a plane and two churches.','church-2005','K20');
note('SwimmingPool','A pool by the car park','Find the long rectangle on the old map. Much later, a plan still shows the pool behind the library. Children at Beechwood Primary used it. We do not know the last day they swam here.','pool-1974','D08');
note('PoolWater','A place to swim','Swimming Pool is written on the map. The colour, markings, fence and steps are guesses. Later we show only the shape of the pool.','pool-1974','M21');
note('FormerBasin','The old pool','The plan still shows the long shape behind a fence. The pool was out of use by 2021. Its exact finish is a guess.','pool-1974','D08');
note('PrintingWorks','The printing works','Find the labelled block across the yard from the pool. The shape on the map gives an outline. The roof and machinery are uncertain.','number-six-1974');
note('LibraryParade ParadeHip','A roof beside the path','Find the shop windows that stick out. The old roof has slopes at both ends. We place this row in the 1980s. Its exact opening is uncertain.','pool-1974','D15');
note('ParadeSigns','A café in the parade','One shop became a café in 2019. Find the name Crumbs. An interview tells us that the café grew into the next shop too.','pool-1974','D20');
note('ParadeWorks','Scaffolding above the shops','The 2026 photo shows building work. We keep that last known stage in the classroom view. The heights follow the drawings. We still need a picture of the finished building.','pool-1974','D19');
note('Cooperative','Find number 6','Look for the number 6 on the building. The map tells us how wide it was. A local history records a Co-op here. The shopfront and roof are our guesses.','number-six-1959','D27');
note('WiderShop','A much wider shop','Number 6 is wider on the later map. Look for the same row of garages behind it. We have estimated the doors and the signs.','number-six-1974','D29');
note('GarageRow','A line of little boxes','Can you count the garage doors? The row is on two maps. A later report tells us the garages had gone by 2009. The colours are estimates.','number-six-1966','D28');
note('PublicConveniences','Two little letters','Look between the row of garages and the road for P C. They stand for public conveniences. People could stop here to use the toilets.','number-six-1974','D29');
note('MarketStore','Shops, surgery and homes','Look up from the supermarket door. A surgery and flats share this tall building. The council papers confirm that the building was here by 2011.','supermarket-2010','D24');
note('AdviceBuilding','An office beside the library','The planning history refers to advice services here. We have used a modern footprint and an estimated start for this version of the building.','pool-1974','C10');
note('SmallWorkshop','A smaller building','The current plan gives the footprint of this small building. We do not know its exact date or early use.','pool-1974','M22');
note('Library','A diamond inside a square','The library moved here in May 1986. Look down at the roof. A diamond of daylight reaches the courtyard in the middle. Follow the same shape in the plan.','pool-1974','D08');
note('LibrarySide','A small addition','The east side has high windows and a low extension. We include the extension when the 2021 record describes it. The council agreed to the work in 2010.','pool-1974','D10');
note('EntranceBoard','A wall of glass','Find the red frames and a small white sign beside the glass. The photograph helps us choose the colours. The layout of doors and notices may have changed.','pool-1974','C17');
note('RoofPanels','What catches the sunshine?','The council found solar panels and two heat pumps in place by 2022. The drawings help us lay out the rows. Can you still find the courtyard?','pool-1974','D09');
note('OakwoodBeds','Walk between the plants','A plan shows a pine and a lime. Follow the path between the beds. Where are the green boards in the photos? The edges of the beds are our best guess.','oakwood-2025','J45');
note('OakwoodCentre','Three ridges and a round room','Follow the two pointed ends above the door. Can you spot a third roof on the right? Go round to the back to find the round room beside the garden.','oakwood-2025','K34');
note('AlanCornish','A name over the door','Find the theatre sign on the left. It tells us the name of someone who helped local children put on shows. The naming ceremony was in 2016.','oakwood-2025','C24');
note('CafeParasols','A table in the shade','The May photograph shows sunshades. We used it to imagine the tables in earlier years too. Can you spot where people could sit in the shade?','oakwood-2025','P14');
note('CafeCover','Shelter by the café','By December 2025 there was a new shelter. Compare the earlier photo with the new roof. Count the spaces between the posts. Which door is still easy to reach?','oakwood-2025','K39');
note('CoronationHall','A little porch','The programme dates the hall opening to 1956. Look at the little shape sticking out at the bottom of the building. The porch is still there now.','hall-1959','K41');
note('HallShutters','The other side of the hall','Can you see a row of windows? Look for a ramp beside a door. Some windows have shutters. We do not know when people put them up.','hall-2014','K42');
note('HallBoard','A board by the road','Find the little notices beside the trees. What might you put on a board outside a hall? Look at the photograph to see where the cars stop.','hall-2014','P13');
note('MemorialCourts','Two courts at a corner','Use a finger to trace the two courts on the map. Turn your hand to show which way people played. We have guessed the colour and the positions of the nets.','courts-1932','M06');
note('GroundHut','Was this the old hall?','There is a long building on the map. People remember a wooden hall. We do not know if this is the very same building. Does the map give it a name?','courts-1932','L06');
note('WarMemorial','A circle on a stone','The park was a place to remember people long before the stone arrived in 2014. Can you see a little circle of leaves near the top? It is called a wreath.','memorial-2022','K47');
note('MemorialGates GateHelmet','Poppies on the gates','Find the tree shapes on the gates. Can you see the red flowers? People wear poppies to remember. The gates were changed in 2018.','panels-2022','K48');
note('ParkPanels ParkPoles','Six boards with stories','Count the boards in the photograph. They tell us about people who lived in Woodley in the First World War. Look for the poppies at the bottom.','panels-2022','K49');
note('SkatePark','Two different ends','A map from 1932 shows tennis near this spot. Today there is a skate park. Find the steps. Which end of the path curls up like a wave?','courts-1932','K54');
note('ParkPlay SpiralSlide','A slide that curls','Follow the green tube with your finger. How does it twist? The new play area opened in 2022. We know where the tower is. Some of the smaller toys may be in other places.','courts-1932','K57');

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
    [y<1947?'farmyard-1932':y<1967?'moor-1967-68':'workings-1968','Look for the wet parts of the meadow. Ponds can change even within one year.'],
  showcase:y=>y<1974?['reading-road-1959','Trace Reading Road between the long gardens. Where could the roundabout fit?']:
    ['roundabout-1974','Try to follow the road through the middle of the circle. Today you can. What is different on the old survey?'],
  precinct:y=>y<1965?['chequers-1959','Find the inn. What can you see across the road?']:
    y>=2022?['clock-2025','Look for the clock. Can you match its shape to the model?']:
    [y<1974?'shops-1966':'shops-1974','Count the rows of shops. Look for a way to walk between them.'],
  crockhamwell:y=>y>=1982?['church-2005','Count the five tall windows. Find a different building behind them.']:
    y>=1963?['methodist-1967','Can you find the old hall in the new church?']:
    y>=1936?['islands-1959','Where could the ducks land? Follow the islands into the next picture.']:
    ['well-1871-72','Find the old road and follow the bend. Can a place name tell us exactly where to dig for water?'],
  library:y=>[y<1974?'gardens-1959':'pool-1974','Use Headley Road to find the same ground. Which clues show what came before the library?'],
  oakwood:y=>y<1956?['tennis-1932','What could you play in the park? Trace a rectangle.']:
    [y<2004?'hall-1966':'oakwood-2025','Find the earlier hall on the edge of the park and look west. Where is the newer building?']
};
export function objectName(key){
  const greenNames={WestGarages:'Garages by the green',GarageCourts:'Garages across the road',
    NorthTerrace:'Five homes facing the green',SouthTerrace:'Six homes facing the green',
    EarlierFronts:'Two lower roofs',GreenFront:'The room with two rooflights',
    NorthAddition:'Wider end house',OldLeanTo:'The old glass room',
    SouthAddition:'Two-storey side extension',GardenRoom:'The rear room'};
  return greenNames[key]||key.replace(/([a-z])([A-Z])/g,'$1 $2').replace('Builders Yard','Builder’s yard')
    .replace('Lanes ','Lane’s ').replace('Plot416','Plot 416');
}
export function evidenceClue(s,model){
  const n=landmarks[model];
  const image=model==='SeniorSchool'&&s.v.year>=1967?'courts-1967':n?.specimen;
  const [id,body]=n?[image,n.body]:
    s.id==='fields'&&s.pair==='timber'?[s.v.year>=2020?'slats-2020':'timber-2009','Follow the handrail up from the edge of the bridge. Where is the camera in the other picture?']:
    s.id==='school'&&s.pair==='playground'?['school-1967','Find the field on the old map. Open the school photo to count the tunnels and tyres. The 2026 letter names the boat and the tunnels. The photograph gives us their shapes.']:
    s.id==='bridge'&&s.pair==='tables'?[s.v.year===2007?'tables-2007':'george-2016','Find The George beside Loddon Bridge. Where could the water reach?']:
    s.id==='bridge'&&s.pair==='crossings'&&s.v.year>=1965&&s.v.year<1982?['tadpole-1979','One end of the train is wider. Can you find the triangle on the narrow end? The photo was taken in Reading.']:
    s.id==='bridge'&&s.pair==='crossings'&&s.v.year>=1939&&s.v.year<1965?['redhill-1962','Find the chimney and the big wheels. The photo shows a train from Redhill at Reading.']:
    s.id==='showcase'&&s.pair==='platform'?s.v.year>=2024?['electric-2024','Look for the door in the middle of the yellow end.']:
      s.v.year>=2021?['arch-2021','Find the route underneath the station. How many paths are there?']:
      s.v.year>=2011?['platform-2014','Can you follow both lines along the platform?']:
      s.v.year>=1986?['train-1987','Find the little lights above the wooden fence. How many are there?']:
      ['railway-1959','Here is an older view of the railway. Can you see a station?']:
    s.id==='showcase'&&s.pair==='nursery'?[s.v.year===2007?'garden-flood-2007':'garden-cars-2009','The long roof and the name help us find the garden centre in two summers. Look for cars. Look for water.']:
    s.id==='showcase'&&s.pair==='five-guys'?['roundabout-1974','Find the land beside the circle. Compare the parking rows in the 2017 survey with the two lanes on the later plan. Check the red signs against a photograph.']:
    s.id==='showcase'&&s.pair==='cinema'?['roundabout-1974','Find the circle that was here before the cinema. Compare the triangular window in two later photographs. Look for the change in the letters below it.']:
    s.id==='showcase'&&s.pair==='arrows'?['flyover-2007','Find the arrows reflected in the flood. This is north of the circle.']:
    s.id==='showcase'&&s.pair==='ramps'?[s.v.year<1974?'new-road-1965':'ramps-1974','Follow the railway north of the roundabout.']:
    local[s.id](s.v.year);
  const a=asset.get(id),source=link.get(a.source);
  const rec=n?.record&&link.get(n.record);
  const play=s.id==='school'&&(s.pair==='playground'||['S44','S46'].includes(n?.record));
  const diner=s.id==='showcase'&&(s.pair==='five-guys'&&!n||['FiveGuys','OrderLanes','HeightBar','RestaurantPole','DriveGuide','DinerFence','DinerBins'].includes(model));
  const cinema=s.id==='showcase'&&s.pair==='cinema'&&!n;
  const title=n?.title||(diner?'Two routes through the car park':cinema?'Above the doors':play?'Look along the grass':'What can we check?');
  const date=a.title?a.date.slice(0,4):source.date;
  const caption=(a.title||'Ordnance Survey')+' · '+date;
  const displayTitle=a.kind==='photo'?'Open photograph':'Open survey';
  const green=s.v.year>=2026&&['NorthTerrace','SouthTerrace','GreenFront'].includes(model);
  const roofView=fresh('map/assets/green-path.webp');
  return '<section class="clue-proof"><h3>'+esc(title)+'</h3><p>'+esc(body)+'</p>'+
    (green?'<figure class="path-picture"><a href="'+roofView+'" target="_blank" rel="noopener">'+
      '<img src="'+roofView+'" width="1100" height="825" alt="Open the full model picture. One path passes between two trees. Smaller paths lead to the front doors."></a>'+
      '<figcaption><small>3D model · 2027 · based on a local photograph</small>Can you trace the path between the trees with your finger?</figcaption></figure>':'')+
    '<button class="map-choice" '+act('asset',id)+'><img src="research/'+a.file+'" alt="">'+
    '<span>'+label(a.source+' · '+date)+'<b>'+displayTitle+'</b><small>'+esc(a.alt)+'</small></span>'+icon('zoom',18)+'</button>'+
    '<div class="actions">'+overlayLink({asset:id,label:caption})+
    (diner?outbound(link.get('T38').url,'T38 · Car park in 2017','arrow-text')+
      outbound(link.get('T45').url,'T45 · Lane plan','arrow-text')+
      outbound(link.get('T49').url,'T49 · Building in December','arrow-text')+
      outbound(link.get('T50').other_url,'T50 · Find the arrow','arrow-text'):
      model==='GreenFront'?outbound(link.get('D66').url+'#page=2','D66 · Find the rooflights','arrow-text')+
      outbound(link.get('R44').url+'#page=2','R44 · Check the report','arrow-text'):
      cinema?outbound(link.get('T28').url,'T28 · December 1999','arrow-text')+
      outbound(link.get('T30').url,'T30 · December 2023','arrow-text'):
      play?outbound(link.get('S44').url,'S44 · School from above','arrow-text')+
      outbound(link.get('S44').other_url,'Look from the field','arrow-text')+
      outbound(link.get('D84').url,'D84 · Two sizes of house','arrow-text')+
      outbound(link.get('S46').url+'#page=4','S46 · School letter','arrow-text'):rec?outbound(rec.url,rec.id+' · '+(rec.kind.includes('Catalogue')?'Read catalogue':'Check record'),'arrow-text'):'')+'</div></section>';
}

// Reuse the research register verbatim. This is bundled into the website, so
// opening a picture never contacts a third party, even in a classroom.
import addresses from '../../research/data/places.json' with {type:'json'};
import atlas from '../../research/data/viewpoints.json' with {type:'json'};
import evidence from '../../research/data/evidence.json' with {type:'json'};
import history from '../../research/data/timeline.json' with {type:'json'};
import catalogue from '../../research/data/sources.json' with {type:'json'};
import maps from '../../research/data/maps.json' with {type:'json'};
import photos from '../../research/data/photos.json' with {type:'json'};
import trails from '../../research/data/trails.json' with {type:'json'};
import gallery from '../../research/data/gallery.json' with {type:'json'};

const indexed=items=>new Map(items.map(x=>[x.id,x]));
export const places=addresses.places;
export const place=indexed(places);
export const picture=indexed(evidence);
export const link=indexed(catalogue);
export const trail=indexed(trails);
export const asset=indexed([...maps,...photos]);
export const event=indexed(history);
export {evidence,trails,history,gallery,catalogue};
export const footnotes=history.filter(i=>!i.teacher_only&&i.id!=='accident');
export const plans=atlas.views;
export const view=indexed(plans);
export const host='https://woodley.guygregory.com/';
export const repo='https://github.com/guygregory/woodley/blob/main/';
export const prefix='research/';
export const pack=prefix+'classroom/woodley.html';
export const pdf=prefix+'classroom/woodley.pdf';

export const minYear=1820,maxYear=2027;
export const stops=[1820,1872,1898,1932,1939,1956,1959,1965,1967,1974,1986,2007,2027];
export const shortPlaces={
  road:'Rivermead Road',school:'Rivermead School',bridge:'Loddon Bridge',
  companions:'Good Companions',fields:'Triangle Fields',
  showcase:'Showcase Roundabout',precinct:'Shopping precinct',crockhamwell:'Crockhamwell Road',
  library:'Woodley Library',oakwood:'Oakwood Centre'
};

// Location cameras. Each tuple is x,y, horizontal span in metres at 1.62:1,
// clockwise rotation of the map, depression angle, model year and comparison.
export const cameras={
  road:[783,56,270,19,47,1967,1959],
  school:[813,773,221,28,40,1967,1932],
  bridge:[554,-455,180,315,36,1959,1974],
  companions:[575,469,113,92,34,1959,2027],
  fields:[1226,247,966,-26,51,2007,1959],
  showcase:[765,-619,327,344,52,2027,1974],
  precinct:[139,1198,266,11,46,2025,1959],
  crockhamwell:[116,869,544,20,53,1932,1974],
  library:[252,1217,115,199,41,2027,1974],
  oakwood:[274,1358,251,-19,35,2027,1974]
};
export const pairCameras={
  name:[797,-30,222,12,48,1965,1959],
  pit:[755,128,354,19,44,1932,1898],
  gap:[782,109,287,22,50,1967,1959],
  trees:[775,101,132,18,49,1967,1974],
  appears:[725,783,382,19,55,1939,1932],
  'first-day':[782,776,163,-18,32,1939,1932],
  courts:cameras.school,
  playground:[782,740,66,352,49,2027,1967],
  older:[784,779,270,18,42,2003,1967],
  arch:[553,-325,139,351,56,1959,1974],
  crossings:[611,-383,477,23,43,1974,1959],
  tea:[619,-603,373,26,48,1939,1974],
  tables:[549,-436,54,22,46,2007,2016],telephone:cameras.companions,meadow:cameras.fields,
  'pit-or-pond':[1068,218,347,9,51,1959,1967],
  platform:[1079,-531,53,214,28,1987,2014],
  timber:[1505,41,48,335,23,2020,2009],
  steps:[919,-83,16,164,42,2014,1986],
  ramps:[907,-342,806,21,52,1974,1959],
  arrows:[787,-318,311,24,25,2007,2015],
  nursery:[649,-709,119,153,23,2007,2009],
  'five-guys':[705,-551,86,326,51,2027,2017],
  cinema:[695,-449,47,343,17,1996,2027],
  mirror:[707,-471,126,20,14,2007,2022],
  circle:[765,-619,342,344,52,1974,1959],
  shops:[139,1189,345,19,53,1974,1959],
  clock:[145,1196.5,49,29,30,2022,1966],
  well:cameras.crockhamwell,walk:[134,1180,190,11,37,2007,1959],
  'library-site':[253,1224,266,12,54,1974,2019],
  'library-words':cameras.library,oak:cameras.oakwood
};
export const extraViews=[
 ['oakwood','Two tennis courts','oak',[199,1441,92,16,49,1932,2027]],
 ['oakwood','Coronation Hall','oak',[348,1378,54,1,26,1959,2027]],
 ['oakwood','The café shelter','oak',[225,1342,43,46,23,2027,2024]],
 ['oakwood','The stone and the gates','oak',[308,1342,49,166,30,2027,2004]],
 ['oakwood','The spiral slide','oak',[206,1444,44,44,35,2027,2011]],
 ['crockhamwell','The islands of North Lake','well',[-76,761,718,12,48,1959,1967]],
 ['crockhamwell','Teal on the water','well',[31,797,18,344,17,1937,1968]],
 ['crockhamwell','A dormer on the bend','well',[109,885,31,233,16,2027,1959]],
 ['crockhamwell','Cottages by Fosters Lane','well',[318,675,39,312,27,2027,1959]],
 ['crockhamwell','A roof lifted by crane','well',[147,844,67,325,26,1982,1974]],
 ['crockhamwell','The red door and the tall windows','well',[150,841,57,14,21,2014,1963]],
 ['crockhamwell','Two colourful windows','well',[131,851,22,272,16,2027,1982]],
 ['road','The old gravel pit','pit'],['road','The tank and the windpump','pit',[720,37,143,331,29,1932,1959]],
 ['road','Follow the farm outline','name',[732,-12,63,42,40,1974,1959]],
 ['road','A roof for two homes','name',[760,-21,61,142,27,1965,1959]],
 ['road','The builder’s yard','gap',[779,174,79,336,35,1967,2027]],
 ['road','From timber to houses','gap',[780,172,68,138,44,2002,2001]],
 ['road','Across the green','gap',[725,137,128,23,68,2027,1974]],
 ['road','The six garage doors','gap',[715.3,158.5,31,133,29,2027,1967]],
 ['road','Opposite the six garages','gap',[715.3,158.5,32,239,32,2027,1967]],
 ['road','New roofs along the green','gap',[734,110,48,216,57,2027,1974]],
 ['road','Between the two trees','gap',[729.9,123.6,44,72,22,2027,1974]],
 ['road','The eastern garages','trees',[815,130,84,312,44,1967,2027]],
 ['road','The steps in the terrace','gap',[735,109,67,21,37,1974,1967]],
 ['school','Five pointed windows','appears',[679.1,967,29,302,18,2027,1969]],
 ['school','A spire above the lane','appears',[679,966,25,276,15,1969,2004]],
 ['school','The yard at Lane’s Farm','appears',[629,878,102,53,45,1932,1959]],
 ['school','Across the farmyard','appears',[630,870,56,167,28,1910,1932]],['road','Two trees on the plan','trees'],
 ['school','Find the wide house','appears',[624,896,74,73,43,1959,1932]],
 ['school','The brick arch','appears',[619,909,47,92,16,2027,1979]],
 ['school','The big cedar','appears',[625,892,59,58,27,2019,2027]],
 ['school','Opening morning','first-day'],['school','The changing campus','older'],
 ['school','Two schools and a turning circle','older',[845,808,203,24,47,2007,1967]],
 ['school','Where the houses stand','older',[850,812,221,340,51,2014,2007]],
 ['school','Which wall stepped forward?','courts',[784,764,80,3,27,2005,2000]],
 ['school','Through the courtyard','courts',[773,777,33,296,47,2027,1967]],
 ['school','Chimney by the gate','courts',[758,799,60,157,24,2027,1967]],
 ['school','Rivermead at play','playground'],
 ['school','Big windows, little house','playground',[758,737,26,33,19,2027,1967]],
 ['school','Six tyres and a zigzag','playground',[769,735,29,11,26,2027,1967]],
 ['school','Look up from the field','playground',[785,750,78,2,19,2027,1967]],
 ['library','Find number 6','library-site',[194,1283,87,192,50,1959,1974]],
 ['precinct','From lodge to church','shops',[76,1295,49,102,23,1948,1932]],
 ['precinct','The two Chequers','shops',[140,1277,53,293,24,1959,1967]],
 ['precinct','Church opposite the new shops','shops',[111,1269,147,22,46,1966,1959]],
 ['precinct','The screen above the shops','shops',[150,1257,67,282,23,1967,2023]],
 ['precinct','The first Waitrose','shops',[130,1178,65,94,21,1974,2027]],
 ['precinct','The move across the road','shops',[144,1108,81,291,29,1983,1974]],
 ['precinct','The northern stage','clock',[131,1269,41,11,25,2019,1966]],
 ['precinct','The four trees','clock',[145,1157,56,316,28,2027,1974]],
 ['precinct','From fruit stalls to the clock','clock',[145,1196.7,38,32,23,2022,1974]],
 ['library','Look over the garages','library-site',[202,1254,92,19,39,1967,2019]],
 ['library','A passage to the shops','library-words',[207,1244,52,104,19,2023,2027]],
 ['library','The red window frames','library-words',[252,1227,32,197,13,2027,1986]],
 ['library','The courtyard from above','library-site',[256,1213,62,17,68,2027,1986]],
 ['library','Find the pool again','library-site',[261,1199,59,19,42,1974,2027]],
 ['companions','Count the six windows','telephone',[578,460,46,87,19,2027,2019]],
 ['companions','The corner in the 1950s','telephone',[575,465,87,107,34,1959,2027]],
 ['bridge','The George from the road','tables',[537,-446,36,282,18,2016,1959]],
 ['bridge','The George from the river','tables',[543,-437,50,73,34,2019,1959]],
 ['bridge','The flooded garden at The George','tables',[552,-434,28,23,34,2007,2019]],
 ['bridge','Where did New Road go?','arch'],
 ['bridge','Stripes on the arch','arch',[561,-347,24,344,14,2027,1959]],
 ['bridge','A little steam train','crossings',[625,-360,59,4,17,1872,1898]],
 ['bridge','Steam and electric','crossings',[623,-358,63,353,24,1962,1872]],
 ['bridge','Why a Tadpole?','crossings',[626,-359,72,355,28,1979,1962]],
 ['bridge','Under the railway','crossings',[626,-359,66,344,21,1959,1820]],
 ['bridge','Across the road bridge','crossings',[551,-473,58,332,18,2015,1898]],
 ['bridge','On the old landing','crossings',[541,-456,57,34,26,1910,1959]],
 ['bridge','The inn yard','tables',[537,-424,47,225,29,2000,1974]],
 ['bridge','The garden doors','tables',[546,-429,34,51,29,2027,2007]],
 ['bridge','At the old petrol pumps','tables',[471.9,-451,26,110,16,1939,2027]],
 ['bridge','The garage grows','tables',[475,-464,87,172,54,1959,1974]],
 ['bridge','A birthday on two wheels','tables',[497,-473,46,117,20,2019,2013]],
 ['bridge','A punt for hire','tables',[551,-459,23,91,29,1932,1959]],
 ['bridge','Tea by the river','tea'],
 ['bridge','A table by the Loddon','tea',[581,-612,52,326,22,1928,1910]],
 ['bridge','The diving boards','tea',[559,-641,49,226,24,1939,1959]],
 ['bridge','Ponds beside the river','tea',[591,-662,134,345,63,1959,1942]],
 ['bridge','Count the changing rooms','tea',[616,-667,77,281,24,1942,1932]],
 ['fields','The Moor in June','pit-or-pond'],
 ['fields','A pair of grebes','pit-or-pond',[1046.31,224.71,6,15,30,1959,1967]],
 ['fields','Teal in the shallows','pit-or-pond',[1034,200,23,4,30,1947,1959]],
 ['fields','Horses near the stud','pit-or-pond',[1273,-344,29,13,22,1950,1932]],
 ['fields','The farm by the railway','pit-or-pond',[1229,-377,154,311,42,1950,1974]],
 ['fields','A pheasantry','pit-or-pond',[1177,-262,63,57,32,1965,1932]],
 ['fields','A cross in the farmyard','pit-or-pond',[1289,442,131,16,51,1932,1967]],
 ['fields','Follow the gravel belts','pit-or-pond',[1324,400,121,319,37,1967,1974]],
 ['fields','Where the water was','pit-or-pond',[1328,267,757,9,57,1968,2027]],
 ['fields','Beside Redwood Lake','meadow',[1547,538,281,222,37,2027,1967]],
 ['fields','Grass above the water','meadow',[1263,72,447,340,32,2007,2015]],
 ['fields','A gate by the river','meadow',[1464,97,76,48,24,2027,2007]],
 ['fields','The gate in the meadow','meadow',[1479,90,16,221,27,2027,2007]],
 ['fields','The pylon by the lake','pit-or-pond',[1211,180,134,26,24,2027,1967]],
 ['showcase','Wires above the railway','ramps',[1253,-601,130,304,41,1950,2027]],
 ['fields','Over the river','timber'],
 ['fields','Where did the path go?','steps'],
 ['fields','Between the banks','steps',[913,-73,47,69,37,2014,1986]],
 ['fields','On The Bader Way','steps',[991,-45,95,315,27,2014,1986]],
 ['fields','Along the wooden deck','timber',[1505,41,33,53,21,2009,2020]],
 ['showcase','The lost row on New Road','ramps',[320,-250,410,14,49,1965,1974]],
 ['showcase','The gap in the road','arrows',[747,-312,105,341,19,2007,2012]],
 ['showcase','Over the river','ramps',[655,-318,132,4,17,2012,1959]],
 ['showcase','Before the station','platform',[1089,-525,247,154,34,1986,1974]],
 ['showcase','Watch the edge','platform'],
 ['showcase','A train with three windows','platform',[1069,-526,21,214,23,1987,2024]],
 ['showcase','Where to buy a ticket','platform',[1177,-559,31,166,23,2021,2005]],
 ['showcase','Where did the cars go?','platform',[1088,-491,194,154,36,2021,2027]],
 ['showcase','Look for the ramps','platform',[1076,-470,171,333,39,2027,2015]],
 ['showcase','The hotel changes its name','platform',[1295,-462,97,277,22,2021,2011]],
 ['showcase','The white bridge','platform',[1214,-469,107,19,22,2021,2005]],
 ['showcase','An upstairs seat','ramps',[824,-248,23,146,18,2013,2014]],
 ['showcase','Find stop number one','ramps',[826,-250,24,56,24,2013,2015]],
 ['showcase','The second shelter','ramps',[790,-368,16,33,21,2012,2015]],
 ['showcase','When the buses left','arrows',[778,-323,199,38,47,2014,2015]],
 ['showcase','The 500 bus','platform',[1171,-534,24,278,18,2024,2021]],
 ['showcase','The steps to London','platform',[1171,-575,47,144,26,2021,1987]],
 ['showcase','One arch, two paths','platform',[1190,-588,22,182,12,2021,1871]],
 ['showcase','Showcase site in 1974','circle'],
 ['showcase','From the cinema to the circle','circle',[720,-552,377,343,67,2027,1974]],
 ['showcase','Five Guys and the drive-through','five-guys'],
 ['showcase','At the entrance steps','five-guys',[698,-551,46,149,22,2027,2017]],
 ['showcase','The two order lanes','five-guys',[713,-555,61,94,26,2027,2017]],
 ['showcase','The red pole and the windows','five-guys',[695,-556,50,322,21,2027,2017]],
 ['showcase','The car park before Five Guys','five-guys',[705,-551,86,326,51,2017,2027]],
 ['showcase','Across the circle','circle',[764,-619,175,9,54,2027,1974]],
 ['showcase','From a train window','ramps',[855,-366,89,12,19,2016,1974]],
 ['showcase','Roads under the trains','ramps',[810,-416,107,340,16,1974,1959]],
 ['showcase','The staggered crossings','circle',[699,-596,77,322,29,2027,1974]],
 ['showcase','The garden centre in July','nursery'],
 ['showcase','Four windows in the roof','nursery',[636,-623,48,102,17,2007,2012]],
 ['showcase','Glass roofs and open sky','nursery',[654,-750,155,142,51,2027,1974]],
 ['showcase','The shop under the pale roof','nursery',[612,-692,51,93,19,2021,2008]],
 ['showcase','A longer shop by the drive','nursery',[620,-577,68,34,34,2027,2017]],
 ['showcase','Opening night','cinema'],
 ['showcase','Two cinemas or one?','mirror'],
 ['showcase','Reflections on Lower Earley Way','mirror',[764,-670,88,185,14,2007,2022]],
 ['showcase','A sign moves sideways','mirror',[666,-466,49,340,21,2022,2018]],
 ['showcase','Above the cinema doors','cinema',[695,-449,47,343,17,2027,1996]],
 ['showcase','The long glass roof','cinema',[696,-442,117,8,24,2027,1999]],
 ['showcase','Under the flyover','arrows'],['precinct','The market clock','clock']
];
export const asView=([x,y,span,heading,pitch,year])=>({x,y,span,heading,pitch,year});
export const frameFor=p=>[p.target_en_m[0]-476000,p.target_en_m[1]-172000,p.width_m,0,90,...pairCameras[p.pair].slice(5)];
export function timePair(id,year,pair){
  const view=pairCameras[pair]||cameras[id];
  return year===view[5]?view[6]:view[5];
}

// Short prompts are spoken by a teacher. The closest supporting event follows
// each sentence so that the source can always be checked. Thresholds select
// an interpretation for the story, never an inferred construction date.
const accounts={
 school:[
  [1820,'appears','enclosure','Look across the fields. This is where a school will stand one day.'],
  [1834,'appears','sherman','A chapel stood on the lane. The school would come much later.'],
  [1871,'appears','six-inch','Look across the lane from the farm. Imagine coming here before the school was built.'],
  [1932,'appears','before-school','A field lay behind the plots by the road. Can you picture a school here?'],
  [1938,'appears','school-map','A map maker added the word “School”. We need another clue to find out when lessons began.'],
  [1939,'first-day','first-day','A new school for older children opened in June. Listen to the headteacher’s words.'],
  [1940,'first-day','shelter','School carried on during the war. Plans were made for five shelters.'],
  [1945,'first-day','modern-name','Older children came here for lessons. Look back at the first page of their school log.'],
  [1959,'courts','school-plan','Older pupils learned here. Follow the long roofs. What can you see in the middle?'],
  [1967,'courts','new-neighbours','This was a school for older children. Look down at the shape of its roof.'],
  [1970,'older','transfer','The older pupils moved to a new school. What would happen to this building?'],
  [1973,'older','rivermead','The school was changing for younger children. The name Rivermead is in the plans.'],
  [1980,'older','campus','Two schools were neighbours here. Can you follow the path to the playing field?'],
  [2000,'courts','window-row','Look between the two rows of windows. Can you see a little step at the top of the wall?'],
  [2003,'older','sharing','Rivermead and Addington shared a field. Children from the two schools visited each other.'],
  [2005,'courts','two-projections','Two walls reach out towards the grass. Can you find the four tall windows?'],
  [2009,'older','neighbours-move','Addington moved away. Rivermead stayed on Loddon Bridge Road.'],
  [2013,'older','addington-sales','A new street runs past the school. Can you find where the road used to turn around the trees?'],
  [2019,'courts','school-photo','Look for the long rows of windows facing the field. Now look at the old maps.'],
  [2023,'older','academy','The school became an academy here. Can you still find the old part of the school?'],
  [2025,'playground','play-photo','Two fences stand on the grass. Can you find the long white roof?'],
  [2026,'playground','play-letter','Start at the long white roof. Look across the grass for a silver zigzag. What could it be?']
 ],
 road:[
  [1820,'pit','enclosure','This part of Woodley was mostly fields. Trace a long hedge with your finger.'],
  [1898,'pit','parcel','Look for the space between the old roads. Imagine the sound of digging here.'],
  [1932,'pit','pit','People dug up gravel here. Look for the windpump near the edge.'],
  [1941,'pit','farm-name','A farm record uses the name Rivermead. Look at the ground where the street will go.'],
  [1959,'name','farm','Look for a farm near the long sloping road. Its name has a clue for us.'],
  [1961,'name','older-road-permission','There were plans for new homes. Can you find the track near the farm?'],
  [1965,'name','named-junction','A new road met the old one. Start at the bend and follow the new turn.'],
  [1967,'gap','row','New homes stood in short rows. Trace both sides of the street on the map.'],
  [1972,'name','next-plot','Someone planned a new house. Can you see the little row of sheds on the old map?'],
  [1974,'trees','roads','Follow the street from end to end. Which tiny marks did the map maker leave us?'],
  [1997,'gap','street-register','People kept changing their homes. Can you match today’s street to the old one?'],
  [2001,'gap','yard-appeal','Which walls could be kept when the timber yard changed? Look at the old plan.'],
  [2002,'gap','timber-homes','Houses stood where the yard had been. How many roofs can you see?'],
  [2013,'trees','step','A line of houses steps back from its neighbours. Look carefully at the old street plan.'],
  [2025,'name','bus','A bus loop links the junctions. Follow the road and hunt for its name on two old maps.']
 ],
 bridge:[
  [1820,'tables','inn','The George stood beside the river. Which way would you go to cross the water?'],
  [1847,'tables','market','People came to The George for a cattle market on Mondays. What might you hear?'],
  [1849,'crossings','train','A railway now crossed the river too. Imagine the sound of a steam train.'],
  [1896,'tables','sale','The George was up for sale. A meadow by the water was for sale too.'],
  [1928,'tea','tea-lot','Tea or dancing? The list names a room and two homes by the river.'],
  [1932,'tea','river-play','A boat house stood by The George. Follow the river towards the railway.'],
  [1939,'tea','garden-sale','There was a café and even a dance hall across the river from the inn. What else could you do here?'],
  [1942,'tea','bathing','Look south of the bridge for the changing rooms by the tennis courts. Count the doors in tens.'],
  [1959,'crossings','new-road','The George is right beside Loddon Bridge. Follow the road over the river. Where else could you cross?'],
  [1967,'tables','listed','The George became a protected building. What would you keep about it?'],
  [1973,'crossings','east-link','A new road link reached Loddon Bridge. Look north towards the tracks.'],
  [1974,'crossings','roads','New roads stretched across the valley. Follow the water under them.'],
  [2007,'tables','flood','Look behind The George. What happened to the garden beside the river in July?'],
  [2008,'tables','george-view','Can you find the red brick walls of The George? Look for the bridge next to the inn.'],
  [2019,'tables','inn-drawings','Start at the front door of The George. Count the windows above it and on either side.']
 ],
 companions:[
  [1820,'telephone','enclosure','Follow the old lanes to a corner. A new meeting place will appear here.'],
  [1952,'telephone','neighbour','An early plan mentions a little shop. Watch this corner change.'],
  [1956,'telephone','corner','A clerk wrote down the month when this pub was finished. Look at the corner.'],
  [1959,'telephone','yard','A post office stood near the pub. How could you call a friend from here?'],
  [1984,'telephone','slide','A plan here mentions a slide. What would you put in the garden?'],
  [2003,'telephone','pub-front','Can you find two windows that bend round like a bow? Look at both sides of the building.'],
  [2014,'telephone','corner-photo','Follow the junction past the pub. Can you match the road to the photograph?'],
  [2019,'telephone','pub-lawn','Look over the roof. What can you see in the garden?'],
  [2023,'telephone','pub-refit','Find the six windows over the door again. Has their colour changed?']
 ],
 fields:[
  [1820,'pit-or-pond','enclosure','Water winds through these meadows. Imagine a bird looking for a place to land.'],
  [1925,'pit-or-pond','bridge-farm-sale','Follow the big bend in the river. Can you find a group of farm buildings south of the water?'],
  [1939,'pit-or-pond','stud-directory','A horse breeder worked near the big river bend. Look for the stables.'],
  [1947,'pit-or-pond','teal','People saw little ducks called teal at The Moor. Look for water between the fields.'],
  [1952,'pit-or-pond','stud-plan','A thin strip on a farm plan crosses the railway. Can you follow it?'],
  [1959,'pit-or-pond','birds','Bird watchers came here in June and November. Did they see the same thing?'],
  [1967,'pit-or-pond','moor','An old map shows pits in the valley. Which parts look wet?'],
  [1979,'pit-or-pond','park','Dinton Pastures opened to visitors. Some of its lakes began as holes dug for gravel.'],
  [1987,'meadow','redwood','Look for Redwood Lake. People remember it forming in the 1980s.'],
  [1995,'meadow','grazing','Find The Bader Way. Look for low ground on both sides of the road.'],
  [2007,'meadow','flood','A photographer came to the fields in July. What happened beside the road?'],
  [2008,'meadow','ordinary-water','Can you follow a path across the grass? Look for the river near The Bader Way.'],
  [2009,'timber','bridge-deck','Try tracing the wooden handrails with a finger. Where do they rise?'],
  [2014,'meadow','pool-winter','Trees can stand in water for a while. Can you see a place where the grass might get wet?'],
  [2020,'timber','river-rails','Can you look through the gaps in the sides of the bridge?'],
  [2021,'meadow','cycle-path','How many ways can you find to travel beside the river?']
 ],
 showcase:[
  [1820,'circle','enclosure','Look at the way through the fields. Where could a big circle fit?'],
  [1849,'circle','train','Follow the road towards the river. Look north for a new railway.'],
  [1959,'circle','new-road','Follow Reading Road past the long gardens. Was there a roundabout yet?'],
  [1963,'circle','aerial-survey','A camera looked down on this part of the road. Trace it past the fields.'],
  [1973,'circle','east-link','A new stretch of fast road opened nearby. What might change on Reading Road?'],
  [1974,'circle','roads','A big circle now appears on the map. Can you trace the ways in and out?'],
  [1986,'circle','station','A station opened to the north-east. Look for the railway beyond the roundabout.'],
  [1990,'circle','cinema-outline','There was a plan for a cinema near the circle. Where could people park?'],
  [1995,'circle','cinema','The cinema plan had permission. What other clue could show when people saw their first film here?'],
  [1996,'circle','gala','The cinema opened near the roundabout. Can you follow the road to its front doors?'],
  [1997,'circle','designation','Follow the road north. The road towards Reading had a new number.'],
  [2021,'circle','junctions','There is a road through the middle. How was this different in 1974?'],
  [2025,'circle','restaurant-shell','Look for red walls beyond the roundabout. A new building stood in the cinema car park. Was it open yet?'],
  [2026,'circle','drive-opens','Find Five Guys beside the circle. It opened in January 2026. Look for the red bar where cars enter.']
 ],
 precinct:[
  [1820,'shops','cart-route','Imagine carts following a narrow lane. Where might the shops go one day?'],
  [1871,'shops','six-inch','Look for the inn called The Chequers at the top of the lane.'],
  [1898,'shops','lodge-trees','Follow the track through the trees to the little lodge. How many sides can you count?'],
  [1948,'shops','church','A church stood opposite the inn. There were no long rows of shops yet.'],
  [1959,'shops','lodge','Look for the church and the inn near Headley Road. What might replace them?'],
  [1965,'shops','precinct-first','A row of shops appeared on one side. What stood across the road?'],
  [1967,'shops','demolition','The old church was taken down. Look for space opposite the shops.'],
  [1970,'shops','branch-143','Find the shop with a door on both sides. Which door would you use from the car park?'],
  [1971,'clock','clock','The shopping centre was given a clock. Where would you put it?'],
  [1974,'shops','posts','Follow the route between the shops. Can you find the rows on the map?'],
  [1983,'shops','branch-180','The shop moved across the road. What used to stand where the big roof is now?'],
  [2007,'clock','arcade','Look for the path under a roof beside the shops. Can you spot the clock?'],
  [2022,'clock','stalls','It is market day. Look along the rows of shops for the stripy stalls.']
 ],
 crockhamwell:[
  [1820,'well','cart-route','People walked here with animals and carts. Try tracing the old lane.'],
  [1871,'well','six-inch','Look for a bend in the old lane. A map calls this place Crockham Well.'],
  [1932,'well','recreation-map','Cottages stood along the road. Follow the curve towards the shops.'],
  [1936,'well','teal','A teal is a tiny duck. Look on the water for a little group. Could you count a thousand of them?'],
  [1937,'well','wells','Some cottages shared a well for water. Where does your water come from?'],
  [1958,'well','reconstruct','There were plans to rebuild part of the road. Can you still find the bend?'],
  [1959,'well','two-islands','There was a lake across the road. How many little islands can you find?'],
  [1960,'well','filled','People drained North Lake. Can you trace where the water used to be?'],
  [1963,'well','new-methodist','A new church opened. Find its long grey roof beside the road.'],
  [1965,'walk','precinct-first','People wanted to move the traffic away from the shops. How could they do it?'],
  [1967,'well','filled','Lines of houses cross the old lake. Find the road that bends.'],
  [1974,'walk','posts','Follow the street towards the shops. Look for a place where people could walk.'],
  [1982,'well','lift-roof','A crane lifted a roof into the air. Can you find the roof that looks like a pyramid?'],
  [1986,'well','glass-story','A blue bird and an aeroplane are hiding in the glass. Can we find them in the pictures?'],
  [2007,'walk','arcade','Look along the path beside the shops. What might keep the rain off?'],
  [2015,'well','upper-light','The hall had small, high windows. What difference would bigger windows make?'],
  [2016,'well','south-light','Look at the tall windows below the pointed roof. How many can you see?'],
  [2027,'well','two-bends','Can you spot a tiny window in a roof on the bend? Now find two cottages with shutters further along the road.']
 ],
 library:[
  [1820,'library-site','enclosure','There was no library here yet. Imagine a quiet spot to read.'],
  [1959,'library-site','branch','There were plans for books in an old stable elsewhere. What was on this spot?'],
  [1966,'library-site','headley-garages','Spot the line of little garages behind a shop. How many cars could fit here?'],
  [1974,'library-site','posts','Look south of Headley Road. Is there a space big enough for a library?'],
  [1984,'library-words','library-decision','The council said yes to a new library. A plan is a clue to what might come next.'],
  [1986,'library-words','library-move','The library moved here in May. Can you spot the little courtyard in its middle?'],
  [2009,'library-site','headley-cleared','A shop and garages have gone. Look for the space beside the car park.'],
  [2011,'library-site','headley-supermarket','Look up from the shop. What might be above it?'],
  [2019,'library-site','library-glass','Look at the big windows. Can you match this spot to the older maps?'],
  [2021,'library-site','library-pool','Look behind the library. A shape on the 1974 map is still here. Can you spot the old pool?'],
  [2022,'library-words','heat','Look down on the roof. Can you see where the sunshine lands?'],
  [2023,'library-words','parade-record','Walk between two shops. Which building has a brown roof?'],
  [2025,'library-words','tiles','People come to the library to do lots of things. What would you like to do here?'],
  [2026,'library-words','parade-work','Can you spot the poles and planks above the shops? Look at the photograph from 2026.']
 ],
 oakwood:[
  [1820,'oak','enclosure','Look at this patch of land. What would make it a good place to play?'],
  [1919,'oak','memorial','People bought this land for a memorial ground. Look for an open space.'],
  [1932,'oak','play-rectangles','People played tennis here. Can you trace two rectangles meeting at a corner?'],
  [1956,'oak','hall','Coronation Hall opened. Find the building near the edge of the park.'],
  [1964,'oak','park-opening','Woodford Park opened. Which paths would you take to get to the hall?'],
  [2002,'oak','community-building','The council agreed to a new building with a café and a place for shows.'],
  [2004,'oak','oakwood','A new centre joined the older hall in the park. Look from one roof to the other.'],
  [2011,'oak','skate','Can you see the steps in the new skate park? Find the ramp shaped like a wave.'],
  [2014,'oak','memorial-stone','The ground was a place to remember for many years. Now a stone stands by the road.'],
  [2016,'oak','theatre','The theatre inside the centre got a new name. Can you find the way in?'],
  [2018,'oak','gate-panels','Count the boards behind the stone. They tell us about people who lived here long ago.'],
  [2022,'oak','tower','Look behind the centre for a new play area. Find a green tube that twists round.'],
  [2025,'oak','shelter-open','A new cover was added above the café tables by December. Look at a picture from May.']
 ]
};
export {accounts};
export function story(placeId,year,pair){
  if(placeId==='bridge'&&pair==='arch'&&year>=1849)return {
    since:1849,pair,id:year>=2022?'warning-triangles':year>=1974?'lost-road':year>=1959?'tiny-post':year>=1871?'under-woodley':'train',
    text:year>=2017?'Count the triangles. Find the black and yellow stripes. Why might a tall bus need another way round?':
      year>=1974?'Follow the little road. Can you go under the trains and the cars?':
      year>=1959?'New Road stops by the railway. Look for the little building across the road. Can you spot it in 1974?':
      'Look for the curved gap under the railway. Which way could a cart go?'};
  if(placeId==='bridge'&&pair==='tables'&&year!==2007)return {
    since:1820,pair,id:year>=2019?'inn-drawings':year>=2016?'george-view':year>=1967?'listed':year>=1896?'sale':'inn',
    text:year>=2016?'Find the tall chimney and the sign at The George. Which side of the inn faces the bridge?':
      'Here is The George. Can you see how close the inn stands to the water?'};
  if(placeId==='fields'&&pair==='steps'&&year>=1995)return {
    pair,since:1995,id:'winter-steps',text:'One bridge has wooden steps. One has room for a lorry. Find the path. What hid it in the 2014 pictures?'};
  if(placeId==='fields'&&pair==='timber'&&year>=1995){
    const later=year>=2020;
    return {pair,since:later?2020:2009,id:later?'river-rails':'bridge-deck',text:later?
      'Trace the highest part of the bridge. How many posts fit between two big ones?':
      'The path leads to a wooden bridge. Can you find the highest part?'};
  }
  if(placeId==='showcase'&&pair==='platform'&&year>=1849){
    const [since,id,text]=[
      [2024,'station-train','See the yellow front. Look in the middle. What is different from 1987?'],
      [2023,'empty-spaces','A car park with two floors. How did cars get to the top?'],
      [2022,'two-storeys','The plans have changed. Can you spot a slope for cars?'],
      [2021,'station-paths','Can you walk under the rails? Look for the fence in the arch.'],
      [2014,'platform-bumps','Look for a strip of bumps. What might you feel through your shoes?'],
      [2011,'station-line','There is a yellow line here now. Can you see a white one too?'],
      [1993,'station','A different train. Can you spot the door at the end?'],
      [1987,'platform-picture','A train has come from Redhill. How many windows are on its front?'],
      [1986,'station','Follow the stairs. What holds up the platforms?'],
      [1871,'farm-arch','Follow the path under the railway. It once led to a farm.'],
      [1849,'train','A new railway. Did the station come at the same time?']
    ].find(a=>year>=a[0]);
    return {pair,since,id,text};
  }
  if(placeId==='showcase'&&pair==='nursery'&&year>=1991){
    const [since,id,text]=[
      [2025,'long-shop','One little gable is now part of a bigger shop. Look for the new dark walls by the drive.'],
      [2024,'display-sheds','Look for small wooden sheds lined up by the drive. Can you spot a greenhouse too?'],
      [2021,'pet-letters','The shop front is darker now. What colour are the letters under its pale roof?'],
      [2020,'car-park-grass','Part of the grass has a hard top. What might come and park here?'],
      [2012,'office-dormers','The white house was once an office too. Count the little windows in its roof.'],
      [2009,'summer-parking','Follow the cars to the shop. How was this place different two summers ago?'],
      [2008,'play-tower','In the picture there is a little tower beside a low fence. Who might use it?'],
      [2007,'high-water','A photograph from July shows water here. Look for the tall sign. What can you see twice?'],
      [2000,'plant-house','An inspector saw a greenhouse, plants and a shop. Can you find a long low roof?'],
      [1991,'existing-nursery','This nursery grew plants. Which roof could let the sunlight in?']
    ].find(([start])=>year>=start);
    return {since,id,text,pair};
  }
  if(placeId==='showcase'&&pair==='five-guys'&&year>=1996)return {
    since:1996,pair,id:year>=2026?'drive-opens':year===2025?'restaurant-shell':year===2024?'drive-consent':
      year>=2022?'restaurant-consent':year>=2017?'parking-survey':'gala',
    text:year>=2026?'Five Guys opened here in January 2026. Can you follow a car from the red bar to the window?':
      year===2025?'Look at the red signs. They were in place in December. The first customers still had to wait.':
      year>=2022?'There was a plan for a restaurant. Look for a space big enough to fit it.':
      'Find the long rows of spaces for cars. What could you put here instead?'};
  if(placeId==='showcase'&&pair==='cinema'&&year>=1996)return {
    since:1996,pair,id:year>=2025?'screen-wall':year>=2023?'new-canopy':year>=2015?'new-letters':
      year>=2002?'two-consent':year>=1999?'first-letters':'gala',
    text:year>=2015?'Find the purple strip above the doors. Look up. Can you see a triangle made of glass?':
      year>=2002?'The cinema grew. Follow the long glass roof. Look for the high walls on both sides.':
      'The cinema opened on a Friday. Look for red letters above the doors. Which shape can you see higher up?'};
  if(placeId==='showcase'&&pair==='ramps')return {since:1849,pair,id:year>=1974?'roads':year>=1965?'new-road-survives':'new-road',
    text:year>=1974?'Follow the railway. Where does the new road go over it?':'Look for the row of houses beside the railway. Could you see them from the train?'};
  if(placeId==='school'&&pair==='courts'&&year>=2026)return {since:2026,pair,id:'roof',text:'Today, younger children learn here. Look for parts of the school that have stayed the same.'};
  if(placeId==='showcase'&&pair==='arrows')return {since:2007,pair,id:'flood',text:'In July 2007 a photographer looked under a road. Can you spot the reflection?'};

  let line=accounts[placeId][0];
  for(const entry of accounts[placeId])if(entry[0]<=year)line=entry;
  return {since:line[0],pair:line[1],id:line[2],text:line[3]};
}
export function nearestPanel(item,year){
  const [a,b]=item.panels;
  const gap=p=>Math.abs(year-(Number(p.label.match(/\d{4}/)?.[0])||year));
  return gap(a)<=gap(b)?a:b;
}
export const displayYear=p=>p.model_year??Number(p.label.match(/\d{4}/)?.[0]);
export const pad=n=>(''+n).padStart(2,'0');
export const choices=placeId=>evidence.filter(item=>item.place===placeId);
export const interpolate=year=>year===1959||year===2007;
export const floodPlaces=['bridge','fields','showcase'];
export const autoWeather=(id,year)=>year===2007&&floodPlaces.includes(id)?'flood':'normal';

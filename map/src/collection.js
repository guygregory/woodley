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
  companions:[575,469,119,26,34,1959,2014],
  fields:[1226,247,966,-26,51,2007,1959],
  showcase:[765,-619,327,344,52,2027,1974],
  precinct:[139,1198,266,11,46,2025,1959],
  crockhamwell:[116,869,544,20,53,1932,1974],
  library:[253,1218,148,24,41,2019,1974],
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
  crossings:[611,-383,477,23,43,1974,1959],
  tea:[619,-603,373,26,48,1939,1974],
  tables:[549,-436,54,22,46,2007,2016],telephone:cameras.companions,meadow:cameras.fields,
  'pit-or-pond':[1041,221,401,9,51,1959,1967],
  ramps:[907,-342,806,21,52,1974,1959],
  arrows:[787,-318,311,24,25,2007,2015],
  'five-guys':[705,-551,86,326,51,2027,2017],
  cinema:[695,-449,47,343,17,1996,2027],
  circle:[765,-619,342,344,52,1974,1959],
  shops:[139,1189,345,19,53,1974,1959],
  clock:[137,1174,106,21,33,2022,1966],
  well:cameras.crockhamwell,walk:[134,1180,190,11,37,2007,1959],
  'library-site':[253,1224,266,12,54,1974,2019],
  'library-words':cameras.library,oak:cameras.oakwood
};
export const extraViews=[
 ['road','The old gravel pit','pit'],['road','The tank and the windpump','pit',[720,37,143,331,29,1932,1959]],
 ['school','The yard at Lane’s Farm','appears',[632,878,126,50,37,1932,1959]],['road','Two trees on the plan','trees'],
 ['school','Opening morning','first-day'],['school','The changing campus','older'],
 ['school','Rivermead at play','playground'],
 ['school','Six tyres and a zigzag','playground',[769,735,29,11,26,2027,1967]],
 ['school','Look up from the field','playground',[785,750,78,2,19,2027,1967]],
 ['bridge','The George from the road','tables',[537,-446,36,282,18,2016,1959]],
 ['bridge','The George from the river','tables',[543,-437,50,73,34,2019,1959]],
 ['bridge','The flooded garden at The George','tables',[552,-434,28,23,34,2007,2019]],
 ['bridge','Tea by the river','tea'],
 ['bridge','Count the changing rooms','tea',[616,-667,77,281,24,1942,1932]],
 ['fields','The Moor in June','pit-or-pond'],
 ['showcase','The lost row on New Road','ramps',[320,-250,410,14,49,1965,1974]],
 ['showcase','The railway station','ramps',[1089,-525,247,16,34,1986,1974]],
 ['showcase','Showcase site in 1974','circle'],
 ['showcase','From the cinema to the circle','circle',[720,-552,377,343,67,2027,1974]],
 ['showcase','Five Guys and the drive-through','five-guys'],
 ['showcase','At the entrance steps','five-guys',[698,-551,46,149,22,2027,2017]],
 ['showcase','The two order lanes','five-guys',[713,-555,61,94,26,2027,2017]],
 ['showcase','The red pole and the windows','five-guys',[695,-556,50,322,21,2027,2017]],
 ['showcase','The car park before Five Guys','five-guys',[705,-551,86,326,51,2017,2027]],
 ['showcase','Across the circle','circle',[764,-619,175,9,54,2027,1974]],
 ['showcase','The staggered crossings','circle',[699,-596,77,322,29,2027,1974]],
 ['showcase','Opening night','cinema'],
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
  [2003,'older','sharing','Rivermead and Addington shared a field. Children from the two schools visited each other.'],
  [2009,'older','neighbours-move','Addington moved away. Rivermead stayed on Loddon Bridge Road.'],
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
  [1974,'trees','roads','Follow the street from end to end. Which tiny marks did the map maker leave us?'],
  [1997,'gap','street-register','People kept changing their homes. Can you match today’s street to the old one?'],
  [2013,'trees','step','A line of houses steps back from its neighbours. Look carefully at the old street plan.'],
  [2025,'name','bus','A bus loop links the junctions. Follow the road and hunt for its name on two old maps.']
 ],
 bridge:[
  [1820,'tables','inn','The George stood beside the river. Which way would you go to cross the water?'],
  [1847,'tables','market','People came to The George for a cattle market on Mondays. What might you hear?'],
  [1849,'crossings','train','A railway now crossed the river too. Imagine the sound of a steam train.'],
  [1896,'tables','sale','The George was up for sale. A meadow by the water was for sale too.'],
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
  [2014,'telephone','corner-photo','Follow the junction past the pub. Can you match the road to the photograph?']
 ],
 fields:[
  [1820,'pit-or-pond','enclosure','Water winds through these meadows. Imagine a bird looking for a place to land.'],
  [1947,'pit-or-pond','teal','People saw little ducks called teal at The Moor. Look for water between the fields.'],
  [1959,'pit-or-pond','birds','Bird watchers came here in June and November. Did they see the same thing?'],
  [1967,'pit-or-pond','moor','An old map shows pits in the valley. Which parts look wet?'],
  [1979,'pit-or-pond','park','Dinton Pastures opened to visitors. Some of its lakes began as holes dug for gravel.'],
  [1987,'meadow','redwood','Look for Redwood Lake. People remember it forming in the 1980s.'],
  [1995,'meadow','grazing','Find The Bader Way. Look for low ground on both sides of the road.'],
  [2007,'meadow','flood','A photographer came to the fields in July. What happened beside the road?'],
  [2008,'meadow','ordinary-water','Can you follow a path across the grass? Look for the river near The Bader Way.']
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
  [1948,'shops','church','A church stood opposite the inn. There were no long rows of shops yet.'],
  [1959,'shops','lodge','Look for the church and the inn near Headley Road. What might replace them?'],
  [1965,'shops','precinct-first','A row of shops appeared on one side. What stood across the road?'],
  [1967,'shops','demolition','The old church was taken down. Look for space opposite the shops.'],
  [1971,'clock','clock','The shopping centre was given a clock. Where would you put it?'],
  [1974,'shops','posts','Follow the route between the shops. Can you find the rows on the map?'],
  [2007,'clock','arcade','Look for the path under a roof beside the shops. Can you spot the clock?'],
  [2022,'clock','stalls','It is market day. Look along the rows of shops for the stripy stalls.']
 ],
 crockhamwell:[
  [1820,'well','cart-route','People walked here with animals and carts. Try tracing the old lane.'],
  [1871,'well','six-inch','Look for a bend in the old lane. A map calls this place Crockham Well.'],
  [1932,'well','recreation-map','Cottages stood along the road. Follow the curve towards the shops.'],
  [1937,'well','wells','Some cottages shared a well for water. Where does your water come from?'],
  [1958,'well','reconstruct','There were plans to rebuild part of the road. Can you still find the bend?'],
  [1965,'walk','precinct-first','People wanted to move the traffic away from the shops. How could they do it?'],
  [1974,'walk','posts','Follow the street towards the shops. Look for a place where people could walk.'],
  [2007,'walk','arcade','Look along the path beside the shops. What might keep the rain off?']
 ],
 library:[
  [1820,'library-site','enclosure','There was no library here yet. Imagine a quiet spot to read.'],
  [1959,'library-site','branch','There were plans for books in an old stable elsewhere. What was on this spot?'],
  [1974,'library-site','posts','Look south of Headley Road. Is there a space big enough for a library?'],
  [1984,'library-words','library-decision','The council said yes to a new library. A plan is a clue to what might come next.'],
  [1987,'library-words','library-decision','A new library was planned here. We are still looking for its exact opening date.'],
  [2019,'library-site','library-glass','Look at the big windows. Can you match this spot to the older maps?'],
  [2025,'library-words','tiles','People come to the library to do lots of things. What would you like to do here?']
 ],
 oakwood:[
  [1820,'oak','enclosure','Look at this patch of land. What would make it a good place to play?'],
  [1919,'oak','memorial','People bought this land for a memorial ground. Look for an open space.'],
  [1932,'oak','recreation-map','People played tennis here. Look for a long rectangle in the park.'],
  [1956,'oak','hall','Coronation Hall opened. Find the building near the edge of the park.'],
  [1964,'oak','park-opening','Woodford Park opened. Which paths would you take to get to the hall?'],
  [2002,'oak','community-building','The council agreed to a new building with a café and a place for shows.'],
  [2004,'oak','oakwood','A new centre joined the older hall in the park. Look from one roof to the other.'],
  [2016,'oak','theatre','The theatre inside the centre got a new name. Can you find the way in?'],
  [2025,'oak','shelter-open','A new cover was added above the café tables by December. Look at a picture from May.']
 ]
};
export {accounts};
export function story(placeId,year,pair){
  if(placeId==='bridge'&&pair==='tables'&&year!==2007)return {
    since:1820,pair,id:year>=2019?'inn-drawings':year>=2016?'george-view':year>=1967?'listed':year>=1896?'sale':'inn',
    text:year>=2016?'Find the tall chimney and the sign at The George. Which side of the inn faces the bridge?':
      'Here is The George. Can you see how close the inn stands to the water?'};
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

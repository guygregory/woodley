// Adjust the modern base to successive survey observations. The positions
// below are hand readings of the registered OS extracts (map/surveys/README).
// UK National Grid in metres after subtracting 476000 E, 172000 N.
// Cuts between observations are modelling choices, not construction dates.

import {replaced} from './estate.js';
import {nurseryWays} from './nursery.js';
import {routeChanged} from './crossings.js';

export function earlierWay(year,i,p,k,w,line){
  if(nurseryWays.has(i))return true;
  if(i>=705826178&&i<=705826182)return true; // V26–36. Rebuilt forecourt lanes.
  if(routeChanged(year,i))return true;
  if(year<1938&&i===1033061298){
    line('main',year<1918?5.35:6.64,year<1918?[532.3,-464.8,519,-454.3,498,-438]:[531,-462.2,520,-453,498,-438]);
    return true;
  }
  if([420090972,36973148,809645268,809645267].includes(i))return true; // Memorial Ground
  if(year<2004&&[104111579,423947006,420090971,420090973,420090974].includes(i))return true;
  if(year<1974&&i===870450059)return true;
  if(i===36973145){
    line(k,w,p.slice(0,year>=1974?-2:-6),0,i);
    return true;
  }
  // M10, M13, K04 and K05. The shared driveway passes through the arch.
  if(i>=766173907&&i<=766173909)return true;
  // The short eastern branch and the service lane between the garages
  // already exist on M12. Reuse their surveyed alignment at later dates.
  if(i===31671360||i===119667453)return true;
  if(i===31671359){
    line(k,w,[767.8,112,778.93,115.63,785.67,117.62,790,121.14,793.4,115.88],0,i);
    return true;
  }
  if((i===31671782||i===31671783)&&year<1997)return true;
  if(i===31671784&&year<2002)return true;
  if(year<1974){
    // M09 / M12. The present estate closes did not cross the works or
    // the oval. The short eastern spur between the garages is already visible.
    if(i===31671357&&p[1]>0){
      line(k,w,[770.6,9.7,775.3,54.9,778.3,77,776.4,91.5,777.4,94,781.1,98,787.5,109.7,790,115,790,121.14],0,i);
      return true;
    }
    // M09 / M12 show open plot ends at the post office. Letts Green
    // first appears in this reconstruction at the later estate stage.
    if([3032710,8126213].includes(i))return true;
  }
  return false;
}

export function earlierHome(x,y,year){
  if(Math.hypot(x-492.4,y+489)<.6||Math.hypot(x-460.1,y+480.1)<.6||
     Math.hypot(x-470.2,y+454.6)<.6)return false;
  if(year<1997&&Math.hypot(x-170.5,y-1422.1)<.8)return false; // builder’s yard on M19–21
  // The rear office wing of Oakwood was classified as a house.
  if(Math.hypot(x-215.2,y-1382)<.8)return false;
  if(replaced(x,y))return false;
  if(Math.hypot(x-109.1,y-879.7)<.7||Math.hypot(x-110.8,y-885.6)<.7||
     Math.hypot(x-322.1,y-672.1)<.7||Math.hypot(x-314.4,y-678.6)<.7)return false;
  if(Math.hypot(x-149.7,y-841.7)<.8)return false;
  // M28–31. Avoid the modern bungalow outline on the approach through
  // woodland, and keep the two older houses on the corner separate.
  if(year<1967&&x> -480&&x<263&&y>=500&&y<842-.232*Math.max(x,0))return false;
  if(x>275&&x<310&&y>676&&y<706&&year<2007)return false;
  if(year<1932&&x>327&&x<378&&y>625&&y<708)return false;
  if(year<2007&&((x>=69&&x<=77&&y>915&&y<949)||(x>104&&x<=113&&y>=912&&y<950)))return false;
  // The broad generalised envelopes cover the old farmhouse and the
  // whole courtyard. Replace them by the wings seen in the photographs.
  if(Math.hypot(x-628.8,y-901.9)<.8||Math.hypot(x-603.8,y-912)<.8)return false;
  if(year<1967&&Math.hypot(x-600.8,y-871.7)<.8)return false;
  if(Math.abs(x-692.6)<1&&Math.abs(y-943.5)<1)return false; // Chapel Hall
  // Triumph Close appears between the 1997 consent and 1998 records.
  // The timber yard to the east kept its high walls until the 2001 appeal.
  if(year<1997&&x>=724&&x<=782&&y>=169&&y<=228)return false;
  if(year<2002&&x>771&&x<=801&&y>150&&y<200)return false;
  if(year<2002&&x>755&&x<759&&y>169&&y<172)return false;
  if(year<1974&&year>=1967&&y>=169&&y<=222&&x>=788&&x<=855)return true;
  // M01–07 and M26–27. The later frontage estimate included whole
  // housing rows and a large modern block on the old farm fields.
  if(year<1959){
    if(year<1950&&x>356&&x<970&&y>497&&y<1067)return false;
    if(x>570&&x<929&&y> -140&&y<357)return false;
    if(year<1950&&x>645&&x<962&&y>=357&&y<=497)return false;
    if(year<1950&&x>549&&x<625&&y>466&&y<=497)return false;
  }
  if(year<1974&&x>620&&x<673&&y> -282&&y< -221)return false;
  if(year<1974&&x>479&&x<520&&y> -426&&y< -380)return false;
  if(x>552&&x<686&&y< -517&&y> -837)return false;
  // A small single outline at the sheet edge survives on M15.
  // The generic pair on OSM 82658865 would obscure the matching ridges.
  if(Math.hypot(x-735.2,y+15.1)<.45)return false;
  // Non-domestic buildings around the library use their own period models.
  if(x>194&&x<218&&y>1225&&y<1239)return false;
  if(x>219&&x<241&&y>1190&&y<1220)return false;
  if(x>614&&x<645&&y>785&&y<842&&year<1950)return false;
  if(year<1974){
    // M08, M11 and M12. Some later street plots overlie the former farm.
    if(x>=711&&x<722&&y>=-12&&y<=2)return false;
    if(year<1965&&x>=714&&x<862&&y>=-107&&y<=0){
      // The south-east sheet edge includes one partial building.
      return x>758&&x<784&&y< -99;
    }
    if(year<1967&&x>716&&x<887&&y>=0&&y<174)return false;
    if(x>710&&x<765&&y>0&&y<243)return false;
    if(x>689&&x<783&&y>12&&y<133)return false;
    if(x>730&&x<790&&y>136&&y<208)return false;
    if(x>790&&x<861&&y>142&&y<218)return false;
    if(x>695&&x<719&&y>143&&y<203)return false;
    if(x>721&&x<732&&y> -108&&y< -89&&year<1965)return false;
    // Avoid projecting the later infill west of the Good Companions
    // backwards onto the long open plots mapped on both surveys.
    if(x>500&&x<555&&y>393&&y<478)return false;
    if(x>536&&x<580&&y>360&&y<394&&year<1967)return false;
    if(x>207&&x<345&&y>1213&&y<1282)return false;
    if(x>72&&x<219&&y>1010&&y<1299)return false;
  }
  // D92 / D61. Include the two terrace ridges the generalised stock
  // misses. Keep all of the former school grounds clear of duplicate homes.
  if(x>724&&x<931&&y>754&&y<862)return false;
  if(year<1967&&x>725&&x<926&&y>590&&y<880)return false;
  return true;
}

// Additional plots from M11 and M12. Use the roof shapes and offsets in
// the modern stock only for a close spatial match at the same location.
export function observedStock(row,year){
  const [x,y]=row;
  // M23 already has the nearer pair to the west of no. 658.
  if(year>=1959&&(Math.hypot(x-441.2,y+444.7)<.6||Math.hypot(x-448.4,y+448.3)<.6))return true;
  if(year>=1974&&year<1987&&x>282&&x<360&&y>1214&&y<1231)return true;
  if(year>=1967&&year<1974&&y>=169&&y<=222&&x>=788&&x<=855)return true;
  if(year>=1974)return false;
  if(year>=1932&&((x>337&&x<346&&y>657&&y<666)||(x>349&&x<356&&y>683&&y<695)))return true;
  if(year>=1959&&x> -463&&x<54&&y<991&&y>855-.232*x&&row[6]===1967)return true;
  if(year>=1965&&x>715&&x<803&&y<0&&y> -89&&!(x>732&&x<739&&y> -24))return true;
  if(year>=1967&&x>734&&x<758&&y>0&&y<12)return true;
  if(year>=1967&&x>789&&x<805&&y>132&&y<143)return true;
  return false;
}

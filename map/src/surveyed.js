// Adjust the modern base to successive survey observations. The positions
// below are hand readings of the registered OS extracts (map/surveys/README).
// UK National Grid in metres after subtracting 476000 E, 172000 N.
// Cuts between observations are modelling choices, not construction dates.

import {routeChanged} from './crossings.js';

export function earlierWay(year,i,p,k,w,line){
  if(routeChanged(year,i))return true;
  if(year<1974){
    // M09 / M12. The present estate closes did not cross the works or
    // the oval. The short eastern spur between the garages is already visible.
    if([31671781,31671782,31671783,31671784].includes(i))return true;
    if(i===31671357&&p[1]>0){
      line(k,w,[770,9,773,49,776,75,775,84,772,93,769,101,775,114,782,126,788,133,795,130,802,129,813,132],0,i);
      line('service',4.2,[811,132,820,128,832,123]);
      return true;
    }
    // M09 / M12 show open plot ends at the post office. Letts Green
    // first appears in this reconstruction at the later estate stage.
    if([3032710,8126213].includes(i))return true;
  }
  return false;
}

export function earlierHome(x,y,year){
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
  if(year<1995&&x>552&&x<707&&y< -517&&y> -718)return false;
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
  if(year<2012&&x>833&&x<899&&y>774&&y<841)return false;
  if(year<1967&&x>725&&x<926&&y>590&&y<880)return false;
  return true;
}

// Additional plots from M11 and M12. Use the roof shapes and offsets in
// the modern stock only for a close spatial match at the same location.
export function observedStock(row,year){
  const [x,y]=row;
  if(year>=1974&&year<1987&&x>282&&x<360&&y>1214&&y<1231)return true;
  if(year>=1974)return false;
  if(year>=1965&&x>715&&x<803&&y<0&&y> -89&&!(x>732&&x<739&&y> -24))return true;
  if(year>=1967&&x>734&&x<758&&y>0&&y<12)return true;
  if(year>=1967&&x>789&&x<805&&y>132&&y<143)return true;
  return false;
}

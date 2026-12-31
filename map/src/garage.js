// 658–660 Wokingham Road. The east end of the 1959 garage lies over
// the sheet edge between M23 and M08. The similarly numbered tea garden
// is across the river in Reading Road.
const yaw=146*Math.PI/180, c=Math.cos(yaw),s=Math.sin(yaw);
const where=(x,y)=>[471+c*x-s*y,-458+s*x+c*y];
function points(...p){
  const a=[];
  for(let j=0;j<p.length;j+=2)a.push(...where(p[j],p[j+1]));
  return a;
}
const bound=x=>Math.max(0,Math.min(1,x));
export function garageGrade(e,n,z,year){
  const x=c*(e-471)+s*(n+458),y=-s*(e-471)+c*(n+458);
  // A slight fall from the end of the houses to the pumps. Avoid a
  // false step under the projecting glass front as the east expands.
  const l=year>=1998?-55:year>=1959?-40:-8;
  const d=year>=1998?37:year>=1965?34:year>=1959?21:18;
  const w=bound((x-l)/4)*bound((25-x)/4)*bound((y+23)/5)*bound((d-y)/4);
  const face=5.736+.0175*Math.max(x,0);
  return z+(face-z)*w;
}

export function garage(year,{area:A,line:L,prop:P,boundary}){
  if(year<1939)return;
  const lane=(width,...p)=>L('service',width,points(...p));
  const car=(x,y,angle,col)=>P('Car',...where(x,y),yaw+angle*Math.PI/180,.982,null,col);
  if(year<1998){
    const west=year>=1974?23:year>=1965?21.83:21.21;
    const east=year>=1959?-38.2:-4.18;
    const rear=year>=1965?31.4:17.32;
    A('yard',points(west,-18,west,rear,east,rear,east,-18,-14,-22,7,-20));
    A('pave',points(-6.86,-26.94,17.43,-24.9,18.26,-18,10,-14,-6.76,-19));
    lane(4.48,17,-29,16,-16,10,-12);
    lane(4.741,-3.19,-31,-6.13,-17.14,-1,-19.32,11,-17.8);
    if(year>=1959){
      lane(4.81,-6.13,-17.14,-28.34,-16.94,-37,-31);
      car(-19.1,-12.218,161,'#97866b');
      car(-31.11,-13.162,56,'#535e61');
    }
    if(year<1974)car(6.797,-12.658,-103,'#405153');
    else car(4.739,-13.572,-86,'#405153');
    if(year>=1974)car(-2.521,-13.438,-90,'#a55037');
    boundary(points(west,-6.54,west,rear+.9,east,rear+.9),1.441,'Hedge',.016);
    return;
  }
  A('yard',points(22,-16,15.6,37.2,-14,38.2,-62.1,36.7,-56.3,6.9,-49.7,-23.1,-15.5,-19.8,6,-18.8));
  lane(5.52,21.3,-29,20,-21.5,17,-11.87);
  lane(4.937,19,-14,2.46,-17,-15.23,-19.3,-14.741,-30);
  lane(4.837,-15.4,-19.94,-18.44,31.41,-41,34.11);
  lane(4.954,-16,-16.1,-40.46,-18.411,-48.54,-32.73);
  boundary(points(24,-8,16.8,38.15,-14.43,39.7,-62.11,37.68),1.788,'Hedge',0);
  boundary(points(-43.77,-22.1,-22.182,-20.923),.789,'Hedge',0);
  // In the local frame of the canopy. Keep the cars beside the islands
  // even where the road and the roof do not share the same angle.
  const angle=7.6*Math.PI/180,cs=Math.cos(angle),sn=Math.sin(angle);
  function fill(x,y,a,colour){car(2.561+cs*x-sn*y,-2.376+sn*x+cs*y,7.6+a,colour)}
  fill(-6.378,-4.71,90,'#878882');
  fill(2.713,4.641,90,'#894934');
  fill(11.921,-4.903,-90,'#484e5a');
  car(-2.75,13.33,-82,'#dad5c8');
  if(year<2010||year>=2015){
    car(-27.591,28.42,0,'#52463e');
    car(-27.186,26.021,0,'#787b7f');
  }
  if(year<2010){
    for(let i=0;i<5;i++)car(-25.702-i*3.55,-14.243,109,['#82644a','#c4bdb1','#8a3b2a','#414959','#9a7a53'][i]);
  }
  if(year>=2015&&year<2026){
    for(const i of [0,1,2,3,5,8,9,12]){
      P('Motorcycle',...where(-37.413+i*1.362,-10.17+.234*Math.sin(i*5)),yaw+(i===9?1.08:1.263),i%2?.973:1);
    }
    car(-43.419,-3.94,90,'#6e7772');
  }
}

// V36 sheet 10 gives the pattern. The width and line spacing are
// estimates, with the yellow cross-hatching cut off at the kerb.
export function junctionBox(ctx,outline,local){
  local(ctx,498,-438,-.544);
  const w=8.44,d=3.811,p=[-w,-d,w,-d,w,d,-w,d,-w,-d];
  ctx.beginPath();
  ctx.rect(-w,-d,w*2,d*2);
  ctx.clip();
  for(let j=-6;j<=6;j++){
    const x=j*2.688;
    for(const dir of [-1,1])outline(ctx,[x+dir*4,-4,x-dir*4,4],.129,'#d2ac4a');
  }
  outline(ctx,p,.36,'#d2ac4a');
  ctx.restore();
}

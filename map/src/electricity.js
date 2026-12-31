// Centres in the local National Grid, rotation of the cross-arm and an
// approximate tip height above ground. A single point in a composite
// laser survey can land on the arm, a wire or the ground underneath.
const waterMeadows=[
  [1532.2,-511.1,24.7,29],[1418.1,-262.1,25,40.6],
  [1311.4,-44,25,36.3],[1210.6,179.9,17.91,30.8],[1167.3,396,11.33,28.48]
];
// V16 and M18. One tower immediately beyond the track, confirmed by
// the upper returns and M22 today. Do not carry the old easterly span
// into the modern view. The terminal compound is still by the railway.
const rail=[1253,-601.2,-55.22,29.33];
const southOld=[
  [254.25,-912.05,-87.6,28],[541.59,-864.87,-80.93,28],
  [842.83,-819.84,-81.0,28],[1140.87,-772.55,-57.7,28],
  rail,[1533.93,-538.74,-77.97,28],[1795.53,-482.78,-77.9,28]
];
// The intermediate M22 node at the road is collinear with the two
// towers. No elevated cluster there in either EA raster. Leave it out.
const southNew=[[1012.5,-957.4,-33.76,29.6],[1126.3,-781.4,-34.26,29],rail];
export function linesOfTowers(year){
  const lines=[];
  if(year>=1950)lines.push(year<1974?southOld:southNew);
  if(year>=1967)lines.push(waterMeadows);
  return lines;
}

export function brushesTower(tree,lines){
  const {x,y,r,h}=tree;
  if(y>414||x<110||x>1814||y< -978||h<1.85)return false;
  const d=4.35+Math.min(6.65,r*.93);
  for(const line of lines)for(const [e,n] of line){
    if(Math.abs(x-e)<d&&Math.abs(y-n)<d&&(x-e)**2+(y-n)**2<d*d)return true;
  }
  return false;
}

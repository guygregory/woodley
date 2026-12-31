// Small stroke icons use currentColor so contrast follows the labelled control.
const parts={
  camera:'M3 6.5h4l1.5-3h7l1.5 3h4a1 1 0 0 1 1 1v12a1 1 0 0 1-1 1H3a1 1 0 0 1-1-1v-12a1 1 0 0 1 1-1ZM16.5 13a4.5 4.5 0 1 0-9 0 4.5 4.5 0 1 0 9 0M19 9.5h.1',
  book:'M12 6C9 4 6 3 2 4v15q5-1.5 10 1 5-2.5 10-1V4q-6-1-10 2Zm0 0v14',
  map:'m2 5 6-2 8 3 6-2v15l-6 2-8-3-6 2zm6-2v15m8 3V6',
  pin:'M20 10c0 5.5-8 12-8 12s-8-6.5-8-12a8 8 0 1 1 16 0ZM15 10a3 3 0 1 0-6 0 3 3 0 1 0 6 0',
  save:'M5 5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v16l-7-4.5L5 21z',
  addSave:'M5 5a2 2 0 0 1 2-2h10a2 2 0 0 1 2 2v16l-7-4.5L5 21zM9 9h6m-3-3v6',
  share:'M14.2 7.2 9.8 10m0 4 4.4 2.8M16 5.5a3 3 0 1 1 6 0 3 3 0 1 1-6 0m0 13a3 3 0 1 0 6 0 3 3 0 1 0-6 0M3 12a3 3 0 1 0 6 0 3 3 0 1 0-6 0M9 10.5l7-4M9 13.5l7 4',
  copy:'M9 9h12v12H9zM5 15H3V3h12v2',
  help:'M22 12a10 10 0 1 1-20 0 10 10 0 1 1 20 0M9 9a3 3 0 1 1 5 2.2L12 13v1m0 3h.01',
  clock:'M22 12a10 10 0 1 1-20 0 10 10 0 1 1 20 0M12 6v6l4 2',
  info:'M22 12a10 10 0 1 1-20 0 10 10 0 1 1 20 0M11 11h1v6m-1 0h2m-1-10h.01',
  left:'m14.5 6-6 6 6 6',right:'m9.5 6 6 6-6 6',up:'m6 15 6-6 6 6',down:'m6 9 6 6 6-6',
  back:'M21 12H3m7 7-7-7 7-7',go:'M3 12h18m-7 7 7-7-7-7',
  play:'M6 4q0-2 2-1l13 8q1.5 1 0 2L8 21q-2 1-2-1Z',pause:'M6 4h4v16H6zm8 0h4v16h-4z',
  close:'m5 5 14 14M5 19 19 5',plus:'M5 12h14m-7-7v14',minus:'M5 12h14',
  max:'M3 9V3h6M3 15v6h6M15 3h6v6m-6 12h6v-6',
  min:'M3 9h6V3M3 15h6v6M15 3v6h6m-6 12v-6h6',
  zoom:'M17 10a7 7 0 1 1-14 0 7 7 0 0 1 14 0m-2 5 6 6M7 10h6m-3-3v6',
  picture:'M5 3h14a2 2 0 0 1 2 2v14a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2m5 5a1.5 1.5 0 1 0-3 0 1.5 1.5 0 1 0 3 0m11 6-5-5-7 8-3-3-3 3',
  compare:'M9 4H5a2 2 0 0 0-2 2v12q0 2 2 2h4M15 4h4q2 0 2 2v12q0 2-2 2h-4M12 2v20M6 12h3m6 0h3M7 10l-2 2 2 2m10-4 2 2-2 2',
  grip:'M8 7l-5 5 5 5m8-10 5 5-5 5',
  layers:'m2 7 10-5 10 5-10 5zm0 5 10 5 10-5M2 17l10 5 10-5',
  target:'M20 12a8 8 0 1 1-16 0 8 8 0 1 1 16 0M12 2v4m0 12v4M2 12h4m12 0h4M14 12a2 2 0 1 1-4 0 2 2 0 1 1 4 0',
  cube:'m12 2 9 5v10l-9 5-9-5V7zm0 10 9-5m-9 5L3 7m9 5v10',
  repeat:'M3 3v6h6M3.5 9A9 9 0 1 1 3 15',
  link:'M14 3h7v7m0-7L10 14m8-1v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6',
  trash:'M3 6h18M9 6V3h6v3M5 6l1 15h12l1-15m-9 4v7m4-7v7',
  download:'M12 3v12m-5-5 5 5 5-5M3 15v5h18v-5',
  search:'M17 10a7 7 0 1 1-14 0 7 7 0 1 1 14 0m-2 5 6 6',
  flag:'M5 21V4q4-3 8 0t8 0v10q-4 3-8 0t-8 0',
  chat:'M12 20a10 9 0 1 0-7-2.6L4 22l5.3-2.3Q11 20 12 20ZM8 11h.1M12 11h.1M16 11h.1',
  light:'M8 15C8 12 5 13 5 8a7 7 0 1 1 14 0c0 5-3 4-3 7zm1 4h6m-5 3h4',
  trail:'M7 6a2.5 2.5 0 1 1-5 0 2.5 2.5 0 1 1 5 0M22 18a2.5 2.5 0 1 1-5 0 2.5 2.5 0 1 1 5 0M7 6h10a3 3 0 1 1 0 6H7a3 3 0 1 0 0 6h10',
  check:'m4 12 5 5 11-11',enter:'m10 8 4 4-4 4M3 12h11M15 4h5v16h-5',
  measure:'M3 15 15 3l6 6-12 12zm9-9 3 3m-6 0 2 2m-5 1 3 3',
  eye:'M2 12q10-16 20 0-10 16-20 0M15 12a3 3 0 1 0-6 0 3 3 0 1 0 6 0',
  turn:'M9 18C3 17-1 12 5 9m11 0q11 5 0 9M6 15l3 3-4 2M12 4v9m-3-6 3-3 3 3',
  list:'M3 5h.1M3 12h.1M3 19h.1M7 5h14M7 12h14M7 19h14',
  file:'M6 2h8l5 5v15H5V2zm8 0v6h5M9 12h6m-6 4h4',
  lock:'M5 10h14v11H5zM8 10V6a4 4 0 0 1 8 0v4m-4 4v3',
  cloud:'M19 16A4 4 0 0 0 18 8a6 6 0 0 0-12-1 4.5 4.5 0 0 0-1 9m3-2-2 6m7-6-2 6m7-6-2 6'
};
export function icon(key,size=20){
  const d=parts[key];
  if(!d)return '';
  return '<svg class="icon i-'+key+'" aria-hidden="true" width="'+size+'" height="'+size+'" viewBox="0 0 24 24" fill="'+(['play','pause'].includes(key)?'currentColor':'none')+'" stroke="currentColor" stroke-width="1.85" stroke-linecap="round" stroke-linejoin="round"><path d="'+d+'"/></svg>';
}

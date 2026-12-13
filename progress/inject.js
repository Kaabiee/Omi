// Saneador + inyector de datos de diseño en index.html (single-file).
const fs = require('fs');
const d = JSON.parse(fs.readFileSync(__dirname + '/design.json', 'utf8'));
let changes = [];

function gapCols(level){ const s=new Set(); for (const g of (level.gaps||[])){ for (let c=g.x;c<g.x+(g.w||1);c++) s.add(c); } return s; }
function nearestSolidCol(x, gaps, w){
  for (let r=1;r<w;r++){ if (x-r>=1 && !gaps.has(x-r)) return x-r; if (x+r<=w-2 && !gaps.has(x+r)) return x+r; }
  return clamp(x,1,w-2);
}
const clamp=(v,a,b)=> v<a?a:(v>b?b:v);

// --- Niveles ---
const levels = (d.levels||[]).map(L=>{
  const w = L.w||54;
  // normalizar coins/hearts a [x,y]
  const norm = arr => (arr||[]).map(it => Array.isArray(it)? [it[0],it[1]] : [it.x,it.y]);
  L.coins = norm(L.coins);
  L.hearts = norm(L.hearts);
  // enemigos: c/r -> x/y ; sacar caminantes de huecos ; clamp
  const gaps = gapCols(L);
  L.enemies = (L.enemies||[]).map(e=>{
    const o = { type:e.type, x:(e.x!=null?e.x:e.c), y:(e.y!=null?e.y:e.r) };
    if (o.x==null) o.x=2; if (o.y==null) o.y=12;
    o.x = clamp(o.x, 0, w-1); o.y = clamp(o.y, 0, 13);
    if (o.type!=="fly" && gaps.has(o.x)){ const nx=nearestSolidCol(o.x,gaps,w); changes.push(`${L.id}: enemigo ${o.type} x${o.x}->${nx} (sobre hueco)`); o.x=nx; }
    return o;
  });
  // movers: clamp rango para no entrar al suelo / salir del mapa
  L.movers = (L.movers||[]).map(m=>{
    const o = Object.assign({}, m); o.axis=o.axis||"h"; o.range=o.range||4; o.speed=o.speed||0.7; o.w=o.w||3;
    if (o.axis==="v"){ const maxR = 11 - (o.y||0); if (o.range>maxR){ changes.push(`${L.id}: v-mover range ${o.range}->${Math.max(1,maxR)}`); o.range=Math.max(1,maxR); } }
    else { const maxR = (w-2) - ((o.x||0)+o.w); if (o.range>maxR){ o.range=Math.max(1,maxR); } }
    return o;
  });
  return L;
});

// --- Arte: normalizar grids a ancho uniforme; descartar invalidos ---
let art = { sprites: [] };
for (const sp of (d.art?.sprites||[])){
  if (!sp || !sp.name || !Array.isArray(sp.grid) || !sp.grid.length){ changes.push(`arte: descartado ${sp&&sp.name}`); continue; }
  let wmax=0; for (const row of sp.grid) wmax=Math.max(wmax, String(row).length);
  const grid = sp.grid.map(row=>{ row=String(row); return row.length<wmax ? row + ".".repeat(wmax-row.length) : row; });
  art.sprites.push({ name:sp.name, palette:sp.palette||{}, grid });
}

// --- Audio: filtrar sfx invalidos ---
const themes = d.audio?.themes || {};
const sfx = (d.audio?.sfx||[]).filter(s=> s && s.name && Array.isArray(s.steps) && s.steps.length);

const payload = {
  levels,
  story: { scenes: d.story?.scenes||{}, worlds: d.story?.worlds||[] },
  audio: { themes, sfx },
  art
};

const json = JSON.stringify(payload);
fs.writeFileSync(__dirname + '/design.clean.json', JSON.stringify(payload,null,1));

// --- Inyectar en index.html ---
const idxPath = __dirname + '/../index.html';
let html = fs.readFileSync(idxPath, 'utf8');
const re = /\/\*__DESIGN_START__\*\/[\s\S]*?\/\*__DESIGN_END__\*\//;
if (!re.test(html)){ console.error('NO MARKER FOUND'); process.exit(1); }
html = html.replace(re, '/*__DESIGN_START__*/ var DESIGN_DATA = ' + json + '; /*__DESIGN_END__*/');
fs.writeFileSync(idxPath, html);

console.log('Inyectado OK. Niveles:', levels.length, ' sprites:', art.sprites.length, ' temas:', Object.keys(themes).length, ' sfx:', sfx.length);
console.log('Cambios de saneo ('+changes.length+'):');
for (const c of changes) console.log('  -', c);
console.log('Tamaño JSON inyectado:', (json.length/1024).toFixed(1)+'KB');

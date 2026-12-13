# Omi v4 — Plan de implementacion consolidado (integrador)

Archivo unico objetivo: `/Users/kaby/Desktop/Omi/index.html` (1832 lineas).
6 mejoras fusionadas: **combos, coins, medals, a11y, perf, polish**.

Este plan resuelve TODAS las colisiones detectadas y entrega el orden de aplicacion
por dependencias. Cada paso lleva el ancla (snippet EXACTO que existe hoy en el
archivo) + el codigo nuevo. Aplicar EN ESTE ORDEN.

---

## RESUMEN DE DECISIONES DE FUSION (lo critico)

1. **SAVE_KEY = `omi_save_v4`** (medals lo pedia; perf proponia dejar v3 — gana v4
   porque el entregable es "save schema v4"). UN solo bump de clave.
2. **Save schema v4 FUSIONADO** — un solo `defaultSave`, un solo objeto en
   `writeSave`, un solo bloque de carga en `initBoot`. Campos: los 6 existentes +
   `levelStats` (medals) + `reduceFx` (a11y) + `perf` (perf-B) + `skin`,`ownedSkins`
   (coins/tienda).
3. **Menu OPCIONES final, N=7** (a11y y perf colisionaban, ambos querian N=6/Volver=5):
   `0 Musica · 1 Sonido · 2 Volumen · 3 Reducir efectos · 4 Pantalla completa ·
   5 Rendimiento · 6 Volver`. Un solo `const N`, un solo `change()`, un solo array
   `opts`, un solo indice de Volver (=6).
4. **Popups UNIFICADOS** — combos define `G.popups` + `spawnPopup/updatePopups/drawPopups`.
   coins NO crea su `G.coinFx`/`spawnCoinPop` (se descartan): `awardCoin` reutiliza
   `spawnPopup`. Asi hay UN solo subsistema de popups (sin `updateCoinPops`/`drawCoinPops`).
5. **`defeatEnemy`** lo reescribe SOLO combos (embudo de muertes). `awardCoin` (coins)
   y `awardCombo` (combos) son embudos distintos (monedas vs enemigos): sin choque.
6. **`completeLevel`** lo tocan coins y medals: se fusionan — `saveLevelStats(G.level)`
   como PRIMERA sentencia (medals) y se ELIMINA `G.bankCoins += G.coinsLevel;` (coins,
   porque `awardCoin` ya banca por-moneda). Orden importa: saveLevelStats lee
   G.time/G.coinsLevel/G.deathsLevel intactos.
7. **`drawWorldFrame`** lo tocan combos (drawPopups), coins (drawCoinPops→descartado) y
   a11y (gates de shake/flash). Resultado: gates a11y + `drawPopups()` (no drawCoinPops).
8. **Tienda (coins, OPCIONAL): SE INCLUYE** porque es la unica fuente de una entrada
   nueva en el MENU PRINCIPAL (no en Opciones) y el integrador debe resolver sus
   indices. `activateMain` hace string-matching, asi que el indice del item nuevo no
   importa. **NO se aplica el tinte de skin en mundo** (riesgo visual alto, cosmetico):
   la skin equipada se ve solo como "EQUIPADA" en la tienda. skin/ownedSkins SI van al save.
9. **perf parte A (culling): SIEMPRE.** **perf parte B (pre-render): SE INCLUYE** (es lo
   que aporta la fila "Rendimiento" y el campo `perf`; su fila colisiona con a11y y aqui
   se resuelve). Default `perf:"alto"` = sin pre-render, comportamiento identico.
10. **polish**: se aplican los 2 cambios de riesgo nulo/bajo (ternario de frame de caida
    y guard de stepTime). **NO se adopta `levelTime()`**: se deja `LEVEL_TIME=999`
    (ruta cero-riesgo). El guard usa `LEVEL_TIME` tal cual.
11. **Version**: `drawTitle` sube de `v3.0` a **`v4.0`** (un solo bump final; perf pedia
    v3.1 pero el bundle completo es la version v4).

---

## ORDEN DE APLICACION (por dependencias)

- **FASE 0 — Infra de SAVE v4 (fusionada)**: SAVE_KEY, defaultSave, writeSave, initBoot,
  audioSettings. (Todo lo de save junto, una sola vez, con TODOS los campos.)
- **FASE 1 — Estado G (fusionado)**: todos los campos nuevos en el literal `G`.
- **FASE 2 — Popups (combos) + helpers de texto ya existen**: `G.popups` ya quedo en
  FASE 1; aqui van `spawnPopup/updatePopups/drawPopups` y constantes de combo.
- **FASE 3 — combos**: constantes, defeatEnemy+awardCombo, reset de combo, reset de
  popups por nivel, ticks y draw.
- **FASE 4 — coins (nucleo)**: `awardCoin` (usa spawnPopup), reemplazos en
  spawnFromBlock/updatePickups, ajuste completeLevel (coordinado con medals), limpieza
  en activateMain.
- **FASE 5 — medals**: helpers, coinsTotal/deathsLevel, saveLevelStats en
  completeLevel/afterBossFlow, hurtPlayer++, render CLEAR/LEVELSELECT.
- **FASE 6 — a11y**: fila Opciones + reindex (coordinado con perf), gates de render.
- **FASE 7 — perf**: (A) culling; (B) buildTileCache, drawTiles, hooks, fila Opciones
  (coordinado con a11y).
- **FASE 8 — polish**: ternario de frame, guard de stepTime.
- **FASE 9 — coins tienda (opcional incluida)**: main menu + estado SHOP + drawShop.
- **FASE 10 — version**: v4.0.

> Nota de fusion del menu Opciones: a11y (FASE 6) y perf-B (FASE 7) editan los MISMOS
> 4 puntos del case OPTIONS y de drawOptions. Para evitar pisarse, este plan entrega en
> FASE 6 el case OPTIONS y el array `opts` **YA en su forma final con las 6 filas+Volver**
> (N=7). En FASE 7 NO se vuelve a editar el menu: solo se anaden buildTileCache/drawTiles/
> hooks de perf. (Es decir: la fila "Rendimiento" ya viene incluida desde FASE 6.)

---

## FASE 0 — SAVE v4 FUSIONADO

### 0.1 SAVE_KEY + defaultSave (linea 621-622)
**Ancla:**
```js
const SAVE_KEY = "omi_save_v3";
function defaultSave(){ return { unlocked:0, coins:0, hiScore:0, music:true, sfx:true, volume:0.7 }; }
```
**Reemplazar por:**
```js
const SAVE_KEY = "omi_save_v4";
function defaultSave(){ return { unlocked:0, coins:0, hiScore:0, music:true, sfx:true, volume:0.7,
  levelStats:{}, reduceFx:false, perf:"alto", skin:0, ownedSkins:[0] }; }
```

### 0.2 writeSave — objeto persistido (lineas 629-632)
**Ancla:**
```js
    localStorage.setItem(SAVE_KEY, JSON.stringify({
      unlocked:G.unlocked, coins:G.bankCoins, hiScore:G.hiScore,
      music:audioSettings.music, sfx:audioSettings.sfx, volume:audioSettings.volume
    }));
```
**Reemplazar por:**
```js
    localStorage.setItem(SAVE_KEY, JSON.stringify({
      unlocked:G.unlocked, coins:G.bankCoins, hiScore:G.hiScore,
      music:audioSettings.music, sfx:audioSettings.sfx, volume:audioSettings.volume,
      levelStats:G.levelStats||{},
      reduceFx:audioSettings.reduceFx,
      perf:G.perfPrerender?"max":"alto",
      skin:G.skin, ownedSkins:G.ownedSkins
    }));
```

### 0.3 audioSettings (linea 447)
**Ancla:** `const audioSettings = { music:true, sfx:true, volume:0.7 };`
**Reemplazar por:** `const audioSettings = { music:true, sfx:true, volume:0.7, reduceFx:false };`

### 0.4 initBoot — carga (lineas 1804-1805)
**Ancla:**
```js
  G.unlocked=sv.unlocked||0; G.bankCoins=sv.coins||0; G.hiScore=sv.hiScore||0;
  audioSettings.music=sv.music!==false; audioSettings.sfx=sv.sfx!==false; audioSettings.volume=(sv.volume!=null?sv.volume:0.7);
```
**Reemplazar por:**
```js
  G.unlocked=sv.unlocked||0; G.bankCoins=sv.coins||0; G.hiScore=sv.hiScore||0;
  G.levelStats=sv.levelStats||{};
  G.skin=sv.skin||0; G.ownedSkins=Array.isArray(sv.ownedSkins)?sv.ownedSkins:[0];
  G.perfPrerender=(sv.perf==="max");
  audioSettings.music=sv.music!==false; audioSettings.sfx=sv.sfx!==false; audioSettings.volume=(sv.volume!=null?sv.volume:0.7); audioSettings.reduceFx=sv.reduceFx===true;
```

---

## FASE 1 — ESTADO G FUSIONADO (lineas 694-711)

**Ancla (las 3 lineas a tocar dentro del literal G):**
```js
  state:"BOOT",
  level:0, map:null, theme:"humble",
```
```js
  movers:[], fallers:[], springs:[], checkpoints:[], particles:[],
```
```js
  treats:0, coinsLevel:0, score:0, lives:3, maxLives:5, time:LEVEL_TIME, timeAcc:0,
```
```js
  unlocked:0, bankCoins:0, hiScore:0,
```

**Edits (4 lineas):**
- `level:0, map:null, theme:"humble",`
  → `level:0, map:null, theme:"humble", _tileCache:null, perfPrerender:false,`
- `movers:[], fallers:[], springs:[], checkpoints:[], particles:[],`
  → `movers:[], fallers:[], springs:[], checkpoints:[], particles:[], popups:[],`
- `treats:0, coinsLevel:0, score:0, lives:3, maxLives:5, time:LEVEL_TIME, timeAcc:0,`
  → `treats:0, coinsLevel:0, coinsTotal:0, coinToLife:0, deathsLevel:0, score:0, lives:3, maxLives:5, time:LEVEL_TIME, timeAcc:0,`
- `unlocked:0, bankCoins:0, hiScore:0,`
  → `unlocked:0, bankCoins:0, hiScore:0, levelStats:{}, skin:0, ownedSkins:[0], shopSel:0,`

> NOTA: NO se anade `coinFx:[]` (coins) — los popups de coins reutilizan `popups` (combos).

---

## FASE 2/3 — COMBOS

### 3.1 Constantes de combo — JUSTO ANTES de `/* ===================== 11. ENEMIGOS`
**Ancla:** `/* ===================== 11. ENEMIGOS ================================== */`
**Insertar ANTES:**
```js
// Combo de pisotones: puntos por eslabon (estilo Mario). El ultimo valor se repite si la cadena sigue.
const COMBO_SCORES = [100,200,400,800,1000,2000,4000,8000];
const COMBO_1UP_AT = 8;   // al alcanzar este nivel de cadena (8.o enemigo seguido) -> 1up
const COMBO_COLORS = ["#ffffff","#cbe8ff","#9affb0","#ffe08a","#ffd34d","#ffb0e0","#ff9ac0","#ff7a7a"];
```

### 3.2 Subsistema de popups — tras `drawParticles()` (cierre ~linea 618), antes de `/* ===================== 6. GUARDADO`
**Ancla (fin de drawParticles + comentario seccion 6):**
```js
  ctx.globalAlpha = 1;
}

/* ===================== 6. GUARDADO / PROGRESO
```
**Insertar entre el `}` y el comentario:**
```js
/* ---- Popups de puntos flotantes (reutilizan el patron de particulas) ---- */
function spawnPopup(x,y,str,color){
  G.popups.push({ x, y, vy:-0.7, str:String(str), color:color||"#fff", life:46, max:46 });
}
function updatePopups(){
  for (const q of G.popups){ q.y+=q.vy; q.vy*=0.94; q.life--; }   // sube y desacelera
  G.popups = G.popups.filter(q=>q.life>0);
}
function drawPopups(){
  for (const q of G.popups){
    const a = clamp(q.life/q.max, 0, 1);
    ctx.globalAlpha = a;
    const sz = q.str==="1UP" ? 9 : 8;
    textShadow(q.str, Math.round(q.x - G.camX), Math.round(q.y - (G.camY||0)), sz, q.color, "center");
    ctx.globalAlpha = 1;
  }
  ctx.globalAlpha = 1;
}
```

### 3.3 newPlayer — campo combo (linea 785)
**Ancla:** `           landT:0, jumpAnimT:0, startX:x, startY:y, coyote:0, jumpBuf:0 };`
**Reemplazar por:** `           landT:0, jumpAnimT:0, startX:x, startY:y, coyote:0, jumpBuf:0, combo:0 };`

### 3.4 updatePlayer onGround — reset de combo (linea 905)
**Ancla:**
```js
  if (p.onGround){ p.jumps=0; p.coyote=COYOTE_TIME; if (wasAir && p.landVy>3){ pLand(p.x+p.w/2,p.y+p.h); G.shake=Math.max(G.shake,p.landVy>6?2.5:1); } p.landVy=0; }
```
**Reemplazar por:**
```js
  if (p.onGround){ p.jumps=0; p.combo=0; p.coyote=COYOTE_TIME; if (wasAir && p.landVy>3){ pLand(p.x+p.w/2,p.y+p.h); G.shake=Math.max(G.shake,p.landVy>6?2.5:1); } p.landVy=0; }
```

### 3.5 defeatEnemy + awardCombo (linea 952)
**Ancla:**
```js
function defeatEnemy(e, shiny){ e.dead=true; sfx("stomp"); pBurst(e.x+e.w/2, e.y+e.h/2, shiny?"#ffe24a":"#cdd2e0", 9, 1.5); G.score+=100; }
```
**Reemplazar por:**
```js
function defeatEnemy(e, shiny){
  e.dead=true; sfx("stomp");
  pBurst(e.x+e.w/2, e.y+e.h/2, shiny?"#ffe24a":"#cdd2e0", 9, 1.5);
  awardCombo(e);   // puntuacion por cadena + popup + posible 1up
}
// Otorga puntos segun la cadena actual del jugador, lanza el popup y, si la cadena es alta, da 1up.
function awardCombo(e){
  const p=G.player; if (!p) { G.score+=100; return; }
  const lvl = p.combo;                                   // 0 en el primer enemigo de esta cadena aerea
  const idx = Math.min(lvl, COMBO_SCORES.length-1);
  const pts = COMBO_SCORES[idx];
  G.score += pts;
  const col = COMBO_COLORS[Math.min(lvl, COMBO_COLORS.length-1)];
  const cx = e.x+e.w/2, cy = e.y - 2;
  if (lvl+1 >= COMBO_1UP_AT){
    if (G.lives < 99) { G.maxLives = Math.max(G.maxLives, G.lives+1); G.lives++; }
    sfx("oneUp");
    spawnPopup(cx, cy, "1UP", "#9aff9a");
    pBurst(cx, cy, "#9aff9a", 10, 1.6);
  } else {
    spawnPopup(cx, cy, String(pts), col);
  }
  p.combo++;
}
```
**Enganche:** los 4 call sites de defeatEnemy (l.983 slide-kill, l.986 estrella, l.993
pisoton, l.1003 estambre) NO se tocan — la firma `(e,shiny)` se mantiene. `bounce()`
(l.951) NO se toca.

### 3.6 spawnLevel — reset de popups por nivel (linea 809)
**Ancla:** `  G.movers=[]; G.fallers=[]; G.springs=[]; G.checkpoints=[]; G.particles=[];`
**Reemplazar por:** `  G.movers=[]; G.fallers=[]; G.springs=[]; G.checkpoints=[]; G.particles=[]; G.popups=[];`

### 3.7 update() — updatePopups en PLAYING y BOSS (lineas 1335, 1342, 1343)
- **PLAYING (1335):** ancla
  `      stepTime(); updatePlatforms(); updatePlayer(); updateEnemies(); updateProjectiles(); updateEnemyShots(); updatePickups(); updateParticles();`
  → anadir ` updatePopups();` al final de esa misma linea.
- **BOSS (1343):** ancla
  `      updatePlatforms(); updatePlayer(); updateBoss(); updateProjectiles(); updateEnemyShots(); updatePickups(); updateParticles();`
  → anadir ` updatePopups();` al final.
- **BOSS victoria (1342):** ancla
  `      if (G.bossWinT>0){ G.bossWinT--; updateParticles(); if (G.bossWinT<=0) afterBossFlow(); updateCamera(); break; }`
  → `      if (G.bossWinT>0){ G.bossWinT--; updateParticles(); updatePopups(); if (G.bossWinT<=0) afterBossFlow(); updateCamera(); break; }`

### 3.8 drawWorldFrame — drawPopups (linea 1532)
Se aplica en FASE 6 junto con los gates a11y (ver 6.5) para no editar la misma linea dos
veces. Resultado final de esa linea: `... drawParticles(); drawPopups();`

---

## FASE 4 — COINS (nucleo 100->1up; SIN coinFx, usa spawnPopup)

### 4.1 awardCoin — insertar ANTES de `function mkPowerup` (linea 769)
**Ancla:** `function mkPowerup(x,y,type){ return {`
**Insertar ANTES:**
```js
// --- Monedas: conteo unico y bonus de vida cada 100 ---
// Cuenta TODAS las monedas (de nivel y de bloques ?). Centraliza puntos+sonido+1up.
// Usa spawnPopup (subsistema unificado de combos) para el popup "1UP!".
function awardCoin(n){
  n = n||1;
  G.treats += n; G.coinsLevel += n; G.score += 200*n;
  G.bankCoins += n;                 // banco persistente (tienda); OJO: quitar suma duplicada en completeLevel
  G.coinToLife += n;
  while (G.coinToLife >= 100){
    G.coinToLife -= 100;
    if (G.lives < G.maxLives){ G.lives++; }
    sfx("oneUp");
    const p = G.player;
    if (p){ pBurst(p.x+6, p.y, "#ffd23a", 12, 1.6); spawnPopup(p.x+6, p.y-6, "1UP!", "#9aff9a"); }
  }
}
```
> NO se anaden `spawnCoinPop/updateCoinPops/drawCoinPops` (descartados; se usa spawnPopup
> de combos). Por tanto tampoco hay tick `updateCoinPops()` en updatePickups ni
> `drawCoinPops()` en drawWorldFrame.

### 4.2 spawnFromBlock — rama monedas (linea 761)
**Ancla:** `    sfx("coin"); G.coinsLevel+=n; G.treats+=n; G.score+=200*n;`
**Reemplazar por:** `    sfx("coin"); awardCoin(n);`

### 4.3 updatePickups — monedas de nivel (linea 1028)
**Ancla:** `    if (overlap(p,c)){ c.got=true; G.treats++; G.coinsLevel++; G.score+=200; sfx("coin"); pSpark(c.x+6,c.y); }`
**Reemplazar por:** `    if (overlap(p,c)){ c.got=true; sfx("coin"); pSpark(c.x+6,c.y); awardCoin(1); }`

### 4.4 completeLevel — FUSION con medals (linea 1177-1182)
Ver FASE 5.3: la version final de completeLevel incluye `saveLevelStats` PRIMERO y
ELIMINA `G.bankCoins += G.coinsLevel;`. (Un solo edit combinado, descrito en 5.3.)

### 4.5 activateMain — limpiar linea muerta + reset coinToLife (linea 1242)
**Ancla:** `  if (it==="Jugar"||it==="Nuevo juego"){ G.score=0; G.lives=3; G.maxLives=5; G.hasDouble=false; G.bankCoins=G.bankCoins; transitionTo(()=>beginLevel(0)); }`
**Reemplazar por:** `  if (it==="Jugar"||it==="Nuevo juego"){ G.score=0; G.lives=3; G.maxLives=5; G.hasDouble=false; G.coinToLife=0; transitionTo(()=>beginLevel(0)); }`

---

## FASE 5 — MEDALS

### 5.1 Helpers — tras `textShadow` (linea 1386)
**Ancla:** `function textShadow(str,x,y,size,color,align){ text(str,x+1,y+1,size,"rgba(0,0,0,0.65)",align); text(str,x,y,size,color,align); }`
**Insertar DESPUES (7 helpers):**
```js
// Formatea segundos-de-juego a M:SS.
function fmtTime(s){ if (s==null||!isFinite(s)) return "--:--"; s=Math.max(0,Math.floor(s)); const m=Math.floor(s/60), ss=s%60; return m+":"+String(ss).padStart(2,"0"); }
// Umbral de tiempo (seg) para la medalla "rapido" por nivel. Jefes mas holgado.
function medalThreshold(idx){ const lv=LEVELS[idx]; return (lv && lv.boss) ? 45 : 60; }
// Total de monedas obtenibles de un nivel: estaticas + bloques ? (coin=1,coins3=3) + bricks con item coin.
function levelCoinTotal(cfg){ if (!cfg) return 0; let n=(cfg.coins||[]).length;
  (cfg.qblocks||[]).forEach(q=>{ const it=q.item||"coin"; if (it==="coin") n+=1; else if (it==="coins3") n+=3; });
  (cfg.bricks||[]).forEach(b=>{ if (b.item==="coin") n+=1; else if (b.item==="coins3") n+=3; });
  return n; }
// Calcula las 3 medallas del nivel idx con el estado ACTUAL de la partida.
function computeMedals(idx){
  const elapsed = LEVEL_TIME - G.time;
  return {
    coins:   (G.coinsTotal>0) && (G.coinsLevel >= G.coinsTotal),
    noDeath: (G.deathsLevel||0) === 0,
    fast:    elapsed <= medalThreshold(idx)
  };
}
// Fusiona y persiste stats del nivel idx: bestTime=min, medallas=OR con lo previo.
function saveLevelStats(idx){
  if (!G.levelStats) G.levelStats={};
  const elapsed = LEVEL_TIME - G.time;
  const m = computeMedals(idx);
  const prev = G.levelStats[idx] || { bestTime:null, medals:{coins:false,noDeath:false,fast:false} };
  const pm = prev.medals || {};
  G.levelStats[idx] = {
    bestTime: (prev.bestTime==null ? elapsed : Math.min(prev.bestTime, elapsed)),
    medals: { coins:!!pm.coins||m.coins, noDeath:!!pm.noDeath||m.noDeath, fast:!!pm.fast||m.fast }
  };
  writeSave();
}
// Icono de medalla procedural. kind: 'coins'|'noDeath'|'fast'. on=true -> color; false -> gris.
function drawMedalIcon(kind, x, y, size, on){
  const s=size, cx=x+s/2, cy=y+s/2;
  const col = !on ? "#3a3550" : (kind==="coins"?"#ffd34d":kind==="noDeath"?"#ff7aa8":"#7ad0ff");
  ctx.fillStyle=col; ctx.strokeStyle=on?"rgba(0,0,0,0.5)":"rgba(0,0,0,0.3)"; ctx.lineWidth=1;
  ctx.beginPath();
  if (kind==="coins"){
    for (let i=0;i<10;i++){ const a=-Math.PI/2 + i*Math.PI/5; const r=(i%2?s*0.22:s*0.5);
      const px=cx+Math.cos(a)*r, py=cy+Math.sin(a)*r; i?ctx.lineTo(px,py):ctx.moveTo(px,py); }
    ctx.closePath();
  } else if (kind==="noDeath"){
    ctx.moveTo(cx,cy+s*0.34);
    ctx.bezierCurveTo(cx-s*0.5,cy-s*0.06, cx-s*0.22,cy-s*0.42, cx,cy-s*0.16);
    ctx.bezierCurveTo(cx+s*0.22,cy-s*0.42, cx+s*0.5,cy-s*0.06, cx,cy+s*0.34);
    ctx.closePath();
  } else {
    ctx.moveTo(cx,cy-s*0.5); ctx.lineTo(cx+s*0.42,cy+s*0.5); ctx.lineTo(cx-s*0.42,cy+s*0.5); ctx.closePath();
  }
  ctx.fill(); ctx.stroke();
}
// Fila horizontal centrada de las 3 medallas (pantalla CLEAR).
function drawMedalRow(med, cx, y, size){
  const gap=size+8, total=gap*2, x0=cx-total/2;
  const kinds=["coins","noDeath","fast"];
  for (let i=0;i<3;i++){ drawMedalIcon(kinds[i], x0+i*gap-size/2, y, size, !!med[kinds[i]]); }
}
```

### 5.2 spawnLevel — coinsTotal (linea 812)
**Ancla:** `  (cfg.coins||[]).forEach(c=> G.coins.push({ x:c[0]*TILE+2, y:c[1]*TILE+4, w:12, h:8, got:false, bob:rand()*6 }));`
**Insertar DESPUES:** `  G.coinsTotal = levelCoinTotal(cfg);   // total de monedas del nivel (estaticas + de bloques)`

### 5.3 completeLevel — FUSION coins+medals (lineas 1177-1183)
**Ancla:**
```js
function completeLevel(){
  const next = G.level+1;
  G.unlocked = Math.max(G.unlocked, next);
  G.bankCoins += G.coinsLevel; G.hiScore=Math.max(G.hiScore,G.score); writeSave();
  if (next>=LEVELS.length){ startScene("ending", ()=>{ G.state="WIN"; setMusic("victory"); }); return; }
  transitionTo(()=> beginLevel(next));
}
```
**Reemplazar por (saveLevelStats PRIMERO + sin `G.bankCoins += G.coinsLevel;`):**
```js
function completeLevel(){
  saveLevelStats(G.level);                 // medals: guarda bestTime + medallas con G.time/coinsLevel/deathsLevel intactos
  const next = G.level+1;
  G.unlocked = Math.max(G.unlocked, next);
  G.hiScore=Math.max(G.hiScore,G.score); writeSave();   // coins: banco ya sumado por-moneda en awardCoin
  if (next>=LEVELS.length){ startScene("ending", ()=>{ G.state="WIN"; setMusic("victory"); }); return; }
  transitionTo(()=> beginLevel(next));
}
```

### 5.4 afterBossFlow — saveLevelStats en jefe final (linea 1205)
**Ancla:** `  else if (b.id==="many"){ G.unlocked=LEVELS.length; G.hiScore=Math.max(G.hiScore,G.score); writeSave(); startScene("ending", ()=>{ G.state="WIN"; setMusic("victory"); }); }`
**Reemplazar por:** `  else if (b.id==="many"){ saveLevelStats(G.level); G.unlocked=LEVELS.length; G.hiScore=Math.max(G.hiScore,G.score); writeSave(); startScene("ending", ()=>{ G.state="WIN"; setMusic("victory"); }); }`

### 5.5 startLevel — reset deathsLevel (linea 829)
**Ancla:** `  G.coinsLevel=0; G.time=LEVEL_TIME; G.timeAcc=0; G.shake=0;`
**Reemplazar por:** `  G.coinsLevel=0; G.deathsLevel=0; G.time=LEVEL_TIME; G.timeAcc=0; G.shake=0;`

### 5.6 hurtPlayer — deathsLevel++ (linea 1212)
**Ancla:** `  G.lives--; G.flashT=14; G.shake=Math.max(G.shake,3);`
**Reemplazar por:** `  G.deathsLevel=(G.deathsLevel||0)+1; G.lives--; G.flashT=14; G.shake=Math.max(G.shake,3);`

### 5.7 drawClear — tiempo + medallas (lineas 1711-1712)
**Ancla:**
```js
  textShadow("Peces x"+G.treats+"   Puntos "+G.score, VIEW_W/2, VIEW_H/2, 8, "#ffe08a", "center");
  if (Math.floor(G.t/20)%2) textShadow("Enter para seguir", VIEW_W/2, VIEW_H/2+18, 8, "#cbb8ff", "center");
```
**Reemplazar por:**
```js
  textShadow("Peces x"+G.treats+"   Puntos "+G.score, VIEW_W/2, VIEW_H/2-2, 8, "#ffe08a", "center");
  const st=(G.levelStats&&G.levelStats[G.level])||null;
  const med=computeMedals(G.level);                 // medallas de ESTE intento (CLEAR es antes del guardado)
  const elapsed=LEVEL_TIME-G.time;
  let tline="Tiempo "+fmtTime(elapsed);
  if (st && st.bestTime!=null) tline+="   Mejor "+fmtTime(st.bestTime);
  textShadow(tline, VIEW_W/2, VIEW_H/2+11, 8, "#cbe0ff", "center");
  drawMedalRow(med, VIEW_W/2, VIEW_H/2+24, 12);
  if (Math.floor(G.t/20)%2) textShadow("Enter para seguir", VIEW_W/2, VIEW_H/2+42, 8, "#cbb8ff", "center");
```

### 5.8 drawLevelSelect — micro-medallas (lineas 1635-1636)
**Ancla:**
```js
      else if (isBoss) textShadow("JEFE", x+(cellW-6)/2, y+15, 6, "#ff9aa8", "center");
      uiBtn(x,y,cellW-6,cellH,idx);
```
**Reemplazar por:**
```js
      else if (isBoss) textShadow("JEFE", x+(cellW-6)/2, y+15, 6, "#ff9aa8", "center");
      if (!locked){ const st=G.levelStats&&G.levelStats[idx]; const md=(st&&st.medals)||{};
        const mx=x+3, my=y+cellH-7, kinds=["coins","noDeath","fast"];
        for (let k=0;k<3;k++) drawMedalIcon(kinds[k], mx+k*7, my, 5, !!md[kinds[k]]); }
      uiBtn(x,y,cellW-6,cellH,idx);
```

---

## FASE 6 — a11y + menu OPCIONES FINAL (incluye fila Rendimiento de perf-B)

### 6.1 case OPTIONS — handler completo final (lineas 1294-1311)
**Ancla:**
```js
    case "OPTIONS": {
      const N=5;
      G.optSel=navVert(G.optSel,N);
      const hit=tapHit(); if (hit>=0){ G.optSel=hit; pointerTap=null; justPressed.enter=true; }
      const change=(dir)=>{
        if (G.optSel===0){ audioSettings.music=!audioSettings.music; }
        else if (G.optSel===1){ audioSettings.sfx=!audioSettings.sfx; }
        else if (G.optSel===2){ audioSettings.volume=clamp(Math.round((audioSettings.volume+dir*0.1)*10)/10,0,1); }
        else if (G.optSel===3){ toggleFullscreen(); }
        else if (G.optSel===4){ G.state="MENU"; }
        applyAudioSettings(); writeSave(); sfx("menuMove");
      };
      if (justPressed.left){ justPressed.left=false; change(-1); }
      if (justPressed.right){ justPressed.right=false; change(1); }
      if (justPressed.enter||justPressed.action){ justPressed.enter=justPressed.action=false;
        if (G.optSel===4){ sfx("menuSelect"); G.state="MENU"; } else change(1); }
      if (justPressed.back){ justPressed.back=false; G.state="MENU"; }
      break;
    }
```
**Reemplazar por (N=7; orden 0 Musica · 1 Sonido · 2 Volumen · 3 Reducir efectos · 4 Pantalla completa · 5 Rendimiento · 6 Volver):**
```js
    case "OPTIONS": {
      const N=7;
      G.optSel=navVert(G.optSel,N);
      const hit=tapHit(); if (hit>=0){ G.optSel=hit; pointerTap=null; justPressed.enter=true; }
      const change=(dir)=>{
        if (G.optSel===0){ audioSettings.music=!audioSettings.music; }
        else if (G.optSel===1){ audioSettings.sfx=!audioSettings.sfx; }
        else if (G.optSel===2){ audioSettings.volume=clamp(Math.round((audioSettings.volume+dir*0.1)*10)/10,0,1); }
        else if (G.optSel===3){ audioSettings.reduceFx=!audioSettings.reduceFx; }          // a11y
        else if (G.optSel===4){ toggleFullscreen(); }
        else if (G.optSel===5){ G.perfPrerender=!G.perfPrerender; G._tileCache=null; }      // perf-B
        else if (G.optSel===6){ G.state="MENU"; }
        applyAudioSettings(); writeSave(); sfx("menuMove");
      };
      if (justPressed.left){ justPressed.left=false; change(-1); }
      if (justPressed.right){ justPressed.right=false; change(1); }
      if (justPressed.enter||justPressed.action){ justPressed.enter=justPressed.action=false;
        if (G.optSel===6){ sfx("menuSelect"); G.state="MENU"; } else change(1); }
      if (justPressed.back){ justPressed.back=false; G.state="MENU"; }
      break;
    }
```

### 6.2 drawOptions — array opts final (lineas 1646-1650)
**Ancla:**
```js
  const opts=[ "Musica:  "+(audioSettings.music?"SI":"NO"),
               "Sonido:  "+(audioSettings.sfx?"SI":"NO"),
               "Volumen: "+("|".repeat(Math.round(audioSettings.volume*10))||"-"),
               "Pantalla completa",
               "Volver" ];
```
**Reemplazar por:**
```js
  const opts=[ "Musica:  "+(audioSettings.music?"SI":"NO"),
               "Sonido:  "+(audioSettings.sfx?"SI":"NO"),
               "Volumen: "+("|".repeat(Math.round(audioSettings.volume*10))||"-"),
               "Reducir efectos:  "+(audioSettings.reduceFx?"SI":"NO"),
               "Pantalla completa",
               "Rendimiento: "+(G.perfPrerender?"MAX":"ALTO"),
               "Volver" ];
```
> El `for (let i=0;i<opts.length;i++)` que sigue es generico: dibuja 7 filas y uiBtn() por
> indice automaticamente. El `y0=70, dh=20` con 7 filas llega a y=190 (cabe en VIEW_H=224).

### 6.3 drawWorldFrame GATE 1 — sacudida (linea 1530)
**Ancla:** `  const shx=G.shake>0?(rand()*2-1)*G.shake:0, shy=G.shake>0?(rand()*2-1)*G.shake:0;`
**Reemplazar por:**
```js
  const sk=audioSettings.reduceFx?0:G.shake;
  const shx=sk>0?(rand()*2-1)*sk:0, shy=sk>0?(rand()*2-1)*sk:0;
```

### 6.4 drawWorldFrame GATE 2 — flash (linea 1535)
**Ancla:** `  if (G.flashT>0){ ctx.fillStyle="rgba(220,40,60,"+(G.flashT/30)+")"; ctx.fillRect(0,0,VIEW_W,VIEW_H); }`
**Reemplazar por:** `  if (G.flashT>0){ const fa=(G.flashT/30)*(audioSettings.reduceFx?0.25:1); ctx.fillStyle="rgba(220,40,60,"+fa+")"; ctx.fillRect(0,0,VIEW_W,VIEW_H); }`

### 6.5 drawWorldFrame — drawPopups (combos) (linea 1532)
**Ancla:** `  drawBackground(); drawTiles(); drawEntities(); drawParticles();`
**Reemplazar por:** `  drawBackground(); drawTiles(); drawEntities(); drawParticles(); drawPopups();`

---

## FASE 7 — perf

### 7.1 (A) Constante de culling — tras COYOTE_TIME (linea 95)
**Ancla:** `const COYOTE_TIME = 7, JUMP_BUFFER = 7;   // tolerancia: saltar justo tras dejar el borde / justo antes de caer`
**Insertar DESPUES:** `const ENEMY_CULL_MARGIN = 400;   // px; rendimiento: enemigos a mas de ~1.5 vistas de la camara no se simulan (conservan estado)`

### 7.2 (A) updateEnemies — guarda de culling (lineas 955-957)
**Ancla:**
```js
  for (const e of G.enemies){
    if (e.dead) continue;
    if (e.type==="fly"){
```
**Reemplazar por:**
```js
  for (const e of G.enemies){
    if (e.dead) continue;
    // Culling de rendimiento: salta IA+fisica de enemigos MUY lejos de la camara.
    // Margen amplio (>1.5 vistas); reentran sin teletransporte. Excepcion: shell "slide".
    if (e.state!=="slide"){
      const ex=e.x+e.w/2;
      if (ex < G.camX - ENEMY_CULL_MARGIN || ex > G.camX + VIEW_W + ENEMY_CULL_MARGIN) continue;
    }
    if (e.type==="fly"){
```

### 7.3 (B) buildTileCache — ANTES de `function drawTiles` (linea 1452)
**Ancla:** `function drawTiles(){`
**Insertar ANTES:**
```js
/* ---- Pre-render de tiles estaticos (parte B / rendimiento) ---- */
function buildTileCache(){
  if (!G.map) { G._tileCache=null; return; }
  const W=G.map.W, fullW=W*TILE;
  const cv=makeCanvas(fullW, VIEW_H);
  const cx=cv.getContext("2d");
  cx.imageSmoothingEnabled=false;
  const th=THEMES[G.theme]||THEMES.humble;
  for (let c=0;c<W;c++){
    for (let r=0;r<G.map.H;r++){
      const tl=G.map.t[r][c];
      if (!tl || tl===T_LAVA) continue;            // vacio o animado: no hornear
      const sx=c*TILE, sy=r*TILE;
      if (tl===T_GROUND){ cx.fillStyle=th.ground; cx.fillRect(sx,sy,TILE,TILE);
        if (r===0||G.map.t[r-1][c]===0){ cx.fillStyle=th.top; cx.fillRect(sx,sy,TILE,4); }
        cx.fillStyle="rgba(0,0,0,0.12)"; cx.fillRect(sx,sy+TILE-2,TILE,2);
      } else if (tl===T_BLOCK){ cx.fillStyle=th.block; cx.fillRect(sx,sy,TILE,TILE);
        cx.fillStyle=th.blockHi; cx.fillRect(sx,sy,TILE,2); cx.fillRect(sx,sy,2,TILE);
        cx.fillStyle="rgba(0,0,0,0.18)"; cx.fillRect(sx,sy+TILE-2,TILE,2); cx.fillRect(sx+TILE-2,sy,2,TILE);
      } else if (tl===T_QFULL){ cx.drawImage(SPR.tile_qblock.canvas,sx,sy);
      } else if (tl===T_QUSED){ cx.drawImage(SPR.tile_qused.canvas,sx,sy);
      } else if (tl===T_BRICK){ cx.drawImage(SPR.tile_brick.canvas,sx,sy);
      } else if (tl===T_ONEWAY){ cx.fillStyle=th.blockHi; cx.fillRect(sx,sy,TILE,4); cx.fillStyle="rgba(0,0,0,0.2)"; cx.fillRect(sx,sy+4,TILE,1);
      } else if (tl===T_SPIKE){ cx.drawImage(SPR.tile_spike.canvas,sx,sy+8);
      }
    }
  }
  G._tileCache=cv;
}
```

### 7.4 (B) drawTiles — blit (lineas 1452-1455)
**Ancla:**
```js
function drawTiles(){
  const c0=Math.max(0,Math.floor(G.camX/TILE)), c1=Math.min(G.map.W-1, c0+Math.ceil(VIEW_W/TILE)+1);
  for (let c=c0;c<=c1;c++) for (let r=0;r<G.map.H;r++) drawTile(c,r);
}
```
**Reemplazar por:**
```js
function drawTiles(){
  const c0=Math.max(0,Math.floor(G.camX/TILE)), c1=Math.min(G.map.W-1, c0+Math.ceil(VIEW_W/TILE)+1);
  if (G.perfPrerender){
    if (!G._tileCache) buildTileCache();   // horneado perezoso (1a vez por nivel / tras invalidar)
    if (G._tileCache){
      const sx=Math.round(G.camX);
      const sw=Math.min(VIEW_W, G._tileCache.width - sx);
      if (sw>0) ctx.drawImage(G._tileCache, sx, 0, sw, VIEW_H, 0, 0, sw, VIEW_H);
      for (let c=c0;c<=c1;c++) for (let r=0;r<G.map.H;r++){ if (G.map.t[r][c]===T_LAVA) drawTile(c,r); }
      return;
    }
  }
  for (let c=c0;c<=c1;c++) for (let r=0;r<G.map.H;r++) drawTile(c,r);
}
```

### 7.5 (B) spawnLevel — invalidar cache (linea 824)
**Ancla:**
```js
  if (cfg.boss) G.boss=createBoss(cfg.boss);
  G.camX=0; G.camY=0;
}
```
**Reemplazar por:**
```js
  if (cfg.boss) G.boss=createBoss(cfg.boss);
  G.camX=0; G.camY=0;
  G._tileCache=null;   // rendimiento (B): invalida pre-render; se rehornea perezosamente
}
```

### 7.6 (B) onHeadBump — invalidar cache (linea 753-755)
**Ancla:**
```js
    else { sfx("stomp"); G.shake=Math.max(G.shake,1.5);
      const item=G.map.brickmap[c+","+r]; if (item){ spawnFromBlock(c,r,item); delete G.map.brickmap[c+","+r]; } }
  }
}
```
**Reemplazar por:**
```js
    else { sfx("stomp"); G.shake=Math.max(G.shake,1.5);
      const item=G.map.brickmap[c+","+r]; if (item){ spawnFromBlock(c,r,item); delete G.map.brickmap[c+","+r]; } }
  }
  G._tileCache=null;   // rendimiento (B): se muto un tile (?->usado / ladrillo roto) -> rehornear
}
```

> El menu Opciones de perf-B (fila Rendimiento, N, change, Volver) YA quedo aplicado en
> FASE 6 (6.1 y 6.2). NO re-editar aqui.

---

## FASE 8 — polish (cleanups de riesgo nulo/bajo)

### 8.1 updatePlayer — ternario de frame de caida (linea 909)
**Ancla:** `  if (!p.onGround) p.frame = p.vy<0?"jump":"jump";`
**Reemplazar por:** `  if (!p.onGround) p.frame="jump";`

### 8.2 stepTime — guard del refill tras GAME OVER (linea 1371)
**Ancla:** `  if (G.timeAcc>=1){ G.timeAcc-=1; G.time--; if (G.time<=0){ G.time=0; hurtPlayer(true); G.time=LEVEL_TIME; } }`
**Reemplazar por:** `  if (G.timeAcc>=1){ G.timeAcc-=1; G.time--; if (G.time<=0){ G.time=0; hurtPlayer(true); if (G.state==="PLAYING"||G.state==="BOSS") G.time=LEVEL_TIME; } }`

> NO se adopta `levelTime()` (se mantiene `LEVEL_TIME=999`, ruta cero-riesgo).

---

## FASE 9 — coins TIENDA (incluida; SIN tinte de skin en mundo)

> Campos de save (skin, ownedSkins) y G (skin, ownedSkins, shopSel) YA estan en FASE 0 y 1.

### 9.1 mainMenuItems — entrada Tienda (lineas 1226-1227)
**Ancla:**
```js
  return G.unlocked>0 ? ["Continuar","Nuevo juego","Mundos","Opciones","Creditos"]
                      : ["Jugar","Mundos","Opciones","Creditos"];
```
**Reemplazar por:**
```js
  return G.unlocked>0 ? ["Continuar","Nuevo juego","Mundos","Tienda","Opciones","Creditos"]
                      : ["Jugar","Tienda","Opciones","Creditos"];
```
> `activateMain` matchea por NOMBRE del item, no por indice: anadir "Tienda" no
> desalinea ningun otro handler.

### 9.2 activateMain — handler Tienda (linea 1245)
**Ancla:** `  else if (it==="Opciones"){ G.state="OPTIONS"; G.optSel=0; }`
**Insertar ANTES:** `  else if (it==="Tienda"){ G.state="SHOP"; G.shopSel=0; }`

### 9.3 update() — case SHOP (linea 1294, ANTES de `case "OPTIONS": {`)
**Ancla:** `    case "OPTIONS": {`
**Insertar ANTES:**
```js
    case "SHOP": {
      const items = shopItems();
      G.shopSel = navVert(G.shopSel, items.length);
      const hit=tapHit(); if (hit>=0){ G.shopSel=hit; pointerTap=null; justPressed.enter=true; }
      if (justPressed.enter||justPressed.action){ justPressed.enter=justPressed.action=false; shopActivate(items[G.shopSel]); }
      if (justPressed.back){ justPressed.back=false; sfx("menuSelect"); G.state="MENU"; }
      break;
    }
```

### 9.4 logica de tienda — DESPUES de `function activatePause(){...}` (cierre linea 1253)
**Ancla:**
```js
function activatePause(){
  sfx("menuSelect");
  if (G.pauseSel===0){ G.paused=false; }
  else if (G.pauseSel===1){ G.paused=false; G.lives=Math.max(1,G.lives); spawnAndPlay(G.level); }
  else { G.paused=false; G.state="TITLE"; setMusic("title"); }
}
```
**Insertar DESPUES:**
```js
// --- Tienda: skins de Omi (solo etiqueta EQUIPADA, sin tinte en mundo) + comprar vidas ---
const SHOP_SKINS = [
  { id:0, name:"Omi clasico", cost:0 },
  { id:1, name:"Omi nieve",   cost:200 },
  { id:2, name:"Omi fuego",   cost:400 },
  { id:3, name:"Omi sombra",  cost:800 }
];
function shopItems(){
  const arr = SHOP_SKINS.map(s=>({ kind:"skin", id:s.id, name:s.name, cost:s.cost }));
  arr.push({ kind:"life", name:"+1 vida (banco)", cost:150 });
  arr.push({ kind:"back", name:"Volver", cost:0 });
  return arr;
}
function shopActivate(it){
  if (!it){ return; }
  if (it.kind==="back"){ sfx("menuSelect"); G.state="MENU"; return; }
  if (it.kind==="skin"){
    const owned = G.ownedSkins.indexOf(it.id)>=0;
    if (owned){ G.skin=it.id; sfx("menuSelect"); writeSave(); return; }
    if (G.bankCoins >= it.cost){ G.bankCoins-=it.cost; G.ownedSkins.push(it.id); G.skin=it.id; sfx("powerup"); writeSave(); }
    else { sfx("menuMove"); }
    return;
  }
  if (it.kind==="life"){
    if (G.bankCoins >= it.cost){ G.bankCoins-=it.cost; G.maxLives=Math.max(G.maxLives, Math.min(9, (G.maxLives||5)+1)); sfx("oneUp"); writeSave(); }
    else { sfx("menuMove"); }
    return;
  }
}
```

### 9.5 render() — dispatch SHOP (linea 1745)
**Ancla:** `    case "OPTIONS": drawOptions(); break;`
**Insertar ANTES:** `    case "SHOP": drawShop(); break;`

### 9.6 drawShop — junto a drawOptions (DESPUES del cierre de drawOptions, linea 1657)
**Ancla (cierre de drawOptions):**
```js
  textShadow("Flechas: ajustar  Esc: volver", VIEW_W/2, VIEW_H-16, 7, "#8a82b0", "center");
}
```
**Insertar DESPUES:**
```js
function drawShop(){
  starsBg("#241b40","#120c22");
  textShadow("TIENDA", VIEW_W/2, 14, 16, "#ffd34d", "center");
  drawSprite(SPR.fish, VIEW_W/2-30, 34); textShadow("x"+G.bankCoins, VIEW_W/2-14, 34, 9, "#ffe08a", "left");
  const items=shopItems(); const y0=58, dh=18;
  for (let i=0;i<items.length;i++){
    const it=items[i], y=y0+i*dh, sel=i===G.shopSel;
    if (sel){ ctx.fillStyle="rgba(120,90,200,0.35)"; ctx.fillRect(30,y-3,196,16); textShadow("▶",38,y,9,"#ffd34d"); }
    let right="";
    if (it.kind==="skin"){
      const owned=G.ownedSkins.indexOf(it.id)>=0, eq=G.skin===it.id;
      right = eq?"EQUIPADA":(owned?"Tienes":(it.cost+" P"));
    } else if (it.kind==="life"){ right=it.cost+" P"; }
    textShadow(it.name, 44, y, 9, sel?"#fff":"#b0a8d0", "left");
    if (right) textShadow(right, 222, y, 8, (it.kind!=="back"&&G.bankCoins<it.cost&&!(it.kind==="skin"&&G.ownedSkins.indexOf(it.id)>=0))?"#a07a7a":"#9aff9a", "right");
    uiBtn(30,y-3,196,18,i);
  }
  textShadow("Enter: comprar/equipar   Esc: volver", VIEW_W/2, VIEW_H-12, 7, "#8a82b0", "center");
}
```

> NOTA: NO se aplica el tinte de skin en `drawPlayer`/`drawEntities` (riesgo visual alto).
> La skin elegida persiste en save y se ve como "EQUIPADA" en la tienda; el efecto visual
> en mundo queda como mejora futura tras inspeccionar el pipeline de drawSprite.

---

## FASE 10 — Version (linea 1608)
**Ancla:** `  textShadow("v3.0", VIEW_W-4, VIEW_H-10, 7, "#5a5276", "right");`
**Reemplazar por:** `  textShadow("v4.0", VIEW_W-4, VIEW_H-10, 7, "#5a5276", "right");`

---

## VERIFICACION POST-APLICACION (checklist)
- Cargar: sin save -> defaults v4 (perf alto, reduceFx off, skin 0). Save v3 viejo:
  clave nueva v4 arranca limpio (unlocked/coins se pierden solo si el usuario tenia v3;
  documentado — es el coste de subir la clave).
- Combo: encadenar pisotones en el aire muestra 100,200,400... y a los 8 da "1UP".
  Tocar suelo reinicia la cadena.
- Coins: 100 monedas (nivel+bloques) -> +1 pollito, sfx oneUp, popup "1UP!".
- Banco: NO cuenta doble al completar nivel (se quito `G.bankCoins += G.coinsLevel`).
- Medals: completar nivel guarda bestTime+medallas; se ven en CLEAR y en MUNDOS.
- Opciones: 7 filas, navegacion y taps alineados; Enter en "Volver" (idx 6) sale al menu;
  "Reducir efectos" (3) y "Rendimiento" (5) conmutan y persisten.
- a11y: con Reducir efectos ON, la camara no tiembla y el flash rojo se atenua a 1/4.
- perf A: el juego corre igual; enemigos lejanos se pausan sin saltos visibles.
- perf B (MAX): los tiles se ven identicos a ALTO en los 5 themes; agua/lava animan.
- Tienda: comprar/equipar skins (etiqueta EQUIPADA), comprar vida (cap 9), persiste al recargar.
- polish: frame de caida = "jump"; en GAME OVER por tiempo el HUD muestra T:0 (no 999).
- Version: v4.0 en el titulo.

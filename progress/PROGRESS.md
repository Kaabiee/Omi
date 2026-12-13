# 🐱 Omi — Registro de progreso

Resumen vivo del proyecto. Se actualiza en cada hito. (Fecha de inicio del rework: 2026-06-02)

## 🎯 Objetivo

Convertir el prototipo simple (un `index.html`, 10 niveles básicos, 2 enemigos) en un
plataformero **pulido** estilo Mario Bros, manteniendo la identidad del proyecto:
**un solo archivo, todo procedural, sin assets externos, abrible con doble clic, sin npm**.

Metas acordadas con el usuario:
- 5 mundos temáticos × 4 niveles = **20 niveles**, mini-jefe por mundo, jefe final de 2 fases.
- Historia más profunda con **giro** (Vale es víctima, el villano real es el **Rey Rata**) y misiones por mundo.
- Mecánicas Mario: **power-ups, bloques `?`/ladrillos, plataformas móviles/trampas, enemigos y jefes nuevos**.
- **Música** chiptune real + más **SFX**, mejores **animaciones**, **menú** completo.
- Solo Omi jugable; Nikky = aliada/habilidad (doble salto).

## 🗺️ Historia (arco nuevo)

Los ratones son secuaces del **Rey Rata**, que tomó el castillo y robaba las cartas de Omi.
Vale no abandonó a la familia: está atrapada/forzada. Omi cruza 5 mundos para rescatarla.

| Mundo | Tema | Beat narrativo | Mini-jefe |
|------:|------|----------------|-----------|
| 1 | Barrio Humilde | Omi sale a buscar a Vale (tutorial) | El Escobón |
| 2 | Parque y Bosque | Aparece Nikky → doble salto | Búho |
| 3 | Ciudad Lluviosa / Alcantarillas | Se revela el robo de cartas | Rey Rata (escapa) |
| 4 | Montaña Nevada | Ascenso, hielo resbaladizo | Copo (yeti-gato) |
| 5 | Castillo de Sombra | Liberar a Vale + final | Vale → Rey Rata → **Many el Coloso** (secuestra a Nikky) |

## 🧱 Arquitectura

Un solo `index.html`. Secciones del `<script>`: config, input, sprites/arte, audio,
partículas, save, niveles (datos+builder), estado, física, jugador, enemigos, items/bloques,
jefes, historia, menús, render, bucle. Backup del original en `progress/index.original.html`.

Esquema de tiles: 0 vacío · 1 suelo · 2 bloque · 3 `?` lleno · 4 `?` usado · 5 ladrillo ·
6 pinchos · 7 plataforma de paso · 8 lava/agua.

## ✅ Estado / hitos

- [x] **Hito 0 — Setup**: backup + carpeta progress.
- [x] **Hito 1 — Base/juice**: motor reescrito, entrada ampliada (abajo/acción/menús), partículas, cámara suave + screen shake, transiciones (fade), animaciones (salto/agacharse/daño + squash&stretch), parallax por tema.
- [x] **Hito 2 — Mecánicas**: power-ups (leche/estambre/estrella), bloques ?/ladrillos, plataformas móviles + que caen, resortes, pinchos/lava-agua, checkpoints, enemigos nuevos (volador, lanzador, caparazón pateable, pinchudo), física de hielo.
- [x] **Hito 3 — Audio**: secuenciador chiptune multivoz (lead+bass+arp+percusión), 9 temas, 21 SFX, opciones música/SFX/volumen guardadas.
- [x] **Hito 4 — Menús/UI**: título, menú principal (con Continuar), selección de mundos 5×4 con bloqueo, opciones, créditos, pausa, tarjetas de intro de nivel, HUD con puntuación/tiempo/power/jefe, save ampliado (localStorage v3).
- [x] **Hito 5 — Contenido**: 20 niveles (5 mundos), 6 peleas de jefe (escobón, búho, rey rata, copo, vale, rey rata final 2 fases), 12 cinemáticas con el giro argumental.
- [~] **Hito 6 — QA/pulido**: verificado en preview (0 errores en consola). Mecánicas, jefes, temas, audio y flujo probados. Pendiente: playtest fino de balance por nivel. Desde **v15.1** el juego mismo recoge los datos: mapa de calor de muertes por nivel (Estadísticas → «Muertes por nivel»); toca jugar y leerlo.
- [x] **Hito 7 — Deuda técnica (v15)**: `DESIGN_DATA` aplanado y des-minificado (los datos
  ya no mienten sobre el juego), 19 tests de invariantes, accesibilidad básica, red de
  seguridad de errores, bug de i18n corregido. Ver "v15.0" en la bitácora.

## 🛠️ Cómo se construyó

- **Motor**: reescritura completa del `<script>` en 18 secciones (config, input, sprites,
  audio, partículas, save, niveles, estado, física, jugador, enemigos, items, jefes, flujo,
  menús, render, boot/bucle). Reutiliza la física AABB y el sistema de sprites originales.
- **Contenido por workflow**: 10 agentes en paralelo generaron historia, los 20 niveles,
  9 temas musicales, 21 sprites pixel-art y 19 SFX. Un agente QA revisó los niveles
  (16 issues). Datos crudos en `design.raw.json`/`design.json`, saneados con `inject.js`
  (mueve enemigos fuera de huecos, normaliza formatos, limita movers) e inyectados como
  `DESIGN_DATA` dentro del `index.html` (sigue siendo un solo archivo, sin assets externos).
- **Esquema de tiles**: 0 vacío · 1 suelo · 2 bloque · 3 ?-lleno · 4 ?-usado · 5 ladrillo ·
  6 pinchos · 7 plataforma de paso · 8 lava/agua.
- **Power-ups**: pequeño → leche (grande, aguanta 1 golpe) → estambre (lanza con X). Estrella = invencible temporal.

## 📁 Archivos del proyecto

- `index.html` — el juego completo (~9.100 líneas, 437 KB, un solo archivo).
- `test/omi.test.js` — 38 tests de invariantes (`pnpm test`, sin dependencias).
- `progress/index.original.html` — backup del juego previo (1091 líneas).
- `progress/index.pre-v15.backup.html` — backup justo antes del aplanado de v15.
- `progress/design.json` / `design.clean.json` — datos generados/saneados del workflow.
- `progress/inject.js` — saneador + inyector de datos.
  ⚠️ Histórico: desde v15 los datos se editan **directo en `index.html`**, ya no se inyectan.

## 📓 Bitácora

### 2026-10-20 — v19.0 · Interfaz y animaciones

Pedido: «mejora las interfaces y animaciones de todo el juego en general». Backup previo en
`progress/backups/index.pre-v19.html`. Sin tocar historia, niveles, física ni balance.

- **Sección nueva `v19: INTERFAZ ANIMADA`** (antes del HUD): reloj propio `UIX` con
  `performance.now()` (G.t se congela en el hit-stop), `ease.out/inOut/back`, `uiCalm()` =
  «Reducir efectos» (todo vuelve a instantáneo), `uiIn`, `uiPop`, `uiChip`, `pxLock`, `pxStar`, `pxTwinkle`.
- **Transiciones** (`uiFrameBegin`/`uiStartTransition`/`uiTrBefore`/`uiTrAfter`): se detecta el cambio de
  `G.state` (+pausa) al empezar `render()` y se fotografía el lienzo, que aún conserva el cuadro anterior.
  Entre menús de distinta profundidad (`UI_DEPTH`): deslizamiento; el resto: mosaico de baldosas de 16px en
  ola diagonal. Se salta si hay iris (`G.fade>0`), demo, o entre estados de mundo. `render()` quedó como
  `uiFrameBegin` → `try { renderState() } finally { uiTrAfter() }` → `renderOverlays()`.
- **`uiSelBox(x,y,w,h,arrow)`**: tween exponencial de posición y tamaño (una sola selección por pantalla),
  flecha integrada (se quitaron las 12 flechas sueltas de los llamadores) y brillo que recorre el marco.
- **`uiListPanel`** (+ `splitRow`, `rowsFromLabels`, `uiSwitch`, `uiBar`): Opciones, Más ajustes, Controles,
  Extras, Jefes y Sound test. Parte «Etiqueta:  valor» por el primer `:` seguido de espacio (no rompe
  «Mejor 1:23»); en Extras solo se parten las filas-interruptor. Tienda y Estadísticas usan el mismo panel.
- **HUD** (`hudTrack`, `hudBump`, `hudFly`, `drawHudFlies`): puntaje rodante, peces que vuelan al contador
  (bota al llegar), pollito que entra/cae, poder que salta, combo que salta, barra del jefe que se llena y deja
  rastro. Al entrar a un nivel el HUD se reinicia quieto (sin animar vidas del nivel anterior).
- **Diálogos**: máquina de escribir (`G.typeT`, `TYPE_CPS` por «Velocidad del texto»; `sceneTyping()`; el
  botón completa la frase). Caja que se abre, retrato que entra, chapita que cae, brinquito de quien habla.
- **Pantallas**: título (logo letra a letra `drawLogo`, `castHop`, nubes/pájaros/sol), menú (pop + filas
  escalonadas), mapa (Omi camina con `UIX.map`, camino que marcha), pausa, tarjeta de nivel, nivel
  completado (recuento con tic y medallas estampadas; `drawMedalRow` retirado), Game Over, Victoria
  (confeti), Créditos (arranca a media pantalla + desfile), Dificultad, Partidas, Logros, toasts, popups.
- **Bugs arreglados**: «¡NUEVA!» encimado con el reto; Tienda con título sobre los contadores y «Volver»
  sobre el pie; icono de poder rozando el puntaje (`ix` 148→151).
- **Verificado**: capturas de todas las pantallas a 398 y 256 de vista (y con «Reducir efectos»), estrés de
  160 cambios de pantalla por cuadro con redimensionado a media transición, escena completa a golpe de Enter:
  0 errores, 0 glifos faltantes. Tests: 34 → 38.

### 2026-10-20 — v18.3 · Rediseño de los 14 niveles normales

- Diagnóstico: mapas completos dibujados con el motor real (`maps.mjs`) + un verificador nuevo
  (`verify_lib.js`) que hace BFS sobre posiciones de pie simulando macros de entrada con
  `updatePlayerFor` (hurtPlayerFor/onHeadBump parcheados). En los mapas viejos todo era
  alcanzable (el doble salto lo salvaba): el problema era de diseño, no de posibilidad.
- Rediseño con un pintor en Python (`progress/levels/painter.py` + `levels.py` + `build.py`): terreno
  con `ground` (antes solo lo usaba el editor), casas/tubos/troncos con `solids`, copas y toldos con
  `oneway`. `build.py` reescribe solo `DESIGN_DATA.levels` y comprueba que historia, audio y arte
  queden idénticos.
- Motor: `carveSecretV10(i, cfg)` respeta `cfg.secretX`/`cfg.secretExitX`; `mirrorCfg` refleja
  `ground`, `water` y los secretos; `blockLook()` elige casa/tubo/tronco según la forma del bloque;
  copas de árbol en el Parque; `GHOST_KEY` versionada.
- Resultado del verificador en los 14: meta alcanzable, 0 monedas/`?` inalcanzables (salvo las de
  la bóveda, que piden estambre), 0 trampas. Demo y modo espejo OK. Estrés sin excepciones.
- Tests: 30 → 34 (meta/inicio sobre piso, checkpoints a ras de suelo, monedas fuera de bloques,
  hueco libre para los secretos).

### 2026-10-20 — v18.2 · Personajes y suelos rediseñados

- Pedido: «haz lo mismo con los personajes y el diseño en general, pero conserva sus
  características: Omi sigue siendo un gato obeso y gris».
- Hallazgo: `omi_jump`/`omi_hurt`/`omi_crouch` (horneados en datos) y `omi_fall` (código) eran
  un gato distinto, flaco y casi negro con pecho blanco; `omi_walk`/`omi_walk2` eran píxel a
  píxel iguales a `omi_idle`.
- Redibujados a mano (cuadrícula 16×16, misma paleta gris y rosa + contorno): 7 cuadros de Omi
  más `omi_blink` (nuevo; `drawPlayerFor` lo usa 7 de cada 210 cuadros en reposo), Vale y Nikky.
- Resto (Many, 4 jefes, 15 enemigos, objetos; menos la burbuja, que debe verse translúcida):
  pulido automático leído de los lienzos reales — contorno selectivo (color vecino oscurecido,
  solo donde no había ya línea oscura) y luz arriba-izquierda / sombra abajo-derecha en el borde.
- Todo horneado en `DESIGN_DATA.art.sprites` (44 sprites); se reescribió solo la sección `art`
  y se verificó que niveles, historia y audio quedaran idénticos (deep-equal).
- `tileAtlas(theme)`: suelo (3 variantes de superficie y de relleno) y bloque pintados por tema.
- Tests: 27 → 30 (Omi gris oscuro en sus 7 cuadros, Omi panzón ≥14px, filas y paletas válidas).
- Verificado: capturas de título, diálogo, 5 mundos, Many y Escobón; estrés de 20 niveles sin
  excepciones; render ~0.2 ms de CPU por cuadro.

### 2026-10-20 — v18.1 · Fondos pintados (capas pre-renderizadas)

- Pedido: «mejora los fondos, están muy simples». Causa: `drawBackground` dibujaba cada cuadro
  siluetas semitransparentes (`hill` = triángulo, `tree` = triángulo, edificios = rectángulos):
  sin presupuesto para detalle y todo deslavado por el alpha.
- Nuevo sistema (`bgSet`/`bgDraw`/`bgEach` + constructores `buildHumble`…`buildCastle`): capas
  pintadas una vez por tema en lienzos de 384-768 px que se repiten sin costura (`pnoise`/`pfbm`
  periódicos, `wrapX` para objetos en el borde). Helpers: `gMountains` (ruido ridged, caras con
  histéresis y franja que se ensancha ladera abajo), `gCloud` (cada nube en su lienzo), `gOak`,
  `gPine`, `gHouse`, `bgSky` (bandas con trama Bayer 4×4 vía ImageData).
- La animación sigue por cuadro encima de las capas, anclada a posiciones que guarda el
  constructor (aspas, humo, antenas, neones, ventanas que parpadean, faroles, vitrales,
  antorchas, velas). Se respetó «Reducir efectos».
- Se retiraron `hill()` y `tree()` (sin usuarios). `cloud()` sigue (la usa el título).
- Verificado: capturas de los 5 mundos a 345 y 256 de vista, 27/27 tests, estrés de 20 niveles
  sin excepciones, render ~0.2 ms de CPU por cuadro (igual que antes).

### 2026-10-20 — v18.0 · Motor fluido (interpolación, escala entera) + control y muerte

Pedido: «mejorar jugabilidad y gráficos (animaciones, fluidez, rendimiento) respetando
diseño e historia». Nada de guion, elenco ni trazado de niveles. Backup previo en
`progress/backups/index.pre-v18.html`.

- **Diagnóstico con capturas reales** (Chrome headless vía playwright-core fuera del
  proyecto, viewport de MacBook 1512×982 @2x): escala 8.77 → costuras visibles entre
  tiles de suelo y píxeles de 8 y 9 de ancho. Además, sprites redondeados al píxel del
  juego contra tiles en posición fraccionaria = Omi temblaba ±3 px físicos contra el suelo.
- **`fitCanvas`**: lienzo = VIEW × `RS` (entero, ≥ pantalla) y CSS `image-rendering:auto`
  para reducirlo suave. `R(v)` redondea al píxel físico; reemplazó a `Math.round` en el
  dibujo del mundo (drawSprite, entidades, jefes, partículas, popups, fantasma).
- **Interpolación** (`ipSnap`/`ipBegin`/`ipEnd`): foto de x/y antes de cada paso;
  al dibujar se lerpea con `acc/STEP` y se restaura en un `finally`. Saltos >48 px no se
  interpolan. `snapDt` pega el dt al refresco exacto. El temblor de cámara usa
  `Math.random` (con `rand()` la tasa de refresco alteraba el RNG del juego).
- **Muerte en solitario** (`startDying`/`updateDying`/`respawnPlayer`): congelado 12
  cuadros, brinco y caída, iris centrado en `G.irisAt`. Co-op y demo conservan el corte
  inmediato. Guardas: `p.dead` en `hurtPlayerFor`, `spawnLevel` limpia `G.dying`, el
  callback del iris verifica que la muerte siga vigente.
- **Control**: corrección de esquina en `resolveY` (≤4 px, no en ?/ladrillo), apex con
  gravedad ×0.72 si se mantiene el salto y |vy|<1.2, pisotón con margen
  `max(6, min(vy+2, h·0.7))`, `overlapInset` para el daño (2 px enemigos, 1 disparos,
  3 jefes), cámara con `G.camLook` por velocidad y `G.camSnap`.
- **Bloques**: `bumpTile`/`bumpOffset` (brinco de 10 cuadros) derrota lo que esté encima.
- **Visual**: superficie de fluidos solo en la celda superior, calor y brasas en lava,
  degradado oscuro en pozos, cantos de precipicio, chapita del HUD, banderita animada,
  pez que sube al recogerlo, pasos según velocidad, respiración y derrape.
- **Verificado**: 27/27 tests; estrés de 20 niveles × 1500 pasos con entrada aleatoria
  (94 muertes, 9 game over, 0 excepciones); capturas de título, escena, mapa, Many, jefe,
  nivel completado, muerte, respawn, bloque, agua y lava; demo y pausa durante la caída.
  Coste de CPU por cuadro igual que antes (~0.2 ms).

### 2026-07-16 — v17.1 · Escenario en las escenas + menú de dificultad rediseñado

- **Fix del reporte del usuario** («tras darle que sí a la dificultad me quedo con el mismo
  fondo, nomás con el texto debajo, en vez de ver los personajes»): reproducido con el flujo
  real — no era un cuelgue: las escenas SIN nivel de fondo (la intro tras elegir dificultad,
  el epílogo) se dibujaban como un vacío casi negro (starsBg + velo) con solo la caja de
  diálogo, y los primeros beats son del narrador (sin retrato) — cero personajes en pantalla.
- **`storyStage()`**: esas escenas ahora son un escenario de teatro — cielo nocturno en
  bandas, colinas en escalones, suelo de pasto/tierra y el **reparto de la escena en pie**
  (orden de aparición, narrador excluido). Quien habla: alpha 1, botecito duro de 2px y
  flechita ▼ parpadeante; el resto: alpha 0.5. Los de la derecha se voltean hacia el centro.
  Many se dibuja a 48px (el coloso), jefes a 34, gatos y perrita a 28. El velo oscuro solo
  queda para las escenas CON nivel de fondo (ahí sí hace falta para leer).
- **`drawDiff()` rediseñada** (a pedido): dos carteles retro 110×112 con chapita colgada
  (mismo lenguaje que pausa/diálogos), viñeta de sprites — Normal: Omi + 3 pollitos +
  corazón + bandera de checkpoint; Difícil: Omi + Rey Rata con «+2» + bandera TACHADA — y
  los datos reales del modo en 3 líneas (los saqué del código: sin checkpoints, jefes +2 de
  vida vía `createBoss`, enemigos ×1.15 en `startLevel`). Selección: carta elevada 2px,
  chapita dorada y ▼ parpadeante. `G.hardClear` → insignia «COMPLETADO ✓» en el cartel.
  Las 6 líneas nuevas van por `T()` con sus entradas en `EN_TEXT` (+1 footer de controles);
  fuera las 2 claves viejas huérfanas de las descripciones vagas.
- Verificado en navegador: pantalla en ambas selecciones + con insignia, footer confirmado
  por lectura de píxeles (#8a82b0 en su franja), flujo completo DIFF→Enter→escena con el
  reparto en escena, intro (Omi solo) y manyKidnap (los 5). 23/23 tests.

### 2026-07-16 — v17.0 · Fuente pixel, guion acentuado, blips de voz y retratos con emociones

Cuatro mejoras de una tacada, dentro de los límites de siempre (historia y elenco
intactos): la estética no solo se conserva — se remata.

- **Fuente pixel propia** (`PXF7`/`PXF5` + `pxFontFor`/`pxGlyph`/`pxTextWidth`): Courier
  New era el ÚLTIMO elemento no-pixel en pantalla. Dos juegos de glifos a mano — 4×8 con
  minúsculas, acentos, ñ y ¿¡; 3×5 solo-mayúsculas para rótulos chicos (quita acentos
  solo ahí: no caben en 5 filas) — cacheados por glifo/escala/color y escalados SOLO a
  enteros: `<=7 F5x1 · 8-11 F7x1 · 12-15 F5x2 · 16-21 F7x2 · >=22 F7x3`.
  - `text()` conserva su firma (nadie más cambió); `wrapLine`/`wrapMeasure` y las 6
    medidas de UI pasan de `ctx.measureText` a `pxTextWidth` (monoespaciada: chars×avance).
  - Glifo desconocido → cae a Courier y se anota en `window._pxMiss` (así se cazó el
    único que faltaba: `^`, de la paleta del editor).
  - «Texto grande» ahora usa 16 (F7×2): con 11 habría quedado IGUAL que el normal (9 y
    11 comparten escala) y la opción de accesibilidad no agrandaría nada.
  - **Bug cazado en QA visual**: la 1.ª versión definía el avance ya escalado Y lo volvía
    a multiplicar por la escala — el logo «O M I» quedó despatarrado por toda la pantalla.
- **Guion y UI en buen castellano**: 158/180 beats corregidos (script `acentos.js` con
  regla de oro verificada por código: al quitar diacríticos y ¿¡, el texto debe quedar
  IDÉNTICO — ni una palabra cambia), + 89 pares de UI (clave de `T()`, entrada de
  `EN_TEXT`, arrays dinámicos y `A11Y_STATE` cambian JUNTOS, con el test de i18n de red)
  + 21 rezagados de un barrido posterior (hints de nivel, créditos, sound test).
  Única corrección de palabra (typo real): «Liberalo a Vale» → «Libérala, a Vale».
  Re-verificado: 720 combinaciones de diálogo, 0 desbordes, caja fija única de 49px.
- **Blips de voz** (`VOICE` + `voiceBlip`, enganchado en `startScene`/`sceneAdvance`, que
  antes sonaba el genérico `menuMove`): 2-5 «sílabas» según el largo del beat, tono por
  personaje (Many 110Hz sierra, Nikky 523Hz cuadrada, narrador un tic de 660Hz), vibrato
  determinista (mismo beat = mismo murmullo). Va por `tone()` → `sfxGain`: volúmenes,
  «Sonido: NO» y `M` mandan sin una línea extra.
- **Retratos con emociones** (`mood` en los beats de `DESIGN_DATA` — datos, no parche):
  112 beats anotados (alegría/pena/enfado/sorpresa). El retrato bota/tiembla/se
  hunde/salta (con clip para no salirse del marco) y `drawMood` dibuja la insignia de
  época a puro `fillRect`: destello dorado que parpadea, lágrima que resbala y se queda,
  vena manga, «!». El narrador no tiene retrato: sus beats no llevan mood.

**Verificado**: 58 renders (todas las pantallas × CRT on/off) sin errores ni glifos
faltantes; 315 cuadros de juego+escena completa sin excepciones; espécimen de la fuente
a 3 escalas; osciladores por personaje contados en el grafo de audio real; 23/23 tests;
0 errores en consola. `package.json` → 17.0.0.

### 2026-07-16 — v16.4 · epilogo100 horneado + FIN del barrido retro

- **`epilogo100` a `DESIGN_DATA`**: era el último parche vivo (`SCENES.epilogo100 = [...]`
  en la sección v11) — el hallazgo que v16.1 dejó «pendiente de decidir». Horneado con
  verificación deep-equal beat a beat contra el parche original, y +2 tests: ninguna
  mutación `SCENES.x=` fuera de `applyDesign` (el test viejo solo buscaba los tres
  nombres de v15) y el epílogo debe existir en los datos con sus 12 beats. 21→23 tests.
- **Barrido retro terminado** (lo que v16.1-16.3 no alcanzó):
  - `starsBg`/`menuSky` — el degradado morado que aún pintaban ~14 pantallas secundarias —
    ahora cuantizan el cielo en **bandas duras** (`mixHex`, como el título); la luna pasa
    a `pxCircle` sin halo radial y las colinas a escalones de 8px.
  - `uiCard` → marco duro + interior plano (fuera el abombado, el brillo y el halo
    pulsante); `drawHUD` → barra plana con filo duro; barra de jefe → relleno PLANO por
    tramo de vida con muescas (fuera degradado, clip y esquinas); barra de progreso,
    chip de combo, rótulo DEMO y filas de Logros → `fillRect`/`pxBoxShape`; toast de
    logros → `retroPanel`; Game Over y Victoria pierden sus resplandores radiales
    (rectángulos concéntricos duros).
  - **Código muerto fuera**: `panel()` y `rrect()` se retiraron — cero usuarios tras el
    barrido. Las únicas curvas que quedan son los iconos de medalla (decisión de v16.3).
- Verificado en navegador: 12 pantallas + HUD + barra de jefe capturadas; el «rectángulo
  blanco» sospechoso en 1-1 resultó ser el agua nadable del nivel, no un bug. 23/23 tests.

### 2026-07-16 — v16.3 · Menú, tarjeta de nivel y Mundos (cierra el barrido retro)

- **Menú principal**: usa `titleSky()` (el mismo cielo del título: al pulsar Enter no hay
  salto de escena) + `retroPanel` con las opciones. El panel **no es decorativo**: sobre un
  cielo claro, el texto claro de siempre no se leería.
- **Tarjeta de nivel** (`drawIntro`): fondo = el cielo del mundo al que entras en **bandas
  duras** (`mixHex` nuevo para interpolar los dos colores de `THEMES[x].sky`), datos en un
  cartel con chapita `MUNDO n`. Fuera el halo radial dorado detrás del id.
- **Mundos**: el mapa era de v16.0, **anterior al barrido retro**, y arrastraba degradados por
  banda y nodos con `ctx.arc` (antialiaseados). Ahora bandas duras, `pxCircle` para los nodos,
  aro de selección que parpadea (`Math.floor(G.t/8)%2`) en vez de crecer con un `sin`, y
  chapitas para el número de mundo.
  - **Iteración**: la primera versión quedó recargada — los `drawMedalIcon` a 4px eran papilla
    y se pisaban con el nodo. Se cambiaron por **tres cuadritos** (oro = ganada) y los iconos
    legibles se movieron al pie, junto al mejor tiempo.
- **«Fantasma del mejor tiempo» → menú principal de Opciones**. El usuario pidió «la opción de
  desactivar ver mi anterior run» creyendo que no existía: existía desde v10, pero enterrada
  en «Más ajustes». No se duplicó — se **movió**. `dh` de Opciones bajó de 14 a 13 porque con
  13 filas la última chocaba con el pie. Verificado de punta a punta: con la opción en NO,
  `spawnAndPlay` ya no carga fantasma; en SÍ, sí.

**Verificado**: 57 renders (todas las pantallas × CRT on/off, INTRO en los 5 mundos + misión +
modo difícil, jugador nuevo sin stats, pausa en sus 4 opciones). 21/21 tests.

### 2026-07-16 — v16.2 · Pausa, nivel completado y fondo del título (pixel-art)

Continuación de v16.1 y misma causa raíz: `panel()`, `uiSelBox()` y `screenTitle()` pintan
degradados, esquinas redondeadas **suaves** y glow — lenguaje de UI moderna sobre pixel-art.

- **Aclaración importante del usuario**: con «el menú» se refería al de **`Esc` (pausa)**, no
  al principal. Y del título solo el **fondo**: «los gatitos y perritos están bien y no quiero
  que los quites».
- **`uiSelBox` y `screenTitle` arreglados en origen**: los comparten ~15 pantallas, así que
  cambiarlos ahí arregla Opciones, Tienda, Extras, Logros… de una vez y deja un solo lenguaje.
  Selección = marco dorado duro + fondo plano. Título = barra sólida (antes un degradado que
  se desvanecía a los lados).
- **`retroPanel()` nuevo**: caja retro **oscura** (marco claro, interior oscuro, estilo SMB3).
  La de los diálogos (`retroBox`) es de papel crema — cegaría al pausar a media partida.
- **Pausa y nivel completado**: ambos con `retroPanel` + chapita colgada del borde (dorada /
  verde). El alto se **calcula** del contenido; la primera versión dejaba 18-24px de vacío
  abajo, corregido midiendo dónde acaba de verdad la última fila.
- **Fondo del título**: bandas de color duras (`#5c94fc`, el azul de SMB), `pxCircle` y
  `stepHill` nuevos (círculo y colina a cuadros, sin antialias), nubes chunky con panza
  sombreada, suelo con la paleta real de `THEMES.humble`, castillo en el horizonte.
  El reparto ahora se ancla a `TITLE_GY` en vez de a números sueltos: al bajar el suelo de
  150 a 172 (un tercio de la pantalla era tierra marrón vacía) nadie quedó flotando.
  Los nombres del reparto se aclararon: ahora caen sobre tierra, no sobre morado.

**Verificado**: 53 renders (todas las pantallas × CRT on/off, pausa en sus 4 opciones y
confirmando, nivel completado con/sin medallas y con salida secreta, las 2 páginas de
Estadísticas). 21/21 tests. Dos sustos que resultaron ser artefactos de la prueba, no bugs:
`newMedals` es un array (no un objeto) y `PLAYING` sin `spawnAndPlay` no tiene `G.map`.

### 2026-07-15 — v16.1 · Caja de diálogo pixel-art (estética Mario retro)

El usuario: «no está mal, pero siento que no va con la estética del juego». Tenía razón y
el porqué era concreto: `panel()` pinta degradado morado, esquinas redondeadas **suaves** y
glow — lenguaje de UI moderna encima de un juego de pixel-art. Además la caja medía
`VIEW_W-16`: todo el bajo de la pantalla.

- **Cómo se dimensionó**: primero medí el guion (no a ojo). 180 diálogos, la línea más larga
  son **34 caracteres** y **ninguno pasa de 3 líneas** (131 de 180 tienen exactamente 3).
  Con eso la caja sale de **236×49** (antes 370×66) y el texto entra sin partirse.
- **Tamaño fijo, a propósito**: se probó calcularlo por diálogo (más pequeño aún), pero una
  caja que cambia de ancho en cada frase marea. Ancho fijo y alto fijo a 3 líneas (el máximo
  del guion); solo crece si «Texto grande» obliga a partir una línea. Verificado: los 180
  diálogos dan **un único tamaño** — la caja nunca salta.
- **Pixel-art de verdad**: esquinas **achafladas con dos `fillRect`** en vez de un path
  (`pxBoxShape`): sin diagonales antialiaseadas, los píxeles quedan limpios. Bisel de 1px
  (luz arriba/izquierda, sombra abajo/derecha), sombra dura sin blur, papel crema `#f7efd5`,
  contorno `#141230`, texto oscuro **sin sombra** (la sombra es truco para texto claro sobre
  fondo vivo; sobre papel solo emborrona). Chapita de nombre colgada del borde y triangulito
  de «sigue» dibujado píxel a píxel.
- `wrapMeasure()` nuevo: como `wrapLine` pero solo mide. Hace falta saber cuántas líneas
  salen **antes** de dibujar la caja, para darle el alto exacto.
- **Verificado**: los 180 diálogos reales × vista 256/416 × texto normal/grande = 0 desbordes
  (ni por la derecha, ni por abajo, ni caja fuera de pantalla). Casos vistos en pantalla:
  personaje con retrato, **narrador sin retrato** (21% del guion: 36 de 180 beats), texto
  grande y el aviso «Esc: saltar».

**Hallazgo aparte (no tocado)**: al contar los diálogos salió que Node veía 168 y el
navegador 180. La diferencia son los 12 beats de `epilogo100`, que **no está en
`DESIGN_DATA`**: lo añade `SCENES.epilogo100 = [...]` en la línea ~8508, y como
`SCENES = d.story.scenes` es una *referencia*, el parche muta los datos al arrancar. Es
exactamente el patrón que v15 desterró («si algo parece necesitar un parche que reescriba
los datos al arrancar, ese parche está mal»); el test de v15 no lo pilla porque solo busca
los tres nombres viejos (`addMusicV7`/`addStoryV9`/`addEnemiesV6`). Consecuencia: quien
edite `DESIGN_DATA` a mano nunca verá el epílogo. Pendiente de decidir con el usuario.

### 2026-07-15 — v16.0 · Las 5 de atmósfera (ambiente, hit-stop, mapa, demo, CRT)

Cinco funcionalidades pedidas por el usuario de una tacada. Nada de historia, elenco ni
diseño de niveles: todo es capa de presentación y sensación.

- **Ambiente por mundo** (`AMB_BED` + `updateAmbience`, llamado desde `loop`): un
  `BufferSource` de ruido en bucle (2.5s) por un `BiquadFilter` distinto en cada mundo —
  la ciudad es un **highpass 1250** (lluvia), el castillo un **lowpass 260** (sala enorme),
  la montaña un lowpass cuyo corte **se abre con cada ráfaga**. Más eventos sueltos
  (grillos/pájaros/truenos/goteras) con temporizador propio.
  - **Decisión de ruta**: `eventos y lecho -> ambGain -> sfxGain`. Colgarlo de `sfxGain` hace
    que «Vol. efectos», «Sonido: NO» y la tecla `M` lo gobiernen **sin una línea extra**.
    Hay un test que lo fija: si alguien lo conecta a `master`, el mute deja de silenciarlo
    y no salta ningún error.
  - `ambGain` = ducking de pausa · `ambBed` = volumen del lecho (separados, para que el
    volumen de los eventos no dependa del del lecho).
  - `setAmbience` **no fija `ambTheme` si `actx` aún no existe** (el audio nace al primer
    toque del usuario): así reintenta al cuadro siguiente en vez de quedarse mudo para
    siempre. Verificado: 200 cambios de mundo → 1 sola fuente viva, sin fugas.
- **Hit-stop**: `update()` devuelve `false` mientras `G.hitStop>0`, y el bucle **solo limpia
  la entrada si de verdad simuló**. Ese detalle es el que evita que el congelamiento se
  coma la pulsación del jugador. 3 cuadros al pisar (a distancia no congela: cortaría el
  ritmo de los combos), 7 al golpear a un jefe, 12 + `zoomT` al vencerlo. El zoom va dentro
  del `save/restore` del mundo, así el HUD no se deforma; la curva sube a 1.045 y **vuelve a 1**.
- **Mundos = mapa**: 5 bandas con el cielo de cada mundo (reusa `THEMES`), siluetas
  procedurales, caminito de puntos y Omi en el nodo elegido. Se conservan `idx = w*4+l` y
  los `uiBtn`, así que teclado/mando/táctil no cambian. Los nodos van a **+24 de la banda**
  (no +22): con 34px de banda y un sprite de 16, a Omi le sobresalía la cabeza por el filo
  y parecía plantado en el suelo del mundo anterior.
- **Modo demo (attract)**: el fantasma del mejor tiempo **no servía** — guarda solo x/y/face
  y solo existe si ya batiste tu récord, o sea que el jugador nuevo (el único al que un
  attract mode debe enganchar) no vería nada. Así que lo juega un **bot** que lee los tiles
  de enfrente: completa 1-1 en ~266 cuadros sin morir. Salidas: cualquier tecla, muerte,
  meta, atasco (120 cuadros sin avanzar) y tope de 1500 cuadros.
  - **Riesgo encontrado y cerrado**: el bot LLEGA a la meta. Hoy no ensucia nada solo porque
    el demo se corta al entrar en `CLEAR`, justo antes de que se guarde — un orden frágil.
    Además del snapshot en memoria (`_demoBak`), `writeSave`/`saveAuto`/`clearAuto` llevan
    `if (G.demo) return;`. Con test. Sin eso, un cambio futuro que adelante el guardado
    pisaría el "Continuar" del jugador, en silencio.
- **Filtro CRT** (`drawCRT`, al final de `render`): scanlines + rejilla + viñeta + esquinas,
  cacheado en un canvas aparte que solo se rehace si cambia `VIEW_W`. La curvatura es
  **simulada**: deformar de verdad pediría redibujar línea por línea cada cuadro.

**Verificado en navegador**: grafo de audio real por los 5 mundos, eventos y su gateo por
«Reducir efectos», ducking, fugas de nodos, hit-stop (congela el mundo y **no** se come la
entrada), zoom, derrape, demo entero (arranca en el cuadro 600 exacto, juega, restaura
kills/peces/banco/unlocked/logros), guardado bloqueado incluso forzándolo, y **46 renders**
de todas las pantallas × CRT on/off sin un fallo. Tests: 19 → **21** (los 2 nuevos se
verificaron rompiendo el código a propósito: fallan; al restaurar, pasan).

### 2026-07-15 — v15.1 · Mapa de calor de muertes (instrumento para el balance)

El Hito 6 lleva versiones diciendo «pendiente: playtest fino de balance por nivel».
Esta versión no balancea nada todavía: construye el **instrumento de medición** para
hacerlo con datos reales en vez de a ojo.

- **Registro**: cada muerte en la aventura normal (`recordDeath` en `hurtPlayerFor`)
  suma en su cubeta — el nivel se divide en **24 tramos** de inicio a meta y se guarda
  en `STATS.deathMap[levelId]`. Tamaño fijo y diminuto (24 enteros por nivel), así el
  **código de exportar partida no engorda** aunque mueras mil veces.
- **Filtro**: los extras (`specialMode`: daily/rush/practice/bonus/custom) y el modo
  espejo **no cuentan** — distorsionarían el mapa (mismo criterio que el fantasma del
  mejor tiempo). Co-op y modo Difícil sí cuentan (son la aventura).
- **Lectura**: Estadísticas ganó una **página 2 «Muertes por nivel»** (←/→ o tocar el
  botón; el tap sintetiza un "enter", hay que consumirlo para no salir al menú): los
  8 niveles más mortales ordenados, cada uno con su **franja de calor** (inicio → meta,
  más caliente = más caídas en ese tramo) y su total.
- Migración: los saves viejos reciben `deathMap:{}` gratis vía `Object.assign(defaultStats(), …)`.
- i18n: 6 cadenas nuevas en `EN_TEXT` (el test de traducciones las exige).

Con esto, la próxima pasada de balance se hace así: jugar la aventura (o dársela a
probar a alguien), abrir el mapa, y atacar los 2-3 tramos que concentren caídas.

### 2026-07-14 — v15.0 · Aplanado de datos, tests y accesibilidad

Versión **de fontanería**: no cambia ni una coma de la historia, ni el elenco, ni el
diseño de un solo nivel. El estado de arranque del juego es **idéntico** al de v14
(verificado estructura por estructura). Lo que cambia es que ahora se puede seguir
desarrollando sin miedo.

**El problema que se arregló (era el grave).** `DESIGN_DATA` decía una cosa y el juego
jugaba otra. Tres parches se aplicaban al arrancar y reescribían los datos en memoria:

| Parche | Qué reescribía | Riesgo |
|---|---|---|
| `addStoryV9` | Metía la escena `manyKidnap` (que **no existía** en los datos) y el final con Many | El `ending` horneado acreditaba solo al Rey Rata: un final **viejo y equivocado** |
| `addEnemiesV6` | Convertía ratones en ranas/murciélagos/muñecos/fantasmas por mundo | Los datos decían `"mouse"` casi en todos lados: la fauna real no estaba escrita |
| `addMusicV7` | Sobrescribía los 9 temas | La banda sonora de los datos no era la que sonaba |

O sea: **el juego de verdad vivía en los parches**, y cualquiera que "limpiara" el archivo
confiando en `DESIGN_DATA` borraba el final y la fauna sin que saltara un solo error.

**Qué se hizo.** Se ejecutaron los parches originales tal cual en un sandbox (no se
reimplementó la lógica: cero riesgo de traducir mal) y se horneó el resultado dentro de
`DESIGN_DATA`. Después se borraron los tres parches. Verificación: `LEVELS`, `SCENES`,
`WORLD_INFO`, `MUSIC`, `SCENE_BEFORE`, `sfx` y `art` dan **deep-equal** contra v14.

**Lo demás:**
- **Des-minificado**: la línea 112 era **una sola línea de 43.761 caracteres**. Por eso v14
  necesitó un aplicador de parches en Node en vez de ediciones normales. Ahora los datos se
  editan a mano y se revisan en un diff.
- **19 tests** (`pnpm test`, sin dependencias, usa `node:test`). Cada uno nació de un bug
  real. Se validaron con mutación: se rompió a propósito cada invariante y el test cayó.
- **Accesibilidad**: `aria-label` en todos los botones, lienzo descrito, región viva que
  anuncia pantalla/nivel/vidas, foco visible. Honestidad: **no** vuelve el juego jugable a
  ciegas (es un plataformas de canvas); arregla la orientación, que antes era cero.
- **Red de seguridad de errores**: `window.onerror` + `unhandledrejection`. El bucle ya se
  protegía solo, pero lo que reventaba **antes** de arrancar dejaba pantalla negra y nada más.
- **Bug de i18n**: `T("PARTIDAS")` no tenía entrada en `EN_TEXT` (único fallo de 159
  llamadas), así que en inglés esa pantalla se quedaba en español. Hay test que lo cuida.
- **Código muerto**: fuera el fallback de 3 niveles y 3 escenas que `applyDesign` pisaba
  siempre (su `ending` decía "Gracias por jugar." — otro final fantasma).

**Regla nueva:** los datos del juego se editan **directo en `index.html`**. Si algo necesita
un parche en el arranque, ese parche está mal: va en los datos. Hay un test que falla si
`addMusicV7` / `addStoryV9` / `addEnemiesV6` reaparecen.

**Sigue pendiente (a propósito):** el playtest fino de balance por nivel (Hito 6) y las
mecánicas infrautilizadas — corazones/vidas extra sólo aparecen en 5 de 20 niveles, movers
en 6, resortes en 7. Son decisiones de diseño y balance: tocarlas sin jugar sería empeorar
un juego que ya está equilibrado.

### 2026-06-02 — Setup
- Leído y entendido el juego original (1091 líneas, un solo archivo).
- Backup en `progress/index.original.html`.
- Plan aprobado por el usuario. Decisiones: 5 mundos, todas las mecánicas, solo Omi jugable.

### 2026-06-02 — Construcción
- Workflow de diseño (10 agentes) → historia + 20 niveles + audio + arte + enemigos + QA.
- Reescrito el motor por secciones (input, audio chiptune, partículas, física con bloques/
  plataformas/peligros, power-ups, 6 enemigos, 5 patrones de jefe, menús completos, render
  con parallax/animaciones, transiciones).
- Inyectados y saneados los datos (4 arreglos: 3 enemigos sobre huecos, 1 mover vertical).
- Verificado en preview: título, menú, selección de mundos, intro, los 5 temas de mundo,
  pelea de jefe (escobón recibe daño), power-ups, lanzar estambre, ?-bloque, pisar enemigos,
  meta→siguiente nivel, daño por lava/pinchos, pausa. Sintaxis JS OK, 0 errores en consola.

### 2026-06-02 — Pantalla completa robusta
- Reescrita `toggleFullscreen`: intenta la API real con todos los prefijos (`requestFullscreen`/
  `webkit`/`moz`/`ms`), bloquea orientación horizontal en móvil (best-effort), y maneja el
  rechazo de la promesa.
- Respaldo **modo inmersivo por CSS** (`body.immersive`) para cuando el navegador bloquea la
  API (iframe del preview, iOS Safari): maximiza el lienzo, pone fondo negro y oculta la barra
  de ayuda. El botón ⛶ alterna ⛶↔✕ y se sincroniza con `fullscreenchange`.
- Activable con tecla **F**, botón **⛶** y la opción "Pantalla completa" del menú.

### 2026-06-06 — v3.0: Many, el villano final
- Nuevo jefe **Many el Coloso** (san bernardo gigante, el triple que Nikky): sprite pixel-art,
  `createBoss("many")` (hitbox 42×36, 7 HP, lento), `BOSS_AI.many` (pisotones con ondas de choque,
  embestidas pesadas, se enfada a media vida) y dibujo a escala 2× en `drawBoss`.
- **2.ª fase del jefe final** sin nivel nuevo: al vencer al Rey Rata en 5-4, `afterBossFlow` lanza la
  escena `manyKidnap` (Many secuestra a Nikky) y `spawnManyPhase()` lo hace aparecer en la misma arena.
  Al vencer a Many → final reescrito (Omi salva a Nikky, reencuentro). Escenas inyectadas tras
  `applyDesign` (no se tocó el `DESIGN_DATA` minificado). Presagio agregado a `finalRatking`.
- **Menú de inicio mejorado**: Many en el reparto, nuevo fondo `menuSky` (luna, castillo en silueta,
  colinas, estrellas en capas) y se quitó la barra de controles `#hint` en menús/historia (solo aparece
  jugando, vía `body.menu`). Fuentes/colores del texto sin tocar (a pedido del usuario).
- Construido con un mini-workflow (5 agentes): 2 sprites candidatos + juez, diálogos y parámetros de combate.
- Verificado en preview: sintaxis OK, 0 errores; pelea de Many (pisotón/embestida/enfado) sin excepciones,
  retrato y escena correctos, título nuevo y barra de controles oculta en menús.

### 2026-06-08 — v4.0: combos, economía de peces, medallas, accesibilidad
- **Diseño con workflow multi-agente** (7 agentes): 6 diseñaron en paralelo (solo lectura) una mejora
  cada uno + 1 integrador que fusionó save/menús y escribió `progress/v4-impl-plan.md`. La
  implementación la aplicó el hilo principal **secuencialmente** (un solo archivo, sin git → sin
  worktrees), verificando en preview.
- **Mejoras**: (1) **combos** de pisotón con tabla de puntos + 1UP y subsistema `G.popups`
  (`spawnPopup/updatePopups/drawPopups`); (2) **peces→vida** cada 100 vía `awardCoin` (embudo único)
  + **Tienda** (estado `SHOP`, `shopItems/shopActivate/drawShop`) con skins (tinte `source-atop`
  cacheado en `tintedSprite`) y +1 vida máx; (3) **medallas + mejor tiempo** por nivel (`levelStats`
  en save, `computeMedals/saveLevelStats/drawMedalIcon`), en CLEAR y MUNDOS; (4) **accesibilidad**:
  «Reducir efectos» (`audioSettings.reduceFx`) que gatea sacudida y flash en `drawWorldFrame`;
  (5) **rendimiento**: culling de enemigos lejanos (`ENEMY_CULL_MARGIN`); (6) **pulido**: frame de
  caída, guard de `stepTime` tras Game Over, código muerto.
- **Desviaciones del plan del integrador** (decisiones de ingeniería; por eso el código difiere de
  `v4-impl-plan.md`):
  - **Clave de save SIN bump** (`omi_save_v3`): `Object.assign(defaultSave(),s)` ya migra; subir a v4
    habría borrado el progreso del usuario.
  - **Descartado el pre-render de tiles** (perf-B): en pantalla Retina (dpr≥2) una caché a resolución
    de vista se ve pixelada y hacerla dpr-correcta es frágil para un beneficio ínfimo. Solo culling.
    → Menú Opciones queda en **6 filas** (sin «Rendimiento»).
  - **Skins CON tinte visible** (el plan lo había cortado): `tintedSprite` cachea una copia tintada
    por sprite+color (source-atop sobre un lienzo del tamaño del sprite, no sobre el canvas → sin
    recuadro).
  - **`maxLives` capado a 6** (combos y tienda) + pez del HUD con `x` dinámico, para no desbordar la
    fila de pollitos.
  - **`levelCoinTotal` excluye ladrillos-moneda** (en grande el ladrillo se rompe sin soltar moneda →
    la medalla «todas las monedas» sería inalcanzable).
- Verificado en preview: 0 errores en consola; combos/popups, 100→1UP, medallas en CLEAR y MUNDOS,
  Tienda (comprar/equipar + tinte), «Reducir efectos» y título v4.0. `node --check` del script OK.

### 2026-06-09 — v5.0: gráficos, historia y arreglos
- **Gráficos** (sección 17, todo procedural, gateado por «Reducir efectos» donde aplica):
  `drawBackground` rediseñado por tema — humble: sol con halo + tejados en silueta + 2 capas de nubes;
  park: bosque lejano + hojas flotantes; rain: ventanas encendidas deterministas + relámpago cada ~8.7s;
  snow: aurora de 3 bandas + cumbres nevadas + nieve con deriva sinusoidal; castle: estandartes que
  ondean + brasas ascendentes + niebla baja. `drawTile`: moteado determinista del suelo (blanco en nieve),
  briznas de pasto (humble/park), chispas en nieve; lava/agua con 2.ª onda + burbujas (solo celda
  superior). `drawPlayer`: la estrella tiñe el sprite con `tintedSprite` ciclando 4 colores (parpadea
  al acabarse, starT<90) en lugar del rectángulo translúcido. `drawEntities`: halo radial pulsante en la
  META, destello periódico en peces. `drawHUD`: barra de jefe 90px con borde, muescas por HP, color por
  porcentaje (rosa→naranja→rojo) y flash al recibir daño. `drawWorldFrame`: viñeta radial sutil.
  `drawTitle`: logo en 3 capas (sombra/dorado/brillo recortado) + estrella fugaz cada 5s + v5.0.
- **Historia** (IIFE `addStoryV5` post-`applyDesign`, sin tocar `DESIGN_DATA`): hilo de las **cartas**
  (intro reescrita con la carta chamuscada; carta íntegra de Vale en la nieve) y **presagio de Many** en
  los 5 mundos (Búho `splice(3)`, Rey Rata 3-4, Copo `splice(3)`, carta del M4, Rey Rata final). Escenas
  nuevas `bossRatking3` (índice 11) y `world4intro` (índice 12) añadidas a `SCENE_BEFORE`. `manyKidnap`
  con motivo (Many nunca recibió cartas; él ordenó quemarlas) y `ending` con cierre del motivo (Many
  cartero) + callback de Vale en `valeFreed` (se las sabe de memoria).
- **Arreglos**: (1) `lifeBonus` persistente en el save (la compra «+1 vida máxima» se perdía al
  reiniciar partida) + helper `baseMaxLives(withNikky)` usado en Jugar/Continuar/Mundos/unlockNikky,
  tope de compra por `lifeBonus>=3 || maxLives>=6`; (2) `G.elapsed` contador real de segundos por nivel
  (antes `LEVEL_TIME - G.time` se corrompía cuando el tiempo llegaba a 0 y se recargaba) usado en
  medallas/mejor tiempo/CLEAR; (3) HUD: iconos power/Nikky desde x=148 y sin texto «2x» (pisaban el
  temporizador); (4) `G.treats`/`G.coinToLife` se resetean al empezar partida (Jugar/Continuar/Mundos);
  (5) fila de pollitos de `drawIntro` centrada con la misma n del bucle (hasta 6); (6) eliminada línea
  muerta en `hazardCheck`.
- Clave de save sin bump (`omi_save_v3`): `lifeBonus` entra por `Object.assign(defaultSave(), s)`.

### 2026-06-09 — v6.0: animaciones de salto + 4 enemigos nuevos
- **Salto** (`updatePlayer`/`drawPlayer`): squash&stretch **continuo** mapeado a `vy` (antes 2 escalones),
  sprite nuevo `SPR.omi_fall` (paleta del arte horneado; frames jump/fall separados por `vy<0.4`),
  **mortal del doble salto** (`p.spinT`, constante `SPIN_T=14`: vuelta 2π con 2 estelas gateadas por
  `reduceFx`), **plastazo al aterrizar** (`p.landT`, `LAND_SQUASH_T=7`, dispara con `landVy>2.2`),
  inclinación aérea (`rot=clamp(vx*face*0.05)`), trotecito al caminar y frame `omi_hurt` con `inv>72`.
- **Enemigos nuevos** (sprites 2-frames hechos a mano en sección 3 + IA en `updateEnemies`):
  `frog` (espera `hopT`, brinca hacia el jugador a <150px, anticipa agachándose), `bat` (estados
  hover/swoop/rise; pica a <78px si estás debajo; al crearse sube si quedó dentro de un sólido),
  `snowman` (estático, `enemyShots` con `grav:0.21 + bounce + snow:true` dibujadas como bola blanca;
  telegrafía con `e.near && shootT<26`), `ghost` (`e.shy = el jugador lo mira` → se tapa los ojos,
  alpha 0.45 e **incorpóreo** — `overlap` gateado; persigue a 0.55px/f atravesando paredes).
- **Animación de TODOS los enemigos** (`drawEnemy` reescrito con transforms ancladas al centro-abajo +
  `enemySprite(e)` factorizada): ratón trota/bota, volador aletea (escala Y), escoba anticipa el brinco,
  lanzador/muñeco se inflan + **destello blanco** (`tintedSprite("#fff")`) antes de disparar, pinchudo
  respira, caparazón deslizando **gira** (`e.spin` acumulado, rotación sobre su centro).
- **Restos de derrota** (`G.fx` + `spawnDeadEnemy/updateFx/drawFx`): pisotón = sprite aplastado que se
  desvanece; estambre/estrella/caparazón = sale volando **patas arriba** girando. `updateFx` corre
  dentro de `updateParticles` (cubre PLAYING/BOSS/bossWin/CLEAR sin tocar el despachador).
- **Población de niveles** (IIFE `addEnemiesV6` post-`applyDesign`, sin tocar `DESIGN_DATA`): convierte
  fauna existente en posiciones ya saneadas — M2: ratones pares→ranas; M3: cada 3.º ratón→murciélago
  (sube 3 tiles); M4: cada 3.º ratón→muñeco; M5: ratones pares→fantasmas y voladores→murciélagos +
  1 fantasma extra cerca de la meta (flota, sin riesgo de huecos). Mundo 1 queda como tutorial puro.
- **Limpieza**: enemigos que caen a un pozo mueren a `y>VIEW_H+70` (antes caían para siempre).
- Verificado en preview (0 errores, `node --check` OK): rana brincando, picada del murciélago, bola en
  arco del muñeco, fantasma que persigue 49.5px y se congela al mirarlo (0px), pisotón/estrella con sus
  dos restos, plastazo de aterrizaje, mortal con estelas y 900 cuadros de estrés en 5-2 sin excepciones.
- Save intacto (sin bump); versión en título → **v6.0**.

### 2026-06-09 — v7.0: pantalla completa real, Esc+partidas, banda sonora nueva
- **Vista panorámica** (`VIEW_W` ahora es `let` dinámico): `fitCanvas` calcula
  `VIEW_W = clamp(224·aspecto, 256, 416)` (416 = arena de jefe de 26 tiles, nunca se ve más allá
  del nivel) y fija el tamaño CSS del canvas para llenar la ventana sin distorsión (letterbox solo
  en ventanas verticales). Fondos parallax con `NREP(sp)` (repeticiones según ancho), sol/luna/
  castillo del cielo de menú anclados a `VIEW_W`, y menús (título, principal, opciones, tienda,
  pausa, WIN) centrados con offset `ox=(VIEW_W-256)/2` o `VIEW_W/2`.
- **Sin barra de controles**: eliminado `#hint` (HTML+CSS) y el toggle `body.menu` de `render()`.
- **Esc = menú de pausa** en PLAYING/BOSS (`justPressed.back` → `G.paused=true`). Pausa con 4
  opciones: Continuar / **Guardar partida** / Reiniciar nivel / Menú principal (este último ahora
  hace `writeSave()`).
- **Partidas (3 ranuras)**: `omi_slot_1..3` con snapshot `{level,lives,maxLives,score,treats,
  coinToLife,hasDouble,date}` + `readSlot/saveSlot/deleteSlot/loadSlot`. Estado nuevo `SLOTS`
  (`G.slotMode` "save"|"manage", `G.slotReturn` para volver a la pausa o al menú, `G.slotConfirm`
  para confirmar borrado). Guardar: desde pausa (flash «GUARDADA!»). Cargar/borrar: ítem
  **«Partidas»** del menú principal (Enter carga vía `showIntro`, X borra con confirmación;
  cargar hace `unlocked=max(unlocked,level)` + `writeSave`).
- **Música v7** (IIFE `addMusicV7` sobre `MUSIC`, sin tocar DESIGN_DATA): 9 temas re-compuestos
  estilo plataformero clásico (originales). Motor: `voiceTimbre` ahora recibe la **duración real
  de la nota** (legato/staccato), arp como square suave, batería NES por **corcheas**
  (bombo s0/s3 con síncopa, caja s2/s6, hat abierto s7) **enrutada a `musicGain`** (antes la
  percusión colgaba de `sfxGain`), y `drums:"on"|"soft"|"off"` por tema (vals nieve=soft,
  gameover=off). Ayudantes por compás (`oom/walk/drv/off`) + validador de tiempos por voz
  (las 9 pistas suman parejo: 32/16/24/8 beats según tema).
- **SFX nuevos** (en `SFX_DEFAULT`, los horneados no los pisan): `land` (aterrizar fuerte),
  `bump` (tope con bloque: ?-block, ladrillo chico y sólidos — antes mudos o con "stomp"),
  `frogHop`, `batSwoop`, `ghostBoo` (al empezar a perseguir, cooldown 140f), `snowThrow`,
  `star` (jingle propio), `hurry` (T=100 en `stepTime`) y **combo con tono ascendente**
  (`awardCombo`: `520·1.13^n` + quinta).
- Verificado: `node --check` OK, validador musical OK (ver bitácora), preview sin errores.

### 2026-06-09 — v7.1: los jefes ya no caen al agua de la arena (pelea imposible)
- **Bug (preexistente, reportado por el usuario en 3-4)**: `bossGroundMove` no chequeaba huecos.
  En 3-4 hay un pozo de agua (tiles 12-13, columnas `T_LAVA` sin fondo) y el Rey Rata nace en
  el tile 16 caminando a la izquierda → caía al pozo a los ~2 s y la pelea no podía terminarse.
  Peor en 5-4: nace en `0.62*28 = tile 17.36`, EXACTAMENTE sobre el pozo 17-18 → caía al nacer.
- **Arreglo en 3 capas** (sección 13):
  1. `createBoss`: valida el piso del spawn — corre la X por tiles (±8) hasta que TODAS las
     columnas bajo el cuerpo tengan sólido en la fila de piso. El Rey Rata final pasó de 17.36
     → 15.36. Guarda `b.homeX` (puesto seguro). Excluye al búho (vuela).
  2. `bossGroundMove`: media vuelta al borde de hueco/agua (mismo chequeo que los enemigos),
     solo para jefes chicos (`b.w<=24`); Many (42px) puentea los pozos de 2 tiles por ancho
     y frenarlo cortaría su embestida.
  3. `updateBoss`: red de seguridad — si `b.y > VIEW_H+40` (brinco que cae dentro del agua),
     reaparece cayendo desde `y=-40` en `homeX`, con `inv=24`, corta `mode:"charge"` y resetea
     `slam`. Así la pelea SIEMPRE puede terminarse.
- Verificado en preview: 3-4 → 900 cuadros patrullando sin caer (rango x 13.4–24, se da vuelta
  en el borde del pozo), rescate forzado desde el pozo OK, y pelea completa hasta vencerlo
  (3 pisotones → escena de escape). 5-4: spawn corregido + 700 cuadros OK; fase de Many 700
  cuadros OK (embistes incluidos). Escobón/Búho/Copo/Vale 500 cuadros c/u sin caídas ni errores.
- Versión → **v7.1** (arreglo = sube decimal).

### 2026-06-10 — v9.0: historia expandida (mismos hechos, más detalle)
- **Pedido del usuario**: alargar y detallar la historia existente SIN cambiar el rumbo, sin
  personajes nuevos. Implementado como IIFE `addStoryV9` que **reemplaza** al `addStoryV5`
  (el guion final ya no se arma con splices sobre DESIGN_DATA: el IIFE define las 20 escenas
  completas — más fácil de leer y editar a futuro).
- **Expansión**: ~92 → ~169 cuadros de diálogo. Cada escena conserva beats y orden exactos
  (verificado contra el guion v5). Sin acentos ni ¿¡ (estilo del guion original, la fuente
  pixel no los trae); máx 3 líneas (~31 chars) por cuadro (caja de 66px, wrapLine aguanta 4-5).
- **5 escenas nuevas** colgadas de `SCENE_BEFORE` vía `Object.assign` en índices libres
  (1, 5, 9, 13, 17 — una por mundo): `world1mid`, `world2camp`, `world3rain`, `world4cold`,
  `world5inside`. Solo profundizan (recuerdos, vínculo Omi-Nikky, ambiente); cero giros nuevos.
- **Continuidad**: los nombres de escena existentes no cambian → `seenScenes` (saltar con Esc)
  sigue funcionando; `beginLevel` ya maneja cualquier entrada de `SCENE_BEFORE`; los `who`
  usan solo retratos existentes (omi/vale/nikky/ratking/escobon/buho/copo/many/narr).
- Verificado: `node --check` OK; preview recargado → 20 escenas con sus conteos, `SCENE_BEFORE`
  con las 5 nuevas, render del diálogo con y sin retrato sin desbordes, 0 errores en consola.
- Versión → **v9.0** (expansión de contenido = sube entero).

### 2026-06-10 — v10.0: las 20 mejoras (Extras, modos, mecánicas, QoL)
- **Pedido del usuario**: «implementa todas» las 20 mejoras propuestas. Implementación secuencial
  en el hilo principal (un solo archivo), verificando con `node --check` + preview en cada fase.
- **Arquitectura**: sección nueva **«19. SISTEMAS v10»** antes del BOOT con: `mirrorCfg` (espejo),
  `carveSecretV10` (talla la bóveda/diana sobre cielo libre, evita movers), peces dorados
  (`bigcoinSlots` asciende 3 monedas existentes por nivel → siempre alcanzables; bitmask en save),
  fantasma (`omi_ghost_<idx>` aparte del save; graba x,y,face cada 2 cuadros; se escribe al batir
  récord), 30 logros (`ACHV_LIST` + toasts), reto del día (semilla por `dayNum()`, 2 mods),
  retos rotativos por nivel, Boss Rush/práctica (`RUSH_ORDER`), 5 niveles bonus (`BONUS_LEVELS`,
  fuera de `LEVELS` vía `G.specialCfg` + `curLevel()`), sound test, export/import base64.
- **Modos especiales**: `G.specialMode` (daily|rush|practice|bonus) desvía `completeLevel`/
  `afterBossFlow`/`GAMEOVER` sin tocar el progreso; salir desde pausa lo limpia; las ranuras se
  bloquean en modos especiales. Difícil: `G.hardMode` (sin checkpoints, jefes +2 HP, enemigos
  +15%, sin leche del modo tranquilo) persiste en auto-save/ranuras.
- **Tiles nuevos**: `T_YARN` (9, lo rompe el proyectil) y `T_GATE` (10, lo abre la diana), ambos
  en `SOLID_TILES`. Save sin bump (`omi_save_v3` migra por `Object.assign`).
- **Detalles de seguridad**: checkpoint-consumible busca piso firme; el secreto no se talla sobre
  recorridos de movers/fallers; monedas de la bóveda NO cuentan para la medalla (como los
  ladrillos-moneda); el reto del día evita niveles de jefe; `G.elapsed` ahora también corre en
  arenas de jefe (antes la medalla «rápido» de jefes salía gratis).
- **UI**: menú Extras + 6 pantallas nuevas (DIFF/EXTRAS/BOSSSEL/BONUSSEL/ACHV/SOUND/OPTIONS2),
  tienda compactada (13 filas), Opciones con «Más ajustes», HUD con barra de progreso,
  cronómetro speedrun/rush y contador de pez dorado; todo con uiBtn (táctil) y T() (ES/EN).
- Verificado en preview (save respaldado y restaurado): bóveda+diana+puertas+burbuja+pez dorado
  funcionando, espejo (start/goal invertidos), difícil (0 checkpoints, escobón 5 HP), rush
  encadenando jefes, práctica 5-4 con fase de Many, bonus B-1 completo (+500), logros con toast,
  600 cuadros de estrés sin excepciones, 0 errores en consola. `node --check` OK.
- Versión → **v10.0**.

### 2026-06-11 — v11.0: las 6 grandes (otra sesion) + v11.1: balance de jefes y musica
- **v11.0** (hecho en una sesion paralela; ver README): correr con el boton de accion, nado en
  el agua (la lava del castillo sigue mortal), salidas secretas doradas en los niveles x-2,
  epilogo del 100%, co-op local (J2 = Nikky) y editor de niveles con codigo compartible.
- **v11.1 — pedido del usuario**: jefes finales mas faciles y musica menos cansada.
  - **Vale**: 4→3 HP, spd 1.4→1.1, brinco 100→135, lanzamiento 96→140 y bola 2.3→1.8.
  - **Rey Rata final**: 5→4 HP, brinco 70/95→90/115, bola 68/108→95/135 (vx 2.3→2.0),
    ratones invocados cada 300 cuadros (antes 200) con tope 2 (antes 4).
  - **Many**: 7→6 HP, windups mas largos (pisoton 16/30→22/36, embestida 26/40→34/48),
    embestida 4.2/3.0→3.6/2.7, siempre 2 ondas (antes 3 enfadado), descansos mas largos
    (stomp 80→110 inicial, charge 240→300). El modo Dificil sigue sumando +2 HP.
  - **Musica anti-fatiga** (motor, sin tocar las partituras): lead y arp square→triangle
    (timbre redondo), pasadas alternas del lead una octava abajo y mas suaves (v.pass en
    updateMusic), bateria mas discreta (hats 0.06/0.07→0.04/0.05, caja 0.13→0.10,
    bombo 0.20→0.17) y musicTarget 0.786→0.70.
  - Verificado en preview: Vale 3 HP/spd 1.1, Rey Rata final 4 HP, Many 6 HP con cooldowns
    nuevos, 600 cuadros de pelea contra Vale sin errores (4 brincos: t=90 y cada 135),
    v.pass incrementa al cerrar la vuelta. node --check OK. Version → **v11.1**.

### 2026-06-11 — v12.0: pulido estetico general (pedido explicito del usuario)
- **Helpers nuevos** (seccion Pantallas): `rrect` (path redondeado), `panel` re-estilizado
  (degradado + doble borde + brillo superior), `uiSelBox` (seleccion redondeada con pulso y
  acento dorado), `uiCard` (tarjetas de Mundos/Partidas/Dificultad, con estados sel/locked) y
  `screenTitle` (titulo + subrayado dorado con diamantito).
- **Migracion mecanica**: regex sobre el archivo convirtio 14 resaltados planos
  (`rgba(120,90,200,...)+fillRect`) a `uiSelBox` y 14 titulos centrados dorados a
  `screenTitle`; los 3 ternarios (celdas de Mundos, ranuras, tarjetas de Dificultad) a mano
  con `uiCard`.
- **Detalles**: HUD con degradado y filo dorado (filas de vidas redondeadas), barra de jefe
  redondeada con degradado de vida (clip con rrect), halo respirante + polvo de estrellas +
  sombras del reparto en el titulo, retrato de dialogos con marco dorado y chip de nombre,
  **iris circular** centrado en Omi como transicion (fill evenodd + aro dorado), brillo
  pulsante del bloque `?` (gateado por reduceFx), franja con el cielo del mundo en la tarjeta
  de intro, filas de logros como tarjetas, CSS: fondo en capas + box-shadow del canvas
  (se apaga en pantalla completa/inmersivo).
- Verificado en preview: titulo/menu/dialogo/juego/iris con capturas, smoke test de las 17
  pantallas sin excepciones, 0 errores en consola, node --check OK. Version → **v12.0**.

### 2026-06-11 — v12.1: animaciones de jefes (como las de Omi)
- `drawBoss` reescrito con transform anclada al centro-abajo (mismo patron que `drawPlayerFor`/
  `drawEnemy`): squash&stretch continuo por `b.vy`, plastazo con `b.landT` (detectado en
  `updateBoss` cuando pvy>2.4 y aterriza, con pDust), telegrafia de lanzamiento (throwT<14 en
  ratking/copo/vale -> inflado + `tintedSprite("#fff")` parpadeante), tinte blanco con
  `hurtFlash` y temblor (`jx`) para enfadados.
- Personalidad por jefe: escobon (meneo + agachada pre-brinco), buho (aleteo escala-Y +
  inclinacion en picada), ratking (trotecito + anticipacion + temblor enfadado), copo
  (respiracion + temblor pre-embestida + lean 0.16 al embestir), vale (flota y se mece),
  many (pisada pesada, windupStomp = agachada creciente, windupCharge = toma vuelo,
  charge = lean, enfado = temblor + pulso rojo cada 30f).
- La rotacion se define en "espacio de mirada" (el flip de escala la refleja solo); la
  animacion de derrota (cae girando) y el parpadeo de invulnerabilidad quedan igual.
- Verificado: 400 cuadros x 6 peleas + fase de Many sin errores, capturas del windupStomp
  de Many (aplastado) y del destello del Rey Rata, 0 errores en consola, node --check OK.
- Version → **v12.1**.

### 2026-06-11 — v13.0: fondos rediseñados (pedido del usuario: "muy basicos")
- `drawBackground` reescrito por completo: cada tema pasa de 2-3 capas a 5-7, con vida
  ambiental determinista (sin RNG en runtime: patrones (i*primo)%n + G.t).
- **humble**: gradiente calido de horizonte, doble halo del sol, colinas a parallax 0.08,
  casas con puerta/ventanas (algunas encendidas por (i%4)), humo de chimenea (3 bocanadas
  con fase, gateado por reduceFx) y 2 pajaros aleteando (lineas en "v" alternando).
- **park**: banda de bosque azulado (0.12), niebla en 2 franjas, 3 rayos de luz diagonales
  (alpha ~0.05, reduceFx), frondosos de copa redonda (arcos) + coniferas, hojas en 2 tamanos
  y 2 mariposas (alas abren/cierran cada 7f).
- **sewer**: nubes de tormenta (0.1 + deriva), skyline lejano (0.12) con antenas y alturas
  variadas, cornisas/tinaco/antena por (i%3), ventana parpadeante (id===3 cada ~26f), neones
  rosa/cian con halo (gi===2, reduceFx), lluvia en 2 capas y salpicaduras (fase %34<6).
- **snow**: 22 estrellas titilantes, luna con crateres, cordillera extra azul (0.15),
  pinos nevados (0.55) con nieve en copas, 4 rafagas horizontales de ventisca (reduceFx)
  y nieve fina 1px extra.
- **castle**: arcos goticos de fondo (0.12, hueco con path arc), vitrales (0.22) morado/
  carmesi con halo palpitante y travesanos, pilares con capitel, cadenas que se mecen
  (7 eslabones, 0.4), halo radial en antorchas (reduceFx) y 3 murcielagos que cruzan
  150 de cada 460 cuadros (reduceFx).
- Rendimiento medido en preview: 0.11-0.22 ms/cuadro por tema (presupuesto 16.6) — sin
  impacto. Capturas de los 5 mundos OK, 0 errores en consola, node --check OK.
- Version → **v13.0** (rediseño de fondos = sube entero).

### 2026-06-11 — v13.1: fondos, segunda pasada (el usuario los seguia viendo simples)
- `drawBackground` reescrito de nuevo (empalme por anclas con node; ~330 lineas): bandas de
  cielo, helper local `cloud2` (nube dos tonos con panza sombreada), texturas/luces dentro
  de las siluetas y una capa de props a parallax 0.55-0.65 por tema.
- **humble**: molino (aspas con G.t*0.02), tendedero (quadraticCurve + 3 prendas con sway),
  picaportes/marcos, 2 rayos de sol (reduceFx), jardin cercano (cerca+arbusto+girasoles).
- **park**: parvada ocasional (150/900f), sombras+luz de copa, rama, pradera (pasto con
  quadraticCurve que se mece, flores 3 colores, setas), semillas de diente de leon.
- **sewer**: luces rojas de antena (parpadeo %3 por (t/40+i)), cables catenaria entre
  edificios con gota que resbala (fase %100), bordes/cornisas, faroles con cono de luz
  (reduceFx) y charcos con destello.
- **snow**: aristas lunares en cumbres (strokes), cabana (gi===1: techo nevado, ventana
  calida, humo), cerca helada con nieve y cristal 4-puntas que destella (%6 por t/14).
- **castle**: telaranas (i%2), armaduras (pedestal/torso/yelmo/visera/penacho/lanza +
  brillo %9), candelabros de piso con 3 velas (flicker t/8), motas de polvo en vitrales.
- Rendimiento: 0.15-0.35 ms/cuadro. Capturas barrio/parque/castillo OK, 0 errores consola,
  node --check OK. Version → **v13.1**.

### 2026-06-30 — v14.0: 82 mejoras de diseño visual (workflow de 14 agentes)
- A pedido del usuario: **mejorar el diseño** del juego, rápido y con agentes, **sin cambiar
  la historia**. Pulido puramente estético; historia, personajes y layout de niveles intactos.
- **Método**: 14 agentes en paralelo (workflow), cada uno dueño de una **región disjunta** del
  único `index.html`, devolviendo *parches verbatim* (no editan). Aplicados con un script Node
  que valida **coincidencia única** (cero riesgo de corromper el archivo) y verificado: las 82
  mejoras quedan exactamente una vez cada una; backup en `scratchpad/index.backup.html`.
- **Reparto (82)**: CSS/marco (5), sprites Omi/aliados+jugador (6), enemigos+drawEnemy (7),
  jefes+drawBoss (5), items/objetos+drawEntities (5), tiles/terreno (6), fondos humble/park/
  sewer/snow/castle (6/6/6/6/7), partículas/FX/post (6), HUD (5), menús/pantallas (6).
- **Highlights**: sprites con luz de borde + sombra de contacto y panza sombreada; estrella con
  5.º color; fondos con más parallax, luz volumétrica y props (todo determinista por camX, lo
  costoso bajo `reduceFx`); tiles biselados con mejor borde/luz; HUD con barra de jefe y de
  progreso más pulidas; menús/botones con degradados, glow y transiciones.
- El archivo creció 349 KB → 387 KB (+464 líneas). Verificado en preview: **0 errores/0 warnings**
  en consola; título + mundos 1/3/5 capturados OK. Detalle: `progress/CAMBIOS-DISENO-v14.md`.
- Version → **v14.0** (pulido grande = sube entero). String de versión en pantalla actualizado.

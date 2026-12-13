# 🐱 Omi — La aventura de los gatos

Juego de plataformas estilo *Mario Bros* hecho en **un solo `index.html`** (HTML +
JavaScript + Canvas). Sin imágenes externas: todo el pixel-art y el sonido se
generan por código. Funciona sin conexión.

## 📖 Historia

- **Omi** 🐈‍⬛ — el protagonista: un gato gris oscuro, gordito y panzón, muy humilde.
- **Vale** 🐈 — su hermana, una gata gris delgada. Desapareció sin dejar nota. **No los abandonó**: está cautiva.
- **Nikky** 🐶 — perrita blanca con manchas naranjas. Se une en el **Mundo 2** y le regala a Omi el **doble salto**.
- **Rey Rata** 🐀 — tomó el castillo, **robó y quemó las cartas** de la familia y tuvo presa a Vale… pero resulta ser solo un **secuaz**.
- **Many** 🐶 — un **san bernardo gigantesco y gordísimo**, el **triple de grande que Nikky**. Es el **villano final** de verdad: el cerebro detrás del Rey Rata. Cuando parece que todo terminó, irrumpe, **secuestra a Nikky** y Omi debe derrotarlo para salvarla.

Omi cruza **5 mundos** para rescatar a Vale y descubre el engaño del Rey Rata. Justo cuando
libera a su hermana y derriba al Rey Rata… aparece **Many**, el coloso, que **secuestra a Nikky**.
Omi pelea su batalla final contra Many para salvarla. (Doble giro: Vale era una víctima, y el Rey
Rata solo era el peón de Many.)

### 🗺️ Los 5 mundos (20 niveles)
1. **Barrio Humilde** — tutorial · jefe: el Escobón 🧹
2. **Parque y Bosque** — aparece Nikky (doble salto) · jefe: el Búho 🦉
3. **Ciudad Lluviosa / Alcantarillas** — se revela el robo de cartas · jefe: el Rey Rata (escapa)
4. **Montaña Nevada** — hielo resbaladizo · jefe: Copo, el yeti-gato ❄️
5. **Castillo de Sombra** — libera a Vale y vence al Rey Rata · **jefe final real: Many el Coloso 🐶** (secuestra a Nikky; pelea en la misma arena, 2.ª fase)

## 🎮 Cómo jugar

| Acción | Teclas |
|--------|--------|
| Mover | `←` `→` o `A` `D` |
| Saltar / Doble salto | `Espacio`, `↑` o `W` |
| **Correr** | mantener `X` / `Z` / `J` (el mismo botón corre y dispara, estilo Mario) |
| **Nadar** (en el agua) | `Espacio`/`↑` bracea · cerca de la superficie saltas fuera |
| Lanzar estambre (con power-up) | `X` / `Z` / `J` |
| Agacharse | `↓` / `S` |
| **Co-op (2 jugadores)** | Omi: `WASD` + `J`/`X`/`Z` · Nikky: flechas + `Shift`/`Enter` (o el mando) |
| Navegar menús | `↑` `↓` `←` `→` + `Enter` |
| Avanzar diálogos | `Enter` o `Espacio` |
| Menú de pausa (guardar/salir) | `Esc` o `P` |
| Silenciar audio | `M` &nbsp;·&nbsp; Pantalla completa | `F` |
| Reinicio rápido del nivel | mantener `R` ~1 s |
| Saltar escena ya vista | mantener `Esc` |
| Mando (gamepad) | Cruceta/stick mueve · `A` salta/acepta · `B`/`X` acción · `Start` pausa |

Las teclas de mover/saltar/agacharse/acción se pueden **remapear** en Opciones → Controles.

En móvil/tablet aparecen botones táctiles (mover, saltar, acción ⭐ y pausa ❚❚) solo durante
el juego, y los menús se tocan directo.

### Mecánicas
- **Pisa** a los enemigos para vencerlos (ratones, escobas, voladores, lanzadores, caparazones,
  **ranas** 🐸, **murciélagos** 🦇 y **muñecos de nieve** ⛄). Los **pinchudos** 🦔 no se pueden
  pisar: usa estambre o estrella. El **gato fantasma** 👻 del castillo solo avanza cuando **no lo
  miras** — y solo es tocable (y pisable) mientras te persigue.
- **Caparazones** 🐢: písalos para esconderlos y vuelve a tocarlos para patearlos (arrasan enemigos).
- **Bloques `?`** y **ladrillos**: golpéalos desde abajo para soltar monedas o power-ups.
- **Power-ups**: 🥛 *Leche* (creces y aguantas un golpe extra) → 🧶 *Estambre* (lanzas bolas) · ⭐ *Estrella* (invencible).
- **Plataformas** móviles y que caen, **resortes**, **pinchos**, **lava** (mortal, en el
  castillo), **agua nadable** 🏊 (fuera del castillo) y **checkpoints** 🚩.
- Tus **vidas son pollitos** 🐤. Recoge **peces** 🐟 (puntos) y **pollitos** (1 vida).
- **Combos**: encadena pisotones **en el aire** sin tocar suelo para multiplicar puntos (100→200→400…→**1UP**), con popups flotantes.
- Cada **100 peces** 🐟 te dan **1 pollito** (vida). Gasta tu banco de peces en la **Tienda** (menú): skins de Omi y +1 vida máxima.
- **Medallas y mejor tiempo** por nivel (todas las monedas · sin morir · rápido); se ven al terminar el nivel y en **Mundos**.
- **Música y sonidos** chiptune por mundo, y desde v16 **ambiente** propio de cada mundo
  (grillos, pájaros, lluvia y truenos, viento, goteras); ajústalos en **Opciones** (incluye
  **«Reducir efectos»** para fotosensibilidad y el **filtro CRT** opcional en «Más ajustes»).
  El progreso se **guarda** solo.
- Desde **v17** los diálogos **suenan** (cada personaje murmura con su tono), los retratos
  muestran **emociones** (destello, lágrima, vena, «!») y todo el texto usa una **fuente
  pixel propia** hecha por código — con acentos, ñ y ¿¡ de verdad en guion y menús.
- Si dejas el **título** quieto ~10 segundos, Omi **juega solo** (modo demo). Cualquier tecla lo corta.

## 🔖 Versionado

La versión se muestra en pantalla (esquina inferior derecha) y vive en `index.html`
(busca `textShadow("v19.0", ...)`).

**Regla:** cada actualización sube la versión:
- **Cambio grande** (nuevo mundo, nueva mecánica, rediseño): sube el número entero → `v2.3` → `v3.0`.
- **Cambio pequeño** (arreglo de bug, ajuste, retoque): sube el decimal → `v3.0` → `v3.1` → `v3.2` …

### 📝 Historial
- **v19.0** — **Interfaz y animaciones rediseñadas** (a pedido: «mejora las interfaces y animaciones de
  todo el juego»). Nada de historia, niveles ni física: todo es presentación. Respeta «Reducir efectos».
  - **Transiciones entre pantallas**: entrar a un submenú desliza la pantalla nueva por encima (volver,
    al revés); el resto se deshace en un **mosaico** de baldosas en ola diagonal. Antes: corte seco.
  - **Selección animada**: el marco dorado se **desliza** hasta la opción nueva, la flechita ▶ late y un
    brillo lo recorre. Paneles (menú, pausa, tarjeta de nivel, nivel completado, diálogos) se **abren con rebote**.
  - **Opciones, Más ajustes, Controles, Extras, Tienda, Jefes, Sound test y Estadísticas** ahora viven en
    un panel retro con chapita de título: etiqueta a la izquierda y valor a la derecha, **interruptores
    SÍ/NO** con perilla que se desliza, **barras de volumen** de 10 segmentos y flechas ◀ ▶ para ajustar.
    La Tienda muestra cada skin con su cabecita tintada y una vista previa grande.
  - **Título**: las letras de «O M I» caen y ondean, destellos, nubes y pajaritos que cruzan, el sol con
    rayos, y el reparto parpadea y salta por turnos.
  - **Mapa de mundos**: Omi **camina** de nodo en nodo (antes se teletransportaba), el camino abierto
    «marcha», candados a cuadros y el nivel nuevo te llama.
  - **Diálogos**: el texto se **escribe letra a letra** (según «Velocidad del texto»; el botón completa la
    frase antes de pasar), el retrato entra deslizándose y quien habla da un brinquito.
  - **HUD vivo**: el puntaje rueda, los peces **vuelan al marcador**, los pollitos entran y se caen, el poder
    nuevo salta, y la barra del jefe se llena al empezar y deja un **rastro de daño**.
  - **Nivel completado**: las cifras **cuentan** fila a fila con tic y las medallas **se estampan**.
    **Game Over** con letras que caen, **Victoria** con confeti, **Créditos** con desfile del reparto.
  - Arreglos: «¡NUEVA!» se encimaba con el reto en Nivel completado; en la Tienda el título pisaba los
    contadores y «Volver» chocaba con el pie; el icono de poder rozaba el puntaje; el ★ de 4px se cambió
    por una estrella a cuadros.
- **v18.3** — **Los 14 niveles normales, rediseñados** (a pedido: «hay mapas que no tienen sentido»).
  Tenían plataformas, cajas y bloques `?` esparcidos al azar en el aire, enemigos parados sobre cajas
  flotantes y nombres que no se veían en el mapa. Ahora cada nivel es lo que dice su nombre, con el
  mismo largo, mundo, enemigos y mecánicas:
  - **1-1** tutorial clásico (bloques `?`, tubos, un hueco, escalera final) · **1-2 Tejados Humildes**:
    de verdad se va de **tejado en tejado** sobre los callejones · **1-3 La Carrera del Ratón**: lomas,
    manada de ratones, zanja con pinchos.
  - **2-1** estrena el doble salto con una loma alta y una columna de peces que lo enseña · **2-2 Saltos
    entre Árboles**: barrancos y **copas de árbol** · **2-3**: pradera con el gran árbol del claro.
  - **3-1**: calle con toldos, parada de autobús y canales para nadar · **3-2 Tuberías Goteantes**:
    **tubos verdes** con los tiradores en la boca · **3-3 El Gran Caparazón**: pasillos con paredes para
    rebotar caparazones contra filas de enemigos.
  - **4-1**: lomas nevadas suaves · **4-2 Cornisas Heladas**: cornisas escalonadas y grietas con
    carámbanos · **4-3 Cumbre de la Ventisca**: se sube a la cumbre y se baja al otro lado.
  - **5-1 Puente de Sombra**: un puente largo sobre la lava con torres y tramos rotos · **5-2 Torre de
    Ceniza**: salas del castillo con escaleras, galería alta y fosos de lava.
  - **Bloques con forma**: en el Barrio una masa de bloques es una **casa** (fachada con ventanas y
    tejado de teja), en la Ciudad un bloque de 2 de ancho es un **tubo** y en el Parque las columnas son
    **troncos** y las repisas **copas** de árbol.
  - **Secretos con camino**: la bóveda y la salida secreta se tallan donde el nivel lo indica, con su
    repisa de acceso al lado (antes flotaban en cualquier cielo libre, sin camino). Y cada nivel con
    bóveda trae ahora un bloque de estambre: en 1-2 era imposible abrirla.
  - **Verificado con un simulador** que juega con la física real (saltos cortos/largos, correr, doble
    salto, nadar, resortes) desde cada posición: en los 14 niveles la meta es alcanzable, no hay
    monedas ni bloques `?` inalcanzables y **no hay ningún lugar donde quedar atrapado**. El bot del
    demo sigue terminando 1-1 y el modo espejo construye los 20 niveles.
  - Pistas corregidas: 3-1 decía que el agua hace daño (se nada desde v11) y 5-4 decía «cinco golpes»
    (son cuatro). Los fantasmas de mejor tiempo empiezan de cero (los viejos atravesarían paredes).
  - Los jefes y los niveles bonus no se tocaron. Suma **4 tests** de diseño de niveles.
- **v18.2** — **Personajes y suelos rediseñados** (a pedido, conservando la identidad de cada uno):
  - **Omi** sigue siendo el gato **gris oscuro, gordito y panzón** de orejas y nariz rosas, ahora con
    contorno, volumen y ojos más grandes. Arreglo importante: los cuadros de **salto, caída y golpe
    eran otro gato** (flaco, negro, con pecho blanco) y los de **caminar eran idénticos al de estar
    quieto** (no movía las patas). Ahora los 7 cuadros son el mismo Omi, camina moviendo las patas,
    tiene su colita y **parpadea** de vez en cuando.
  - **Vale**: la misma gata gris clara y delgada con su **tiara dorada** (ahora con gema rosa) y cola.
  - **Nikky**: la misma perrita blanca de manchas naranjas, ahora con **orejas caídas**, lengüita y
    cola.
  - **Many, jefes, enemigos y objetos**: mismos diseños con **contorno de color** y luz/sombra de
    borde, para que se lean bien sobre los fondos nuevos.
  - **Suelos pintados por mundo**: pasto que cuelga sobre tierra con piedras y vetas (Barrio, Parque),
    banqueta y adoquín (Ciudad), nieve gruesa con carámbanos (Montaña) y losa de piedra (Castillo).
    Los bloques llevan bisel y remaches.
  - Todo el arte vive en `DESIGN_DATA.art.sprites`. Suma **3 tests**: entre ellos, uno que falla si
    Omi deja de ser gris o de ser panzón.
- **v18.1** — **Fondos pintados de nuevo** (a pedido: «los fondos están muy simples»). Antes se
  dibujaban cada cuadro con triángulos y rectángulos semitransparentes: se veían deslavados. Ahora
  cada mundo tiene 4-6 capas **pintadas una sola vez** en lienzos aparte, píxel a píxel, con color
  opaco y profundidad por color (lo lejano se aclara hacia el cielo). Se conservan los elementos de
  siempre, ahora con detalle:
  - **Barrio**: cordillera lavanda con nieve, colinas con parcelas y **molinos con aspas que giran**,
    pueblo de casitas variadas (tejados, ventanas encendidas, chimeneas con humo), **iglesia con
    reloj**, tendederos, postes de luz y un jardín con cerca, girasoles, macetas y buzón.
  - **Parque**: bosque azulado a lo lejos, línea de coníferas y copas, robles de copa en 3 tonos,
    banca, farol de parque, tronco caído, pasto alto, flores y hongos.
  - **Ciudad**: nubes de tormenta que avanzan, skyline lejano con antenas que parpadean, edificios
    con ventanas encendidas, escaleras de incendio, tinacos, **letreros de neón que titilan** y
    calle con faroles, hidrante y parada de autobús.
  - **Montaña**: cordilleras con aristas, cara iluminada y en sombra y nieve en las crestas,
    bosques de pinos nevados, cabaña con ventana cálida y humo, cerca nevada.
  - **Castillo**: muro de piedra ladrillo a ladrillo, arcos góticos con **vitrales de colores** y
    haces de luz, columnas, estandartes con emblema, antorchas, armaduras y candelabros.
  - Cielos en bandas con trama pixel-art (sin degradados lisos). Coste por cuadro igual que antes:
    las capas se pintan al cargar el nivel (2-13 ms) y luego solo se copian.
- **v18.0** — **Motor más fluido y control más fino** (cambio grande; historia, elenco, diseño
  de niveles y estética intactos):
  - **Fluidez**: render **interpolado** entre pasos de física — en pantallas de 120/144 Hz el
    juego por fin se ve a 120/144 (antes repetía cuadros o alternaba tirones). La física sigue a
    60 pasos fijos, así que el balance no cambia. Marcas de tiempo del navegador "pegadas" al
    refresco exacto (adiós a los micro-tirones a 60 Hz).
  - **Nitidez**: escala de render **entera**. En pantallas como la de un MacBook la escala salía
    fraccionaria: asomaban **rayitas entre los tiles del suelo** y los píxeles tenían dos anchos.
    Además sprites, cámara y fondo se colocan al **píxel físico**: Omi ya no "tiembla" contra el
    suelo al moverse la cámara.
  - **Muerte que se entiende**: Omi se congela, salta del susto y cae; el iris se cierra donde
    murió y se abre en el checkpoint (antes se teletransportaba sin aviso). Caer a un pozo,
    quedarse sin tiempo y el Game Over pasan por la misma animación.
  - **Control**: corrección de esquinas (rozar el canto de un bloque al saltar ya no te frena en
    seco), un instante de "flote" en la cima del salto manteniendo el botón, pisotón más justo a
    alta velocidad y cajas de daño 2 px más chicas (rozar no duele; jefes 3 px).
  - **Cámara**: la mirada adelante sigue tu velocidad suavizada; girarte un instante ya no la
    barre 32 px. Al empezar y al reaparecer, se coloca directo (sin barrido).
  - **Bloques con brinquito** al golpearlos (como en Mario): lo que esté parado encima sale volando
    — enemigos derrotados, peces recogidos.
  - **Animación**: el ciclo de pasos sigue la velocidad (corriendo ya no patina), Omi respira
    quieto y se echa hacia atrás al derrapar; los peces suben girando al recogerlos; la banderita
    del checkpoint sube por el mástil.
  - **Gráficos**: agua y lava con **una sola superficie** (antes cada fila pintaba su ola), la lava
    irradia calor y suelta brasas, los **pozos se oscurecen** hacia abajo (parecían un recorte
    blanco), las orillas de las plataformas tienen canto y sombra, y la 2.ª fila del HUD lleva
    chapita oscura (se leía mal sobre cielos claros).
  - **Detalles**: el botón de pantalla completa y el cursor se esconden jugando si no mueves el
    ratón (tapaban el número de nivel); el nombre del jefe y el chip de COMBO ya no se enciman
    con el HUD; tope de partículas; golpe con leche = pequeño hit-stop.
  - Suma **4 tests** (27 en total).
- **v17.1** — **Las escenas ya tienen escenario, y la dificultad se elige con carteles** (a pedido + fix):
  - **Fix del reporte**: tras elegir dificultad, la intro se veía como un vacío casi negro con
    la caja de texto — «no se ven los personajes». Las escenas SIN nivel de fondo (intro,
    epílogo) ahora son un **escenario**: cielo nocturno, colinas, suelo firme y el **reparto de
    la escena en pie** — quien habla se destaca con un botecito y una flechita, el resto espera
    atenuado mirando al centro. En `manyKidnap` se ve a los cinco a la vez.
  - **Menú de dificultad rediseñado**: dos carteles retro con chapita colgada, viñeta de
    sprites (pollitos y bandera en Normal; Rey Rata «+2» y bandera tachada en Difícil) y los
    **datos reales** de cada modo (sin checkpoints · jefes +2 de vida · enemigos más veloces).
    La carta elegida se eleva, se dora y una flecha parpadea; si ya venciste en Difícil, el
    cartel luce su insignia «COMPLETADO ✓».
- **v17.0** — **Fuente pixel propia, guion en buen castellano, voz y emociones** (cambio grande):
  - **Fuente pixel dibujada por código**: Courier New era lo ÚLTIMO no-pixel que quedaba en
    pantalla. Ahora todo el texto usa dos juegos de glifos hechos a mano (4×8 con minúsculas,
    acentos, ñ y ¿¡ · 3×5 de mayúsculas para los rótulos chicos del HUD), escalados solo a
    enteros — cero antialias. Verificado con 58 renders de todas las pantallas: ni un glifo falta.
  - **Acentos y signos de apertura en todo el juego**: 158 de los 180 diálogos corregidos
    (mismas palabras, ortografía de verdad — «¿Me ayudas, gatito?»), más ~110 cadenas de
    menús, logros, tienda, retos, nombres de nivel y misiones, con sus claves de traducción
    actualizadas en paralelo. La caja de diálogo se re-verificó: 0 desbordes en 720
    combinaciones (180 beats × vista 256/416 × texto normal/grande) y sigue midiendo un
    único tamaño fijo.
  - **Blips de voz en los diálogos** 🔊: cada personaje murmura con su tono al hablar —
    grave y pesado Many, agudo Nikky, áspero el Rey Rata; el narrador solo marca un tic.
    Va por la ruta de efectos: «Vol. efectos», «Sonido: NO» y la tecla `M` ya mandan.
  - **Retratos con emociones** 🎭: 112 diálogos llevan su emoción en los datos (alegría,
    pena, enfado, sorpresa). El retrato bota, tiembla, se hunde o da un salto, y luce una
    insignia pixel de época: destello dorado, lágrima que resbala, vena manga o «!».
- **v16.4** — cierre de deuda (retoques → decimal):
  - **`epilogo100` horneado en `DESIGN_DATA`**: era el último parche vivo que mutaba los
    datos al arrancar (violaba la regla de v15: quien editaba los datos a mano no veía el
    epílogo). Verificado deep-equal beat a beat; +2 tests para que ningún parche vuelva.
  - **Fin del barrido retro**: las ~14 pantallas secundarias (Opciones, Tienda, Logros,
    Estadísticas, Partidas, Dificultad, Game Over, Créditos…) dejan el degradado morado por
    **bandas duras** con luna a cuadros y colinas en escalones; tarjetas (`uiCard`), HUD,
    barra de jefe, toast de logros, filas de Logros y los resplandores de Game Over/Victoria
    pasan a marcos duros y rellenos planos. `panel()` y `rrect()` (esquinas redondeadas) se
    retiraron: ya no quedaba ningún usuario.
- **v16.3** — **Menú principal, tarjeta de nivel y Mundos** (a pedido; cierra el barrido retro):
  - **Menú principal**: fuera el morado con estrellas. Ahora comparte el **cielo del título**
    (al pulsar Enter ya no hay salto de escena) y las opciones van en un panel retro — que
    además resuelve la lectura: texto claro sobre cielo claro no se vería.
  - **Tarjeta de nivel**: tenía degradado de fondo, franja translúcida y un halo dorado detrás
    del `1-1`. Ahora el fondo es el **cielo del mundo al que entras en bandas duras** (sigue
    anticipando a dónde vas) y los datos van en un cartel con chapita `MUNDO n`.
  - **Mundos**: el mapa se hizo en v16.0, *antes* del barrido retro, y arrastraba lo mismo —
    degradados por banda y nodos con `ctx.arc` (antialiaseados, o sea borrosos). Ahora bandas
    duras, **nodos dibujados a cuadros**, aro de selección que **parpadea** (no crece suave) y
    chapitas doradas con el número de mundo. Las medallas por nodo pasan a **tres cuadritos**
    (los iconos a 4px eran papilla y se pisaban con el nodo); los iconos de verdad van al pie,
    ya a tamaño legible.
  - **«Fantasma del mejor tiempo» sube al menú de Opciones**. La opción existía desde v10 pero
    estaba enterrada en «Más ajustes», y el usuario la pidió creyendo que no existía. Misma
    función, ahora encontrable. _(Retoque estético → sube el decimal.)_
- **v16.2** — **Pausa, nivel completado y título, también pixel-art** (a pedido). Misma causa
  que la caja de diálogo: degradados, esquinas redondeadas suaves y glow.
  - **Menú de pausa** (`Esc`): todo dentro de una caja retro (marco claro, interior oscuro,
    estilo SMB3) con **chapita «PAUSA»** colgada del borde, igual que los diálogos.
  - **Nivel completado**: era texto flotando sobre un velo negro; ahora es un **cartel de
    recuento** con chapita verde del nivel y las cifras alineadas en dos columnas.
  - **Fondo del título**: fuera el morado con estrellas. Ahora es un cielo de Super Mario —
    **bandas de color duras** (el azul de arriba es el clásico `#5c94fc`), nubes chunky con
    la panza sombreada, colinas escalonadas, sol pixelado y el suelo con la **paleta real del
    Mundo 1**. El castillo se queda en el horizonte (es a donde va Omi) y el **reparto no se
    tocó**; ahora va anclado a la línea del suelo, así que moverla no deja a nadie flotando.
  - **De regalo, todas las demás pantallas**: la selección de menú (`uiSelBox`) y el subrayado
    de los títulos (`screenTitle`) los comparten ~15 pantallas, así que Opciones, Tienda,
    Extras, Logros y compañía pasan a marco dorado duro y barra sólida de una sola vez.
  - Verificado con **53 renders** (todas las pantallas × CRT on/off, pausa en sus 4 opciones y
    confirmando, nivel completado con y sin medallas y con salida secreta). _(Retoque
    estético → sube el decimal.)_
- **v16.1** — **Caja de diálogo pixel-art** (a pedido: la anterior «no iba con la estética»).
  Tenía razón — usaba degradado morado, esquinas redondeadas suaves y glow: lenguaje de UI
  moderna sobre un juego de pixel-art. Y ocupaba **todo el ancho** de la pantalla. Ahora es
  **papel crema con contorno duro y esquinas achafladas** (escalonadas, no curvas: el
  antialias de una curva es justo lo que delata que algo no es pixel-art), bisel de 1px,
  sombra dura sin desenfoque, **chapita dorada con el nombre** colgada del borde superior,
  retrato con marco hundido y **triangulito que parpadea**. Cero degradados.
  De **370×66 a 236×49** (el 64% del ancho, centrada). El tamaño se calculó a partir del
  guion real (la línea más larga son 34 caracteres y ningún diálogo pasa de 3 líneas), así
  que es **fija**: verificado que los **180 diálogos** dan exactamente un solo tamaño de caja
  — nunca salta al pasar de uno a otro — y que ninguno se desborda ni en pantalla estrecha
  ni con «Texto grande». _(Retoque estético → sube el decimal.)_
- **v16.0** — **Las 5 de atmósfera** (sin tocar historia, elenco ni el diseño de un solo nivel):
  - **Sonido ambiental por mundo** 🔊: los fondos llevaban tres pasadas de pulido visual y el
    oído seguía en silencio — la ciudad *se veía* lluviosa y no *se oía*. Ahora cada mundo
    tiene su lecho de ruido filtrado (todo procedural, cero assets): **grillos y brisa** en el
    Barrio, **pajaritos** en el Parque, **lluvia y truenos lejanos** en la Ciudad, **viento con
    ráfagas** que van y vienen en la Montaña, y **goteras** en el aire quieto del Castillo.
    Cuelga del volumen de efectos, así que «Vol. efectos», «Sonido: NO» y la tecla `M` ya
    mandan sobre él; se atenúa al pausar y el **trueno** (hermano del fogonazo) respeta
    «Reducir efectos».
  - **Hit-stop y micro-impactos** 👊: al conectar un golpe el mundo se **congela** unos cuadros
    — 3 al pisar un enemigo, 7 al golpear a un jefe, 12 + **pulso de zoom** al vencerlo. Además
    **polvo de derrape** (con siseo) al frenar en seco corriendo. El congelamiento no se come
    tu pulsación: la entrada sobrevive.
  - **Mundos, ahora un mapa ilustrado** 🗺️: la pantalla que más se visita era una rejilla de
    tarjetas. Ahora es un mapa — una **banda por mundo con su cielo** (reusa el arte de
    v13/v14: casitas, árboles, ciudad con ventanas encendidas, cordillera, torres), un
    **caminito de puntos** entre nodos y **Omi plantado** en el nivel elegido. Las teclas, el
    mando y el dedo funcionan igual que antes.
  - **Modo demo en el título** 🕹️: tras ~10s quieto, Omi **juega solo** (attract mode). Lo juega
    de verdad un bot que lee los tiles de enfrente y salta paredes, huecos y enemigos —
    completa 1-1 en ~4s. Cualquier tecla lo corta. **No puede tocar tu partida**: al entrar
    guarda todo lo persistente, al salir lo restaura, y además el guardado está cerrado por
    dentro mientras dura.
  - **Filtro CRT** 📺 (Opciones → Más ajustes, **apagado** por defecto): scanlines, rejilla de
    fósforo, viñeta y esquinas de tubo. La curvatura va *simulada* (deformar el lienzo de
    verdad pediría redibujarlo línea por línea cada cuadro y no vale lo que cuesta).
  - Suma **2 tests** (21 en total) sobre los dos fallos silenciosos que aparecieron al construir
    esto. _(5 funcionalidades → sube el entero.)_
- **v15.1** — **Mapa de calor de muertes** (el instrumento para el balance pendiente del
  Hito 6). Cada caída en la aventura normal se registra por nivel y por **tramo** (24
  cubetas de inicio a meta); en **Estadísticas** hay ahora una **segunda página «Muertes
  por nivel»** (←/→ o tocando el botón) con los niveles más mortales ordenados y una
  **franja de calor** que muestra exactamente dónde se concentran las caídas. Los extras
  (reto del día, Boss Rush, práctica, bonus, editor) y el modo espejo no contaminan los
  datos; los saves viejos migran solos. Con esto, la próxima pasada de balance se hace
  con datos reales en vez de a ojo. _(Cambio pequeño → sube el decimal.)_
- **v15.0** — **Fontanería: los datos ya no mienten** (sin tocar historia, elenco ni el
  diseño de un solo nivel; el arranque es **idéntico** a v14, verificado estructura por
  estructura). Hasta v14, el final con **Many** y la fauna de cada mundo (ranas,
  murciélagos, muñecos, fantasmas) **no estaban en los datos**: los inyectaban tres parches
  al arrancar, y `DESIGN_DATA` guardaba un final viejo que acreditaba solo al Rey Rata.
  Quien "limpiara" el archivo confiando en los datos borraba el final sin un solo error.
  Ahora todo está horneado, el JSON está **des-minificado** (era una línea de 43.761
  caracteres, imposible de revisar) y se edita a mano. Suma **19 tests** (`pnpm test`, sin
  dependencias), **accesibilidad** básica (botones etiquetados, lienzo descrito, anuncios de
  pantalla/nivel), **red de seguridad de errores** y arregla el único texto sin traducir
  (`PARTIDAS` en inglés). _(Cambio estructural grande → sube el entero.)_
- **v14.0** — **82 mejoras de diseño visual** (a pedido; **sin tocar la historia, los
  personajes ni el layout de los niveles**). Pulido estético de punta a punta repartido en
  14 áreas: **sprites** de Omi/Vale/Nikky/jefes/enemigos/items con sombreado y volumen
  (luces de borde, sombras de contacto), **fondos** de los 5 mundos más atmosféricos
  (más capas de parallax, luz volumétrica, props), **tiles/terreno** con más profundidad y
  brillos, **partículas y post-proceso** más vivos, **HUD** con mejor jerarquía y legibilidad,
  **menús/pantallas** más cohesionados y el **marco/botones (CSS)** con degradados y glow.
  Generadas en paralelo por 14 agentes (uno por región del único `index.html`); verificado en
  navegador (0 errores en consola, 5 mundos + título OK). Detalle completo en
  `progress/CAMBIOS-DISENO-v14.md`. _(82 cambios = pulido grande → sube el entero.)_
- **v13.1** — **Fondos, segunda pasada: mucha más densidad** (el usuario los seguía viendo
  simples). Cielos con bandas de color pixel-art, **nubes con panza sombreada** (dos tonos),
  textura y luz dentro de las siluetas, y una **capa de props cercanos** que pasa rápido:
  - **Barrio**: molino de viento girando en la colina, **tendederos con ropa que se mece**
    entre las casas, puertas con picaporte, marcos de ventana, rayos de sol, y un jardincito
    cercano con cerca de madera, arbustos y **girasoles que se balancean**.
  - **Parque**: parvada de pájaros ocasional, sombras y luces dentro de las copas, ramas,
    y una pradera cercana con **pasto alto que se mece, flores de 3 colores y setas**;
    semillas de diente de león flotando.
  - **Ciudad**: **luces rojas de antena parpadeando** en el skyline, cables colgando entre
    edificios **con gotas que resbalan**, bordes oscuros y cornisas, y **faroles cercanos
    con cono de luz** bajo la lluvia y charcos que destellan.
  - **Montaña**: aristas de las cumbres iluminadas por la luna, **cabaña con ventana cálida
    y humo**, y una cerca helada cercana con nieve en los postes y **cristales de hielo que
    destellan**.
  - **Castillo**: **telarañas** en los capiteles, **armaduras de guardia** con lanza y
    penacho (su yelmo brilla de vez en cuando), **candelabros de piso con velas** que
    parpadean, y motas de polvo flotando en la luz de los vitrales.
  - Rendimiento: 0.15–0.35 ms por cuadro — sigue sin impacto.
- **v13.0** — **Fondos rediseñados**: cada mundo gana capas de profundidad y vida ambiental
  (todo procedural; lo parpadeante/costoso respeta «Reducir efectos»):
  - **Barrio Humilde**: resplandor cálido del horizonte, sol con doble halo, colinas muy
    lejanas, casitas con dos tonos, puerta y ventanas encendidas, **humo en las chimeneas**
    y **pajaritos** que cruzan aleteando.
  - **Parque y Bosque**: banda de bosque azulado al fondo, **rayos de luz** que se cuelan
    entre las copas, niebla entre capas, árboles frondosos de copa redonda junto a las
    coníferas, hojas en dos tamaños y **mariposas**.
  - **Ciudad Lluviosa**: nubes de tormenta, **skyline doble** (lejano casi negro con
    antenas), azoteas con tinacos, una ventana que **parpadea**, **letreros de neón**
    rosa/cian con halo, lluvia en dos capas y **salpicaduras** al nivel del suelo.
  - **Montaña Nevada**: estrellas que titilan sobre la aurora, **luna con cráteres**,
    **triple cordillera**, pinos nevados al pie y ráfagas de **ventisca** con nieve en dos
    tamaños.
  - **Castillo de Sombra**: **arcos góticos** al fondo, **vitrales** morados y carmesí con
    brillo que palpita, pilares con capitel, **cadenas que se mecen**, halo de luz en las
    antorchas y **murciélagos** que cruzan de vez en cuando.
  - Rendimiento medido: 0.1–0.2 ms por cuadro (de un presupuesto de 16.6) — sin impacto.
- **v12.1** — **Los jefes se animan como Omi** (antes eran sprites tiesos):
  - **Para todos**: *squash & stretch* continuo por velocidad (se estiran al subir, se alargan
    al caer), **plastazo al aterrizar** (con polvito) y destello blanco al recibir daño.
  - **Telegrafía**: Rey Rata, Copo y Vale **se inflan y destellan en blanco** justo antes de
    lanzar su bola — el ataque se puede leer y esquivar.
  - **Personalidad**: el Escobón barre meneándose y se agacha antes de brincar · el Búho
    aletea y se inclina en la picada · el Rey Rata trota, anticipa el brinco y tiembla
    enfadado · Copo "respira" frío, tiembla antes de embestir y embiste inclinado · Vale
    flota y se mece (hechizada) · Many camina con pisada pesada, **se agacha creciendo antes
    del pisotón**, toma vuelo antes de embestir y enfadado tiembla con pulsos rojos.
- **v12.0** — **Pulido estético general** (a pedido; mismos personajes, misma paleta, todo procedural):
  - **Lenguaje visual común**: paneles y tarjetas con **esquinas redondeadas, degradados y doble
    borde**; la selección de menú ahora es una caja redondeada **con pulso** y acento dorado;
    títulos de pantalla con **subrayado dorado y diamantito** (en las ~15 pantallas).
  - **Título**: halo cálido que respira detrás del logo, polvo de estrellas flotante y sombras
    suaves que anclan al reparto al suelo.
  - **HUD**: barra superior con degradado y filo dorado; barra de jefe redondeada con degradado
    de vida; huecos de vidas redondeados.
  - **Diálogos**: retrato con **marco dorado** y fondo degradado, nombre en chip.
  - **Transiciones**: **iris circular** que se cierra/abre sobre Omi (con aro dorado) en vez del
    fundido plano.
  - **Mundo**: el bloque `?` "respira" con un brillo cálido (respeta «Reducir efectos»); tarjeta
    de intro con franja de los colores del cielo del mundo al que entras.
  - **Página**: fondo en capas con brillos suaves y halo alrededor del lienzo.
- **v11.1** — **Jefes finales más justos y música anti-fatiga**:
  - **Vale (5-3)**: 4→3 HP, camina más lento y brinca/lanza con mucho más espacio entre
    ataques (su bola también va más lenta). **Rey Rata final (5-4)**: 5→4 HP, brincos y bolas
    más espaciados y enfadado invoca menos ratones (máx. 2). **Many**: 7→6 HP, avisos de
    pisotón/embestida más largos (más telegrafiados), embestida más lenta, siempre 2 ondas de
    choque (antes 3 enfadado) y más descanso entre ataques. El modo Difícil sigue sumando
    +2 HP encima.
  - **Música**: la melodía y el arpegio pasan de onda cuadrada (chillona) a **triangular**
    (redonda y cálida); en **pasadas alternas la melodía baja una octava y suena más suave**
    (el tema "respira" en vez de martillar igual en cada vuelta); batería más discreta (los
    hats agudos eran lo que más cansaba) y volumen base ligeramente menor. Las composiciones
    no cambian — solo cómo suenan.
- **v11.0** — **Las 6 grandes** (sin tocar el rumbo de la historia, el diseño ni el elenco):
  - **Correr** 🏃: mantener el botón de acción (`X`/`Z`/`J`) acelera a Omi (estilo Mario:
    el mismo botón corre y dispara). Saltos más largos, speedruns más finos.
  - **Nadar** 🏊: el **agua ya no mata** (la de las alcantarillas y cualquier agua fuera del
    castillo). Caes con un chapuzón, braceas con el botón de salto y cerca de la superficie
    sales de un brinco. Burbujitas incluidas. **La lava del castillo sigue siendo mortal.**
  - **Salidas secretas** 🚪✨: en los niveles **x-2** de cada mundo (donde vive la bóveda)
    hay ahora una **puerta dorada** escondida en el cielo. Tomarla completa el nivel, se
    recuerda para siempre y **abre el nivel bonus del mundo** sin necesitar las 9 medallas.
    +2 logros: *Otra salida* y *Explorador total* (33 logros en total).
  - **Epílogo 100%** 💌: al lograr TODO (aventura + 60 medallas + todos los peces dorados +
    5 bonus + 5 salidas secretas) se abre en Extras una **escena final extra** (las cartas,
    Many de cartero, el Rey Rata barriendo su propia esquina…) con +1000 peces la primera vez
    y el logro *Corazón pleno*.
  - **Co-op local (2 jugadores)** 🐱🐶: actívalo en Extras — el **jugador 2 es Nikky**
    (flechas + `Shift`/`Enter`, o el mando; Omi usa `WASD` + `J`). Vidas compartidas, los
    enemigos y jefes persiguen al más cercano, quien cae reaparece junto a su compañero y
    si Nikky se rezaga más de una pantalla se teletransporta (nadie se queda atascado).
  - **Editor de niveles** 🛠️ (Extras): pinta suelo, bloques, `?`, pinchos, agua/lava,
    resortes, checkpoints y los 10 enemigos con el ratón o el dedo; elige tema y ancho
    (30–140), **pruébalo al instante** (PROBAR), se **autoguarda** y se comparte con un
    **código** (CODIGO/PEGAR), como las partidas.
- **v10.0** — **Las 20 mejoras** (sin tocar el rumbo de la historia, el diseño ni el elenco):
  - **Menú Extras** nuevo: Reto del día, Boss Rush, Jefes (práctica), Niveles bonus, Logros,
    Sound test y Modo espejo.
  - **Contenido**: **5 niveles bonus** de desafío puro (uno por mundo, sin checkpoints; se abren
    con 9 medallas del mundo, +500 peces la primera vez) · **Boss Rush** (los 6 jefes seguidos,
    con récord guardado) · **práctica de jefes** ya vencidos · **Reto del día** determinista
    (nivel + 2 modificadores por fecha: enemigos veloces, cronómetro 200, sin leche, espejo,
    suelo helado; +300 peces y racha) · **Modo espejo** (los 20 niveles invertidos, tras
    terminar la aventura) · **Modo Difícil** al empezar partida (sin checkpoints, jefes +2 HP,
    enemigos más rápidos, sin ayuda del modo tranquilo).
  - **Mecánicas**: power-up **burbuja-escudo** 🫧 (absorbe un golpe) · **bloques de estambre**
    (solo los rompe el estambre) · **dianas** que abren **puertas selladas** · **secreto por
    mundo** (bóveda de estambre con monedas y burbuja + repisa con pollito tras la puerta; se
    talla sobre cielo libre, nunca estorba el camino) · **45+ peces dorados** ✨ (3 por nivel en
    posiciones alcanzables; persisten para siempre y se cuentan en Mundos/Tienda/Estadísticas).
  - **Metas**: **30 logros** con aviso al desbloquearse y galería en Extras · **retos rotativos
    por nivel** (sin disparar / sin recibir daño / sin pisar enemigos; +50 peces, cambian a
    diario y se anuncian en la tarjeta del nivel).
  - **Comodidad**: **barra de progreso del nivel** en el HUD (con checkpoints y meta) ·
    **cronómetro speedrun** (total de la corrida, opcional) · **fantasma del mejor tiempo**
    (corre translúcido junto a ti; se actualiza al batir tu récord) · **exportar/importar
    partida con código** (para respaldar o cambiar de dispositivo) · **texto grande** y
    **velocidad del auto-avance** en diálogos · **vibración háptica** en móvil y **gesto de
    deslizar para disparar** · submenú **«Más ajustes»** en Opciones.
  - **Tienda**: 2 skins nuevas que piden peces dorados (esmeralda 15✦, medianoche 30✦) y
    **consumibles** («leche al empezar nivel» 150, «checkpoint extra» 200, máx. 3 c/u).
- **v9.0** — **Historia expandida** (misma trama, mismo rumbo, mismo final — solo más larga y
  detallada, sin personajes nuevos):
  - El **guion completo se reescribió ampliado**: de ~92 a ~169 cuadros de diálogo. Cada escena
    conserva sus hechos y su orden, pero gana contexto, emoción y humor (el ritual de leer las
    cartas «dos veces: ojos y corazón», el Búho que *vio pasar* a Vale, el Rey Rata que culpa
    al «frío» por su temblor, la soledad de Copo, el Rey Rata suplicando a su amo, etc.).
  - **5 escenas intermedias nuevas** en niveles que no tenían (una por mundo): 1-2 los tejados
    donde Vale le enseñó a saltar («mira la meta, no el hueco»), 2-2 Omi le cuenta a Nikky cómo
    es Vale, 3-2 los ruiditos bajo la calle lluviosa, 4-2 el frío y la estufa de casa, 5-2 el
    interior del castillo que huele a papel quemado.
  - **Callbacks que cierran círculos**: la lección del tejado reaparece en el careo con Vale
    hechizada; la firma «Tu hermana que no te olvida» presagia el reencuentro; el final ahora
    también cuenta qué fue del Rey Rata (barre el barrio), de Copo (ya no está solo) y de Omi.
  - Todo vive en un IIFE `addStoryV9` que reemplaza al guion v5 sin tocar `DESIGN_DATA`; las
    escenas ya vistas se siguen pudiendo saltar con `Esc`.
- **v8.0** — **23 mejoras de sistemas y comodidad** (sin tocar historia, diseño ni personajes):
  - **Auto-guardado**: al completar cada nivel se guarda la corrida (vidas, puntos, peces, doble
    salto) y **«Continuar» la retoma tal cual**. La pantalla de nivel completado lo confirma.
  - **Modo tranquilo** (Opciones): arrancas con el tope de vidas, enemigos y jefes ~15-20% más
    lentos y, tras 5 muertes en un nivel, reapareces con leche (ayuda anti-frustración).
  - **Estadísticas** (menú): tiempo jugado, niveles completados, enemigos vencidos, muertes,
    mejor combo, peces totales, medallas y récord de puntos. Todo persiste.
    (Desde v15.1 tiene una 2.ª página: **mapa de calor de muertes por nivel**.)
  - **Idioma ES/EN** (Opciones): toda la interfaz se traduce; la historia y los nombres de
    niveles son el contenido del juego y permanecen en español.
  - **Controles** (submenú de Opciones): **remapeo de teclas** (izquierda/derecha/saltar/
    agacharse/acción; las teclas de siempre no dejan de funcionar), **botones táctiles grandes**
    y **modo zurdo** (pads invertidos).
  - **Mando**: vibración (rumble) al recibir daño, golpear jefes y vencerlos.
  - **Tienda**: 3 skins nuevas — Omi rosa (600), dorado (1200) y fantasmal (1500).
  - **Mundos**: contador global de medallas (x/60) y mejor tiempo del nivel seleccionado.
  - **R = reinicio rápido** del nivel (mantener ~1 s, con barra de progreso).
  - **Nivel completado**: bonus de tiempo desglosado y medallas **nuevas** resaltadas («NUEVA!»).
  - **Pausa**: muestra el progreso del nivel (peces x/x y tiempo).
  - **Historia repetida saltable**: mantén Esc para saltar escenas **ya vistas**; opción de
    **auto-avance** de diálogos en Opciones. (El guion no cambia.)
  - **HUD**: «COMBO xN» durante la cadena aérea y temporizador **rojo parpadeante** bajo 100.
  - **Game Over**: «X: cargar partida» sin pasar por el menú.
  - **Ranuras**: confirmación antes de **sobrescribir** una partida ocupada.
  - **Buffer de disparo**: el estambre se guarda unos cuadros, como el salto.
  - **El silencio (M) se recuerda** entre sesiones y el aviso MUTE es más visible.
  - **Textos según dispositivo**: «Pulsa ENTER» / «Toca la pantalla» / «Pulsa A» con mando.
- **v7.2** — **10 mejoras de control y comodidad** (sin tocar historia, diseño ni personajes):
  1. **Salto de altura variable**: soltar el botón corta el ascenso (toques cortos = brincos chicos).
  2. **Rebote potenciado**: pisar un enemigo manteniendo el salto da un rebote alto (estilo Mario).
  3. **Soporte de mando (gamepad)**: cruceta/stick mueve, A salta (en menús acepta), B/X acción,
     Start pausa, Select atrás.
  4. **Auto-pausa** al perder el foco de la ventana o cambiar de pestaña; el audio se suspende y
     vuelve solo.
  5. **Móvil**: botón de **pausa táctil** (antes no se podía pausar/guardar en móvil) y los
     controles táctiles solo aparecen jugando, no en los menús.
  6. **HUD más informativo**: monedas del nivel «12/30» (para la medalla ⭐) y peces «63/100»
     hacia la próxima vida.
  7. **Las pistas de los niveles por fin se ven**: los 17 `hint` que vivían en los datos ahora
     salen en la pantalla de intro, junto con tus medallas y mejor tiempo del nivel.
  8. **Confirmación en pausa** para «Reiniciar nivel» y «Menú principal» (un Enter de más ya no
     borra tu avance).
  9. **Volumen de música y efectos por separado** en Opciones (los guardados viejos migran solos).
  10. **La música se atenúa al pausar** (vuelve a su nivel al continuar).
- **v7.1** — **Arreglo: los jefes ya no se caen al agua de su arena**. El Rey Rata (3-4) caminaba
  directo al pozo de agua al iniciar la pelea y se perdía para siempre (combate imposible de
  terminar); el Rey Rata final (5-4) hasta **aparecía encima** de un pozo. Ahora: (1) los jefes
  nacen siempre sobre piso firme, (2) los jefes chicos dan media vuelta en el borde de un
  hueco/agua, y (3) si algo los tira a un pozo (un brinco mal caído), **vuelven a entrar a la
  arena** cayendo desde arriba en su puesto. Verificado en las 6 peleas.
- **v7.0** — **Pantalla completa real, partidas guardadas y banda sonora nueva**:
  - **Vista panorámica**: la resolución interna se adapta al aspecto del monitor (hasta 416px de
    ancho), así el juego **llena la pantalla** sin franjas negras y ves más nivel. Los fondos
    parallax y menús se reacomodan solos. Se quitó la **barra de controles** de abajo.
  - **Menú con `Esc`**: pausa con `Esc` (o `P`) → Continuar / **Guardar partida** / Reiniciar /
    Salir al menú.
  - **Partidas guardadas**: 3 ranuras manuales (nivel, vidas, puntos, peces, doble salto y fecha).
    Se guardan desde la pausa y se **cargan o borran** desde «Partidas» en el menú principal
    (`Enter` carga · `X` borra, con confirmación).
  - **Banda sonora nueva** al estilo de los plataformeros clásicos (composiciones originales):
    bajo *oom-pah*, acordes a contratiempo, batería NES (bombo/caja/hi-hat por corcheas), las
    notas ahora **respetan su duración** (legato/staccato), vals con campanitas en la nieve,
    tema *underground* en las alcantarillas y ostinato tenso en el castillo.
  - **Sonidos nuevos**: aterrizaje, golpe a bloques (`tonk`), brinco de rana, picada del
    murciélago, «boo» del fantasma, bola de nieve, jingle propio de la estrella, aviso de
    **poco tiempo** (T=100) y *ding* que **sube de tono** con cada eslabón del combo.
- **v6.0** — **Gran actualización de animaciones y enemigos nuevos**:
  - **Salto con más vida**: *squash & stretch* continuo según la velocidad (se estira al despegar,
    se alarga al caer), sprite nuevo de **caída** (patitas abiertas), **mortal hacia adelante** en el
    doble salto con estelas (respeta «Reducir efectos»), **plastazo** al aterrizar, inclinación
    aérea hacia donde corres, trotecito al caminar y carita de **golpe** al recibir daño.
  - **4 enemigos nuevos** con diseño y animación propios, repartidos por tema:
    🐸 **Rana** (Parque) — espera agazapada y brinca en arco hacia ti (se agacha para avisar);
    🦇 **Murciélago** (Alcantarillas y Castillo) — ronda aleteando y se lanza en picada si pasas
    por debajo; ⛄ **Muñeco de nieve** (Montaña) — lanza bolas de nieve en arco que rebotan
    (se infla y destella antes de tirar); 👻 **Gato fantasma** (Castillo) — solo avanza cuando
    no lo miras; si volteas se tapa los ojos y se vuelve incorpóreo.
  - **Todos los enemigos ahora se animan**: el ratón trota, el volador aletea, la escoba se
    agacha antes de brincar, el lanzador y el muñeco telegrafían el disparo (se inflan +
    destello blanco), el pinchudo respira, el caparazón pateado **gira como rueda**.
  - **Animación de derrota**: pisotón = el enemigo queda **aplastado** y se desvanece;
    estambre/estrella/caparazón = sale **volando patas arriba** girando (estilo Mario).
  - Los niveles existentes se pueblan con la fauna nueva sin tocar su trazado (posiciones ya
    saneadas) y el castillo gana un fantasma extra cerca de la meta.
- **v5.0** — **Gran actualización de gráficos, historia y arreglos**:
  - **Gráficos**: fondos parallax rediseñados por mundo (sol y tejados en el Barrio, bosque en capas y
    hojas al viento en el Parque, ventanas encendidas y **relámpagos** en la Ciudad Lluviosa, **aurora
    boreal** y cumbres en la Montaña, estandartes, **brasas** y niebla en el Castillo). Suelo con textura
    y briznas de pasto, agua/lava con doble onda y **burbujas**, halo pulsante en la META, destellos en
    los peces, **estrella arcoíris** sobre el propio sprite, viñeta atmosférica sutil, barra de jefe con
    muescas de HP/color por daño/flash, y pantalla de título con logo en capas y estrella fugaz.
    (Todo respeta «Reducir efectos».)
  - **Historia**: el hilo de las **cartas quemadas** recorre los 5 mundos (la primera carta chamuscada
    en la intro, una carta de Vale que sobrevive en la nieve) y el **giro de Many se presagia** desde el
    Mundo 2 (el Búho, el Rey Rata tembloroso, Copo y la carta hablan de «una sombra gigante»). Dos
    escenas **nuevas**: el careo con el Rey Rata en 3-4 y el hallazgo de la carta al inicio del Mundo 4.
    Many ahora tiene motivo (nunca recibió una carta) y el final cierra el círculo: él reparte las cartas.
  - **Arreglos**: la compra **«+1 vida máxima» ahora persiste** (antes se perdía al volver a jugar);
    el contador de peces del HUD se reinicia al empezar partida; la medalla «rápido» y el mejor tiempo
    ya no se corrompen si el tiempo llega a 0; iconos de power/Nikky ya no pisan el temporizador del HUD;
    y la fila de pollitos de la intro queda centrada con 6 vidas.
- **v4.0** — **Gran actualización de contenido y calidad** (diseñada con un workflow multi-agente):
  - **Combos de pisotón**: encadena enemigos en el aire para puntuar 100→200→400→…→8000 y un **1UP** al 8.º eslabón, con **popups** flotantes. La cadena se reinicia al tocar suelo.
  - **Los peces 🐟 ahora sirven**: cada **100 = 1 pollito** (vida). Nueva **Tienda** (desde el menú) para gastar tu banco de peces en **skins de Omi** (con tinte visible: nieve, fuego, sombra) y **+1 vida máxima**.
  - **Medallas y mejor tiempo por nivel**: 3 medallas (⭐ todas las monedas · ❤️ sin morir · 🔺 rápido) y tu récord de tiempo, visibles al completar el nivel y en la pantalla de **Mundos**.
  - **Accesibilidad**: opción **«Reducir efectos»** que quita la sacudida de cámara y atenúa los destellos rojos de daño (fotosensibilidad/mareo).
  - **Rendimiento**: *culling* de enemigos lejanos a la cámara (no se simulan fuera de pantalla).
  - **Pulido**: frame de caída corregido, el temporizador ya no se «recarga» tras un Game Over por tiempo, y limpieza de código muerto.
  - Los guardados de v3 se **migran solos** (no se pierde progreso).
- **v3.0** — Nuevo **villano final: Many el Coloso 🐶**, un san bernardo gigante (el triple que Nikky).
  Tras vencer al Rey Rata en el castillo, Many irrumpe, **secuestra a Nikky** y se pelea contra él
  en una **2.ª fase** en la misma arena (pisotones con ondas de choque, embestidas pesadas, se enfada
  a media vida). Se le vence **pisándole** la cabeza. Nuevas escenas de historia (secuestro y final).
  Además: **menú de inicio mejorado** (Many en el reparto, fondo con luna, castillo y colinas) y se
  quitó la barra de controles en los menús (solo aparece jugando).
- **v2.3** — Arreglo de jefes: el Rey Rata (y los demás jefes) ya no **desaparece de golpe**
  al ser derrotado; ahora cae girando y se desvanece. Además el bucle del juego es **a prueba
  de fallos**: una excepción inesperada ya no congela el juego (antes eso causaba el *crash* al
  ganar), solo se registra en consola y el juego sigue.
- **v2.2** — El canvas ahora se renderiza a la **resolución real de la pantalla** (4K, Retina)
  usando `devicePixelRatio`, así el pixel-art se ve nítido a pantalla completa en monitores 4K
  en vez de estirar un lienzo pequeño. Se reajusta solo al cambiar de tamaño o entrar/salir de
  pantalla completa.
- **v2.1** — Arreglo del movimiento: el salto ya no se pierde en pantallas de alta tasa de
  refresco (>60Hz). Se añadió *coyote time* (saltar justo después de salir de un borde) y
  *buffer de salto* (la pulsación se guarda unos cuadros) para que el salto responda siempre.
- **v2.0** — Versión base de la aventura completa (5 mundos, 20 niveles).

## ▶️ Cómo ejecutarlo

**Opción simple:** abre `index.html` con doble clic en tu navegador.

**Con servidor local (usando pnpm):**

```bash
pnpm start
# o
pnpm dlx serve .
```

Luego abre la URL que te indique (normalmente `http://localhost:3000`).

## 🧪 Tests

```bash
pnpm test
```

Sin dependencias (usa `node:test`, incluido en Node). Son **34 invariantes** que, si se
rompen, rompen el juego **en silencio**: que los 20 niveles sean terminables y estén dentro
del mapa, que la historia llegue a Many y cierre en "Fin.", que no haya un `T("...")` sin
traducción (ese bug existió), que todo botón tenga nombre accesible, que nadie
re-minifique `DESIGN_DATA` ni reintroduzca los parches de arranque, que el **ambiente
siga colgando del volumen de efectos** (si no, el mute deja de silenciarlo sin avisar) y que
el **demo del título no pueda escribir en el guardado** (el bot llega a la meta de 1-1).

## ✏️ Cómo editar el juego

Los datos (niveles, guion, música) se editan **directo en `index.html`**, dentro del bloque
`DESIGN_DATA` (entre los marcadores `__DESIGN_START__` / `__DESIGN_END__`). Está en JSON
legible, indentado, línea por línea.

> **Regla desde v15:** si algo parece necesitar un parche que reescriba los datos al
> arrancar (como los viejos `addStoryV9` / `addEnemiesV6` / `addMusicV7`), ese parche está
> mal: el cambio va **en los datos**. Con parches, `DESIGN_DATA` deja de describir el juego
> real y editarlo se vuelve una trampa. Hay un test que falla si vuelven.

Después de tocar algo: `pnpm test` y luego juégalo.

## 🚫 Regla del proyecto: pnpm, nunca npm

Este proyecto **prohíbe `npm`**. Usa siempre **pnpm**:

- ✅ `pnpm install`, `pnpm start`, `pnpm dlx serve .`
- ❌ `npm install`, `npm start`, `npx ...`

El `package.json` declara `"packageManager": "pnpm@..."` y un guard en `preinstall`
que bloquea la instalación si se intenta con npm. No existe `package-lock.json`.
(De hecho el juego no tiene dependencias, así que ni siquiera necesitas instalar nada
para jugar — solo abrir el HTML.)

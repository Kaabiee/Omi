# 🎨 Omi — v14.0 · 82 mejoras de diseño visual

_2026-06-30 · pulido estético, **sin tocar la historia, los personajes ni el layout de los niveles**._

Generadas en paralelo por 14 agentes, cada uno dueño de una región distinta del único
`index.html` (todo procedural, sin assets externos). Verificado en navegador: 0 errores en
consola, los 5 mundos + título renderizan correctamente.

### Marco de página y botones (CSS) (5)
1. Halo del lienzo #game mas atmosferico: anillo interior con un toque dorado de acento (#ffd34d) sobre el borde violeta, un glow violeta mas amplio y una sombra de caida mas profunda. Da mas separacion del fondo y refuerza la familia de color (morado + dorado) sin tocar image-rendering ni la logica de fullscreen.
2. Boton de pantalla completa #fsBtn mas pulido: relleno con degradado violeta, borde un poco mas fino y redondeado, brillo interior sutil, sombra de caida y transicion suave. El estado :active hunde el boton con un degradado mas oscuro y sombra interior. Conserva posicion, tamano e icono.
3. Botones tactiles base #touch button con mas volumen: relleno en degradado violeta, brillo interior arriba y sombra de caida para que se vean como botones fisicos sobre el juego, con transicion suave en pulsacion. Mantiene tamano, forma circular, fuente y touch-action.
4. Botones de accion #bA (estrella/rosa) y #bJ (salto/azul) con halo de color a juego que los hace destacar como botones primarios, y un estado :active comun que los hunde con sombra interior y un leve desplazamiento. Conserva los colores de borde/texto que distinguen cada boton.
5. Boton de pausa #pauseBtn alineado con el #fsBtn mejorado: mismo degradado violeta, borde mas fino y redondeado, brillo interior, sombra y transicion suave, con :active hundido. Mantiene la coherencia visual entre ambos botones de esquina sin cambiar posicion, tamano ni el simbolo de pausa.

### Sprites de Omi, Vale y Nikky + render del jugador (6)
6. Omi idle: anade volumen y sombreado al gato. Borde de luz (H) en el lado izquierdo de la cabeza y el cuerpo, sombra dura (S) en el borde derecho y la base, y un nucleo de panza mas oscuro (m) para dar bulto. Mantiene la silueta 16x16, los ojos (WB) y la nariz (PP) intactos; solo agrega colores a la paleta inline (S/H/m).
7. Omi caminando (walk y walk2): aplica el mismo sombreado volumetrico que el idle (luz de borde H, sombra S, nucleo de panza m) para que el trotecito no se vea plano y combine con el idle. Conserva exactamente las dos poses de patas y la silueta 16x16; las puntas de los pies reciben una sombra suave (S).
8. Omi cayendo: refuerza el volumen de la pose de caida. Borde de luz (H) recorriendo todo el flanco izquierdo (orejas, mejilla y cabeza) para marcar la direccion de la luz, y un degradado suave (m) en la banda blanca de la panza para que se vea redonda en vez de plana. Misma silueta 16x16 y mismos ojos/nariz.
9. Vale: da forma cilindrica al cuerpo delgado con luz (H) a la izquierda y sombra media (s) a la derecha en cabeza y cuerpo, agrega brillo interior en las orejas y facetas mas oscuras (y) en la coronita dorada para que parezca con gemas. Conserva la silueta, los ojos, la nariz y el oro #ffd34d de la corona.
10. Nikky: anade luz superior brillante (H) y sombra suave (s) en el borde derecho de cabeza y cuerpo para darle bulto, y sombrea las manchas naranjas con un tono mas oscuro (o) para que se vean redondas en lugar de pegotes planos. Mantiene la silueta, los ojos (B), la nariz (PP), las manchas y las patitas grises (n).
11. Pulido del render del jugador: agrega una sombra de contacto (ovalo blando oscuro) bajo las patas que se encoge y aclara conforme el jugador esta mas en el aire, asentando al personaje en el suelo; ademas enriquece el tinte de estrella con un quinto color (violeta) para un arcoiris mas vivo. Usa clamp/MAX_FALL ya en ambito y una sola elipse (sin bucles por-pixel).

### Sprites de enemigos + animación (7)
12. Raton: mejor volumen y caracter. Anade sombreado inferior, lomo iluminado, oreja con borde interno rosado, hocico mas definido, brillo en el ojo y patas en dos tonos. Mantiene proc(14,9) intacto, solo redibuja dentro del mismo lienzo.
13. Escoba: mas volumen y caracter. Mango con veta de madera (luz/sombra a los lados), banda dorada con brillo superior, cerdas en tres tonos para dar profundidad y separacion. Mantiene proc(12,16) y los ojos en su sitio.
14. Mosca y disparador con mas caracter. La mosca gana cuerpo redondeado con brillo, alas con sheen iridiscente y ojos con chispa. El disparador (planta) gana volumen en el bulbo, labio inferior, dientes y reflejo en los ojos.
15. Spiky y caparazon (shell_walk) con mas relieve. El spiky gana borde de luz en las puas, cuerpo abultado con sombra inferior y ojos con chispa enojada. El caparazon gana segmentacion, manchas en dos tonos, brillo cenital y patitas iluminadas.
16. Paleta de la rana: tonos extra para dar volumen sin cambiar el grid. Reusa el char 'd' como sombra y agrega 'L' (verde brillo) y 'p' (panza rosada) que el sprite puede aprovechar; el lienzo y dimensiones no cambian.
17. Paleta del murcielago: colores reequilibrados para mas contraste y profundidad de membrana. Oscurece el contorno 'K', sube el morado medio 'm' de las alas y afina el negro de 'k' para que el aleteo tenga mas volumen; el grid no cambia.
18. drawEnemy: sombra de contacto bajo enemigos en el suelo (elipse oscura que se ajusta al ancho y se aclara al saltar) y un destello/aura calida extra al disparar. Todo respeta camara, no usa rand(), y los efectos parpadeantes/costosos van bajo reduceFx.

### Sprites de jefes + render de jefes (5)
19. Escobon: el palo de escoba pasa de un bloque plano marron a un mango cilindrico con luz lateral y veta, ojos mas amenazantes con ceja y brillo rojizo, atadura dorada con remache pulido y reflejo, y cerdas con volumen (mechones claros/oscuros y puntas desgastadas). Mismas dimensiones 20x24.
20. Buho: el cuerpo plano gana plumaje (vientre claro, plumas oscuras laterales, copetes/orejas), una ceja angulada que lo vuelve amenazante, discos faciales mas marcados, ojos con pupila y brillo, y un pico dorado en relieve con luz y sombra. Mismas dimensiones 20x20.
21. RatKing: la cabeza gana pelaje sombreado (mejillas oscuras, frente clara), una corona dorada con joyas/picos en relieve, ceja maligna, ojos con pupila brillante, hocico con nariz rosada, dientes y bigotes finos. Mismas dimensiones 20x20 y conserva el acento dorado de la corona.
22. Copo: el muneco de nieve plano gana volumen esferico (luz arriba-izq, sombra azulada abajo-der), cristales de escarcha que centellean, ojos de carbon con brillo, ceja enojada que lo vuelve amenazante, nariz-zanahoria y boton de carbon. Mismas dimensiones 20x22 y mantiene la familia fria de color.
23. drawBoss: anade una gran sombra de contacto ovalada bajo el jefe (le da peso y lo ancla al suelo), un aura/anillo de telegrafia pulsante cuando esta a punto de lanzar o embiste (refuerza el aviso de peligro), y un fogonazo de remate al morir (destello blanco que se expande al desplomarse). Todos los efectos nuevos respetan reduceFx y son deterministas respecto a la camara.

### Items, power-ups y objetos (meta, resorte, checkpoint…) (5)
24. Puerta-meta: madera con vetas y volumen, marco con luz superior y sombra inferior, panel hundido con bisel, nudos en la madera y pomo dorado con destello y sombra. Conserva el tamano 16x32 y la franja superior.
25. Corazon: silueta con mas volumen, contorno superior en rojo profundo, relleno claro arriba, sombra en el borde inferior-derecho y brillo especular nitido. Mantiene el grid 8x7.
26. Pollito: cuerpo con sombreado de volumen (lomo iluminado y vientre en sombra), mejilla rosada, ojo con punto de brillo, pico anaranjado con luz y patitas mejor definidas. Conserva el grid 9x9.
27. Pez (moneda) y estambre (proyectil): el pez gana lomo claro, vientre sombreado, branquia y brillo en el ojo manteniendo 12x8; el estambre 8x8 gana sombra base, hilo enrollado mas marcado y luz superior para leerse como bola redonda.
28. drawEntities (meta): el halo de la puerta-meta gana un anillo dorado intermedio para un degradado mas rico y dos chispas que orbitan la puerta (envueltas en reduceFx). Se conserva el dibujo del sprite, el texto META y todas las posiciones.

### Tiles y terreno (6)
29. Bloque ? con biselado real (luz arriba/izq, sombra abajo/der), remaches en las esquinas y signo de interrogacion mas marcado con sombra interior para un look mas volumetrico e invitador.
30. Ladrillo con mas profundidad: junta de mortero con sombra y luz (hueco grabado), cara superior iluminada y base oscurecida para que las hileras tengan relieve en vez de lineas planas.
31. Pinchos metalicos con mejor volumen: arista lateral derecha sombreada, brillo especular en la punta y base de anclaje oscura para que cada punta se vea afilada y tridimensional.
32. Bloque solido con bisel completo: filo de luz mas fino arriba/izquierda, sombra exterior mas honda en la arista abajo/derecha y una chispa pulida interior, dando aspecto de piedra tallada con volumen.
33. Lava/agua con mas profundidad: fondo del tile mas oscuro (degradado liquido) y una tercera microonda de espuma/destello en la superficie, todo deterministico respecto a c y G.t.
34. Plataformas moviles y que caen con relieve de tablon: filo de luz superior fino, vetas/juntas verticales y tornillos deterministas, y base biselada mas honda; las que caen ganan grano de madera mas calido. Mantiene colores y dimensiones (m.w x m.h).

### Fondo Mundo 1 — Barrio Humilde (6)
35. Cielo de tarde dorada mas rico: anade una banda alta calida extra y un degradado cenital sutil sobre las bandas existentes para un atardecer mas estratificado y atmosferico, sin tocar la logica.
36. Sol mas vivo: agrega un nucleo brillante interior y un destello superior, mas tres rayos volumetricos finos extra (respetando reduceFx) para una luz de atardecer mas calida y radiante.
37. Capa de parallax extra muy lejana: silueta de colinas brumosas detras de las colinas existentes (mas lenta) para dar profundidad atmosferica, determinista respecto a G.camX.
38. Nubes lejanas con tinte calido del atardecer: panza ligeramente dorada bajo las nubes altas para integrarlas en la luz de la tarde, sin alterar las nubes existentes.
39. Mas vida en el cielo: un tercer pajaro a otra altura/velocidad y una bandada lejana diminuta en V para poblar el atardecer; lo animado va envuelto en reduceFx.
40. Bruma calida volumetrica baja: une el suelo del barrio con una neblina dorada suave sobre la fila de casitas para asentar la escena en la luz de la tarde; determinista, plano y barato.

### Fondo Mundo 2 — Parque y Bosque (6)
41. Atmosfera del claro: anade un resplandor calido verde-dorado del dosel en lo alto del cielo y una banda de bruma en el horizonte del bosque, dando profundidad y un ambiente de luz filtrada entre las copas. Determinista (no depende de camX) y de bajo costo.
42. Bosque mas profundo en capas: detras de la fila azulada mas lejana se anade una cresta de niebla y una capa extra de coniferas tenues, reforzando la sensacion de bosque que se pierde en la distancia. Usa el mismo offset basado en camX (determinista) que el codigo existente.
43. Rayos de sol mas creibles: cada haz recibe un degradado vertical (mas brillante arriba, se desvanece abajo) y motas de luz flotando dentro del rayo, simulando polvo iluminado entre los arboles. Todo dentro del guard reduceFx existente para que el efecto suave/animado se desactive al reducir efectos.
44. Pulido de las copas cercanas: las coniferas reciben un borde de luz calida (rim-light) en la cima por donde entra el sol, y del frondoso cuelga una enredadera tenue con un pequeno destello. Refuerza el contraste claro/oscuro de las siluetas manteniendo el pixel-art (posiciones enteras).
45. Vida del sotobosque mas rica: las setas reciben un punteado claro en el sombrero y una sombra suave en el suelo, y se anade una segunda seta pequena al lado, haciendo la pradera mas frondosa y detallada sin cambiar su comportamiento ni posicion base.
46. Campo de polen y luz mas magico: las semillas de diente de leon ahora tienen un nucleo brillante con halo suave (estela de luz) en vez de simples puntos, dando un brillo flotante de bosque. Se mantiene exactamente la misma cantidad, movimiento y posiciones; solo se enriquece el dibujo de cada particula.

### Fondo Mundo 3 — Ciudad Lluviosa (6)
47. Skyline lejano: anade una bruma cian suave sobre el horizonte de torres y un fino brillo vertical de neon en algunas antenas, para mas profundidad atmosferica nocturna (la bruma es determinista por camX; el brillo de neon parpadeante va con guard reduceFx).
48. Edificios medios: anade un deposito de agua en la azotea (silueta urbana) y un fino reflejo vertical humedo que resbala por la fachada, para que los muros se vean mojados bajo la lluvia.
49. Faroles: anade un halo calido difuso alrededor de la lampara para que la luz lea como un resplandor real bajo la lluvia (el halo pulsante va con guard reduceFx).
50. Charcos: enriquece el charco con un reflejo dorado vertical de la lampara y un brillo de cabrilleo, para que el suelo mojado refleje el farol.
51. Rayo: durante el destello, anade una ramificacion bifurcada al relampago y un realce calido breve en las ventanas, para que el rayo se sienta mas electrico (todo dentro del guard reduceFx existente).
52. Lluvia: anade una tercera capa lejana de bruma/llovizna muy tenue detras de las dos existentes, para dar mas densidad y profundidad al aguacero (animada, va con guard reduceFx).

### Fondo Mundo 4 — Montaña Nevada (6)
53. Luna polar con halo: anade un degradado radial suave (frio-calido) alrededor de la luna antes del disco, dando un brillo atmosferico de noche polar sin tapar los crateres existentes.
54. Aurora mas viva: sobre las bandas existentes anade finos rayos verticales que titilan suavemente, reforzando la cortina de aurora boreal (dentro del guard reduceFx, determinista por banda).
55. Profundidad de cumbres: agrega una capa de cordillera muy lejana con neblina azulada detras de la triple cresta y un sutil rim-glow lunar en su arista, ampliando las capas de montana.
56. Cabana mas acogedora: anade chimenea, un derrame de luz calida que cae sobre la nieve bajo la ventana y un suelo nevado iluminado, intensificando la sensacion de refugio sin tocar la logica del humo.
57. Pinos nevados con volumen: sombrea el lado oscuro de cada pino con un azul frio y anade copetes de nieve nitidos en las copas, mejorando el relieve de los arboles helados.
58. Neblina baja en el horizonte: anade una banda de niebla suave que ondula lentamente sobre la base de las montanas, asentando las capas de fondo en la nieve (determinista por camX, ondulacion por tiempo no parpadeante).

### Fondo Mundo 5 — Castillo de Sombra (7)
59. Arcos goticos del fondo: se anade un reborde interior iluminado siguiendo la curva del arco y una dovela/clave central, dando volumen y lectura de piedra tallada a la silueta plana.
60. Vitrales: el halo difuso plano se convierte en un resplandor degradado y se anaden plomos (emplomado) horizontales/verticales para que el vidrio parezca de paneles, mas creible y luminoso.
61. Vitrales (continuacion): tras dibujar el ojival se anade el emplomado en cruz (lineas oscuras del plomo) y un reflejo claro, dando la textura caracteristica de vidriera gotica.
62. Pilares: la luz lateral plana gana profundidad con un acanalado (fluting) de tres ranuras verticales y un sombreado en el lado opuesto, mas una base/zocalo oscuro al pie de la columna.
63. Armaduras de guardia: se completa la silueta con hombreras (pauldrones), un escudo heraldico apoyado y una sutil sombra/reflejo en el pedestal, haciendolas leer como centinelas y no como bloques.
64. Antorchas: la llama plana gana un nucleo interior mas brillante (degradado de oro a rojo) y se anaden chispas/brasas ascendentes parpadeantes (protegidas por reduceFx) para dar vida al fuego.
65. Candelabros de piso: se anade un charco de luz calida bajo la base (degradado, con reduceFx) y goteo de cera en el brazo, asentando el candelabro sobre el suelo del salon con calidez.

### Partículas, restos y post-proceso (6)
66. pBurst ahora reparte tamanos de particula con mas variedad (1-3 px segun la velocidad: las mas rapidas son mas pequenas, como esquirlas) y suelta una chispa central brillante extra que da un golpe de luz al impacto. Se conserva la dispersion radial, la gravedad 0.14 y el conteo/velocidad originales.
67. pLand: el polvo de aterrizaje dura un poco mas y baja su gravedad para que se asiente con suavidad (mas sensacion de nubecilla de tierra), con tono calido claro coherente. pSpark: las chispas reciben un nucleo blanco mas brillante (#fffbe6) y vida ligeramente mayor para que centelleen mejor. Se mantienen conteo, dispersion y posiciones.
68. pSpark con nucleo mas brillante y vida algo mayor para un centelleo mas vistoso. Se conserva la dispersion radial simetrica y la gravedad 0 (chispas suspendidas).
69. drawParticles: curva de opacidad mejorada con fade-in rapido al nacer y fade-out suave (en vez de lineal plano), para que las particulas aparezcan/desaparezcan con mas gracia. Ademas, las particulas pequenas vivas reciben un sutil brillo aditivo (lighter) que las hace centellear como brasas/chispas. Posiciones enteras y logica intactas; brillo bajo guard reduceFx.
70. drawFx (restos de enemigos): al aplastar un enemigo (pisoton) deja un breve halo claro aditivo que se expande y desvanece, dando un destello de impacto; los restos lanzados dejan un tenue rastro descendente. Toda la transformacion, rotacion, escala y alpha originales se conservan; los anadidos van bajo guard reduceFx.
71. drawWorldFrame: la vineta atmosferica gana una parada intermedia para un degradado mas natural y profundo (en vez de saltar de 0 a 0.22). El flash de dano pasa de un tinte rojo plano a una vineta de dano roja (claro al centro, intenso en bordes) que se siente menos invasiva y mas cinematica; en modo reduceFx se mantiene un tinte plano tenue. Se conserva la duracion (G.flashT/30) y el factor de a11y.

### HUD en juego (5)
72. Barra superior del HUD: anade un sutil velo central oscuro detras de los iconos para mejorar la legibilidad sobre fondos claros, y un micro-brillo en el borde superior para dar profundidad de bisel. Mantiene altura, colores y datos.
73. Icono de pez del marcador de premios: agrega un destello dorado deslizante animado y determinista (basado en G.t, envuelto en reduceFx) que recorre el sprite del pez, dandole un acento de coleccionable mas vivo sin cambiar posicion ni el valor mostrado.
74. Indicador de combo aereo: lo enmarca en una capsula redondeada semitransparente con filo del color del combo, para que destaque como insignia momentanea en vez de texto suelto. Conserva texto, color, posicion y la condicion de combo.
75. Barra de progreso del nivel: convierte el riel plano en un carril redondeado con leve degradado y filo dorado, mejorando contraste y acabado; sigue siendo determinista respecto a la geometria. No cambia la posicion del jugador, meta ni checkpoints (dibujados despues).
76. Barra de vida del jefe: refuerza el marco con un segundo filo dorado interior tenue y un punto de luz especular en la esquina superior izquierda, dando acabado pulido y mejor jerarquia. No altera ancho, logica de HP ni el degradado de vida (dibujado despues).

### Menús y pantallas (6)
77. La luna del fondo de menu gana un halo suave (resplandor radial frio) que la separa del cielo y aporta profundidad y brillo, manteniendo la silueta creciente intacta.
78. La pantalla de titulo recibe una vineta oscura en los bordes y un suelo con degradado calido bajo el reparto, concentrando la atencion en el logo y dando mayor sensacion de escena con profundidad.
79. Las tarjetas de seleccion de mundo seleccionadas ganan un brillo superior interno y un resplandor dorado exterior pulsante, reforzando la jerarquia y el lenguaje dorado de la UI sin tocar el layout.
80. El numero de nivel de la pantalla de Intro recibe un halo dorado radial detras (y la palabra MUNDO un leve brillo), dando profundidad y haciendo que el ID destaque como elemento heroico de la pantalla.
81. La pantalla de Game Over gana un resplandor rojo radial detras de Omi y una vineta perimetral, unificando el tono dramatico y dando profundidad en lugar de un fondo plano.
82. La pantalla de victoria recibe un resplandor dorado calido y radial detras del reparto, reforzando el tono festivo y dando profundidad a los personajes sobre el cielo estrellado.

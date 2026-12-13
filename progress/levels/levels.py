# Los 16 niveles normales, rediseñados con estructura (v18.3).
# Reglas de diseño (fisica real): salto simple sube ~3.8 tiles -> escalones de
# hasta 3; doble salto (mundo 2+) ~6.5 tiles. Huecos: 2-3 caminando, 4-5 corriendo.
# Bloques ? a 3 tiles del piso (se golpean y se puede subir encima).
from painter import Level

def L11():   # 1-1 El Callejon de Omi — tutorial: bloques ?, tubos, un hueco, escalera final
    L = Level(58, "humble")
    L.set_start(2)
    L.coin_row(5, 10, 3)
    L.q(9, 9); L.brick(10, 9); L.q(11, 9, "milk"); L.brick(12, 9); L.q(13, 9)
    L.q(11, 5)
    L.coin(10, 7); L.coin(12, 7)
    L.enemy("mouse", 15)
    L.mesa(18, 2, 10, "B")                       # tubo bajo
    L.mesa(23, 2, 9, "B")                        # tubo alto
    L.coin_row(23, 8, 2)
    L.enemy("mouse", 26)
    L.gap(29, 2); L.coin_arc(28, 31, 8)
    L.q(35, 9); L.brick(36, 9, coin=True); L.q(37, 9)
    L.enemy("mouse", 39)
    L.gap(42, 2)
    L.stairs(45, 4, ch="#")                      # escalera estilo Mario hasta la meta
    L.mesa(49, 1, 8, "#")
    L.coin_row(48, 7, 2)
    L.enemy("mouse", 52)
    L.set_goal(55)
    return L

def L12():   # 1-2 Tejados Humildes — de tejado en tejado sobre los callejones
    L = Level(64, "humble")
    L.set_start(2)
    L.coin_row(3, 10, 3)
    L.block(6, 11)                                # caja para subir al primer tejado
    L.mesa(7, 7, 9, "B"); L.block(11, 8)          # casa 1 + chimenea
    L.q(8, 6); L.enemy("mouse", 9)
    L.gap(14, 2); L.coin_arc(13, 16, 7)
    L.mesa(16, 7, 8, "B"); L.block(21, 6, 1, 2)   # casa 2 (mas alta) + chimenea
    L.q(18, 5, "milk"); L.brick(17, 5); L.brick(19, 5)
    L.enemy("mouse", 20)
    L.gap(23, 3); L.coin_arc(22, 26, 6)
    L.mesa(26, 6, 9, "B")                         # casa 3
    L.q(27, 6, "yarn")                            # estambre: abre la boveda secreta
    L.coin_row(29, 8, 2)
    # plaza (suelo) con checkpoint
    L.checkpoint(33)
    L.q(35, 9, "coins3"); L.enemy("mouse", 34)
    L.mesa(36, 2, 10, "B")                        # cajas para subir a la torre
    L.mesa(38, 7, 7, "B")                         # casa 4 (la mas alta)
    L.mesa(39, 2, 5, "B")                         # torreon (repisa a la altura de la boveda)
    L.enemy("mouse", 42)
    L.gap(45, 2); L.coin_arc(44, 47, 6)
    L.mesa(47, 6, 8, "B")                         # casa 5 (debajo cuelga la diana)
    L.enemy("mouse", 50)
    L.gap(53, 2); L.coin_arc(52, 55, 7)
    L.mesa(55, 4, 9, "B")                         # casa 6 (bajo la salida secreta)
    L.heart(36, 6)
    L.coin_row(59, 11, 2)
    L.secret = 41                                 # boveda sobre la casa 4/5
    L.secret_exit = 56
    L.set_goal(61)
    return L

def L13():   # 1-3 La Carrera del Raton — lomas, una manada de ratones y un tramo con pinchos
    L = Level(70, "humble")
    L.set_start(2)
    L.coin_row(4, 10, 4)
    L.stairs(9, 2)                                # loma
    L.mesa(11, 4, 10)
    L.enemy("mouse", 13)
    L.gap(15, 2); L.coin_arc(14, 17, 8)
    L.mesa(17, 6, 10); L.enemy("mouse", 19); L.enemy("mouse", 21)
    L.q(19, 7, "milk"); L.brick(18, 7); L.brick(20, 7)
    L.mesa(23, 1, 11)
    L.spikes(25, 3)                               # zanja con pinchos
    L.coin_arc(24, 28, 8)
    L.mesa(29, 6, 11); L.q(31, 8, "star")
    L.enemy("mouse", 33)
    L.checkpoint(37)
    L.enemy("broom", 40)
    L.q(39, 9, "coins3")
    L.gap(43, 3); L.coin_arc(42, 46, 7)           # salto con carrera
    L.stairs(46, 3)
    L.mesa(49, 6, 9); L.coins_above(49, 6)
    L.enemy("mouse", 52)
    L.gap(55, 2); L.coin_arc(54, 57, 6)
    L.mesa(57, 4, 10); L.brick(58, 6); L.brick(59, 6)
    L.stairs(61, 2, up=False)
    L.enemy("mouse", 64)
    L.set_goal(67)
    return L

def L21():   # 2-1 Sendero del Parque — se estrena el doble salto
    L = Level(62, "park")
    L.set_start(2)
    for y in range(6, 11): L.coin(7, y)           # columna de peces: "salta dos veces"
    L.mesa(8, 7, 7)                               # loma alta (5 tiles: pide doble salto)
    L.enemy("frog", 11)
    L.coin_row(9, 5, 3)
    L.mesa(15, 2, 10)                             # bajada en dos escalones
    # arbol: tronco + copa (se sube por la copa)
    L.block(20, 8, 1, 4); L.oneway(18, 7, 5)
    L.coin_row(18, 6, 5)
    L.enemy("mouse", 23)
    L.q(26, 9); L.brick(27, 9); L.q(28, 9, "milk"); L.brick(29, 9)
    L.flyer("fly", 28, 6)
    L.checkpoint(32)
    L.gap(34, 3); L.coin_arc(33, 37, 7)
    L.block(39, 11); L.block(40, 10, 1, 2)        # banca/escalon
    L.mesa(41, 5, 9)
    L.enemy("frog", 43)
    L.block(48, 8, 1, 4); L.oneway(46, 7, 5)      # segundo arbol
    L.q(48, 4); L.brick(47, 4); L.brick(49, 4)
    L.flyer("fly", 44, 5)
    L.gap(51, 3); L.coin_arc(50, 54, 7)
    L.enemy("broom", 56)
    L.set_goal(59)
    return L

def L22():   # 2-2 Saltos entre Arboles — el suelo del bosque es un barranco: se va de copa en copa
    L = Level(68, "park")
    L.set_start(2)
    L.coin_row(3, 10, 3)
    L.gap(7, 21); L.gap(34, 28)                   # dos barrancos con un claro en medio
    def tree(x, top, cw=5, trunk_from=None):
        L.pillar(x, 1, top+1, "B")
        L.oneway(x-cw//2, top, cw)
    tree(9, 9); L.coin_row(8, 8, 3)
    tree(15, 7); L.enemy("frog", 15, y=7)
    L.mesa(19, 3, 11); L.pillar(19, 3, 11, "#")   # islote con resorte
    L.spring(20)
    tree(25, 5, 5); L.coin_row(24, 4, 3)
    L.q(25, 2, "coins3")
    tree(31, 8); L.flyer("fly", 30, 5)
    L.checkpoint(29)
    L.pillar(35, 3, 5, "B")                       # tronco ancho: su copa es la repisa de la boveda
    L.oneway(33, 8, 2)
    L.flyer("fly", 46, 9)
    L.mesa(43, 4, 10); L.pillar(43, 4, 10, "#"); L.spikes(45, 2)   # islote con espinas
    L.coin_arc(42, 47, 7)
    tree(50, 8); L.q(50, 5, "yarn")
    L.mesa(53, 3, 11); L.pillar(53, 3, 11, "#"); L.spring(54)
    L.enemy("broom", 55)
    tree(58, 9); L.coin_row(57, 8, 3)
    L.flyer("fly", 58, 4)
    L.mesa(62, 6, 12)
    L.heart(57, 3)
    L.checkpoint(64) if False else None
    L.enemy("mouse", 63); L.enemy("broom", 21)
    L.secret = 38
    L.secret_exit = 55
    L.set_goal(65)
    return L

def L23():   # 2-3 Claro de los Estambres — pradera con el gran arbol y montones de estambre
    L = Level(72, "park")
    L.set_start(2)
    L.coin_row(4, 10, 3)
    L.enemy("frog", 8)
    L.brick(10, 9, 4); L.q(12, 9, "yarn"); L.brick(13, 9, coin=True)
    L.gap(16, 2); L.coin_arc(15, 18, 8)
    L.stairs(19, 2); L.mesa(21, 5, 10)
    L.spring(22); L.coin_row(21, 4, 4)
    L.oneway(20, 5, 6)                             # repisa alta (se llega con el resorte)
    L.q(23, 2, "star")
    L.enemy("broom", 24)
    L.steps(26, [11])
    L.flyer("fly", 30, 7)
    L.spikes(31, 2)
    L.coin_arc(30, 33, 8)
    L.checkpoint(36)
    # el gran arbol del claro
    L.block(43, 6, 2, 6)
    L.oneway(39, 8, 10); L.oneway(40, 5, 8)
    L.coin_row(41, 4, 6)
    L.powerup(45, 7, "yarn")
    L.enemy("frog", 41, below=6, perch=True); L.flyer("fly", 44, 3)
    L.spring(38)
    L.enemy("mouse", 47)
    L.gap(50, 3); L.coin_arc(49, 53, 7)
    L.mesa(53, 6, 10); L.brick(54, 7, 3); L.q(55, 7, "coins3")
    L.enemy("broom", 57)
    L.spikes(60, 2); L.spring(62)
    L.mesa(63, 2, 9); L.coin_row(63, 8, 2)
    L.flyer("fly", 64, 5)
    L.enemy("frog", 67)
    L.set_goal(69)
    return L

def L31():   # 3-1 Lluvia en el Barrio — calle mojada, canales para nadar y toldos
    L = Level(62, "sewer")
    L.set_start(2)
    L.coin_row(4, 10, 3)
    L.block(8, 11); L.block(9, 10, 1, 2)          # escalinata de un portal
    L.oneway(10, 8, 4)                            # toldo
    L.q(11, 5); L.coin_row(10, 7, 4)
    L.enemy("mouse", 13)
    L.fluid(15, 4); L.coin_row(15, 11, 4)         # canal (se nada)
    L.flyer("bat", 17, 6)
    L.q(21, 9, "milk"); L.brick(20, 9); L.brick(22, 9)
    L.enemy("mouse", 24)
    L.mesa(26, 3, 10, "B"); L.enemy("shooter", 27)  # puesto de periodicos con tirador encima
    L.checkpoint(31)
    L.fluid(33, 5); L.oneway(34, 9, 3)            # canal ancho con pasarela
    L.coin_row(34, 8, 3)
    L.flyer("bat", 36, 4)
    L.enemy("mouse", 40)
    L.oneway(42, 9, 5); L.q(44, 6, "coins3")      # parada de autobus (techo) con banca
    L.block(43, 11, 3, 1)
    L.fluid(49, 3); L.coin_arc(48, 52, 8)
    L.stairs(53, 2, ch="B")
    L.mesa(55, 2, 10, "B"); L.coin_row(55, 9, 2)
    L.set_goal(59)
    return L

def L32():   # 3-2 Tuberias Goteantes — tubos de verdad, tiradores en sus bocas y canales
    L = Level(68, "sewer")
    L.set_start(2)
    L.coin_row(3, 10, 3)
    L.mesa(7, 2, 9, "B"); L.enemy("shooter", 7)    # tubo con tirador
    L.fluid(10, 5)
    L.mover(10, 9, 3, "h", 2, 0.7)
    L.mesa(16, 2, 8, "B")                          # tubo alto
    L.coin_row(16, 7, 2)
    L.mesa(19, 6, 10, "B")                         # tuberia horizontal (bajo la boveda)
    L.q(21, 7, "yarn")
    L.enemy("mouse", 23)
    L.fluid(25, 6); L.flyer("bat", 27, 6)
    L.mover(25, 9, 3, "h", 3, 0.8)
    L.checkpoint(33)
    L.mesa(35, 3, 5, "B")                          # torre de tubos = repisa hacia la boveda
    L.mesa(34, 1, 8, "B")
    L.coin(36, 4)
    L.enemy("mouse", 41)
    L.q(42, 9, "coin"); L.brick(43, 9, coin=True); L.brick(41, 9)
    L.fluid(45, 5); L.mover(46, 8, 2, "v", 3, 0.6)
    L.coin_row(45, 11, 5)
    L.mesa(51, 2, 9, "B"); L.enemy("shooter", 51)
    L.spikes(54, 2)
    L.mesa(56, 4, 9, "B"); L.q(53, 8, "star")
    L.flyer("bat", 60, 4)
    L.fluid(60, 2)
    L.heart(55, 4)
    L.set_goal(65)
    L.secret = 38
    L.secret_exit = 56
    return L

def L33():   # 3-3 El Gran Caparazon — pasillos con paredes para patear caparazones
    L = Level(72, "sewer")
    L.set_start(2)
    L.mesa(0, 1, 9, "B")
    L.coin_row(4, 10, 3)
    L.enemy("shell", 9)
    L.enemy("mouse", 13); L.enemy("mouse", 15)    # en fila: bolos para el caparazon
    L.mesa(18, 1, 10, "B")                         # pared de rebote
    L.q(10, 9, "milk"); L.brick(9, 9); L.brick(11, 9)
    L.fluid(20, 4); L.mover(20, 9, 3, "h", 1, 0.8)
    L.coin_row(20, 8, 4)
    L.mesa(25, 3, 10, "B"); L.enemy("shooter", 26)
    L.flyer("bat", 30, 6)
    L.checkpoint(31)
    L.enemy("shell", 34); L.enemy("shooter", 38)
    L.mesa(40, 1, 10, "B")
    L.q(36, 9, "coins3")
    L.fluid(42, 6); L.mover(43, 8, 2, "v", 3, 0.6)
    L.coin_arc(42, 48, 6)
    L.spring(49); L.mesa(51, 6, 8, "B")
    L.coin_row(51, 7, 6)
    L.flyer("bat", 54, 4)
    L.spikes(57, 2)
    L.fluid(59, 4); L.mover(58, 9, 3, "h", 3, 0.9)
    L.q(65, 9); L.brick(64, 9); L.brick(66, 9)
    L.set_goal(69)
    return L

def L41():   # 4-1 Primer Copo de Nieve — lomas nevadas suaves y la primera plataforma que cae
    L = Level(60, "snow")
    L.set_start(2)
    L.coin_row(4, 10, 3)
    L.stairs(8, 2); L.mesa(10, 5, 10); L.steps(15, [11])
    L.enemy("snowman", 12)
    L.q(12, 7, "milk"); L.brick(11, 7); L.brick(13, 7)
    L.gap(18, 4); L.faller(19, 9, 2); L.coin_row(19, 8, 2)
    L.enemy("mouse", 24)
    L.checkpoint(27)
    L.mesa(30, 6, 11); L.mesa(32, 2, 10)
    L.q(33, 7, "coins3")
    L.enemy("spiky", 35)
    L.gap(37, 2); L.coin_arc(36, 39, 8)
    L.enemy("mouse", 42)
    L.stairs(44, 3); L.mesa(47, 4, 9); L.coins_above(47, 4)
    L.enemy("snowman", 49)
    L.steps(51, [10, 11])
    L.set_goal(57)
    return L

def L42():   # 4-2 Cornisas Heladas — cornisas escalonadas unidas por plataformas que caen
    L = Level(66, "snow")
    L.set_start(2)
    L.coin_row(3, 10, 3)
    L.mesa(7, 4, 10); L.mesa(11, 4, 8)             # cornisa 1 y 2
    L.enemy("mouse", 9); L.q(12, 5, "yarn")
    L.gap(15, 4); L.faller(16, 8, 2)
    L.coin_row(16, 7, 2)
    L.spikes(15, 4) if False else None
    L.mesa(19, 5, 5); L.enemy("snowman", 21)       # cornisa 3 (alta: repisa de la boveda)
    L.coin_row(19, 4, 2)
    L.spikes(24, 4)                                 # grieta con carambanos al pie
    L.mesa(28, 4, 9); L.enemy("spiky", 30)
    L.checkpoint(33)
    L.enemy("mouse", 35)
    L.mesa(37, 3, 10); L.mesa(40, 4, 8)             # subida (aqui empieza la boveda)
    L.q(41, 4, "star")
    L.gap(44, 4); L.faller(45, 8, 2)
    L.mesa(48, 4, 9); L.enemy("broom", 50)
    L.coin_arc(44, 48, 6)
    L.mesa(52, 5, 9)                                # cornisa (bajo la salida secreta)
    L.enemy("spiky", 55)
    L.heart(53, 3)
    L.steps(57, [10, 11])
    L.secret = 24
    L.secret_exit = 52
    L.set_goal(63)
    return L

def L43():   # 4-3 Cumbre de la Ventisca — se sube a la cumbre y se baja al otro lado
    L = Level(72, "snow")
    L.set_start(2)
    L.coin_row(4, 10, 3)
    L.enemy("mouse", 8)
    L.stairs(10, 2); L.mesa(12, 4, 10)
    L.enemy("snowman", 14)
    L.gap(16, 3); L.faller(16, 8, 2)
    L.mesa(19, 4, 8); L.q(20, 4, "milk")
    L.enemy("spiky", 21)
    L.mover(23, 8, 2, "v", 3, 0.6)
    L.mesa(26, 5, 6); L.coin_row(26, 5, 3)         # ladera alta
    L.flyer("fly", 28, 2)
    L.mesa(31, 8, 5)                                # CUMBRE
    L.coin_row(32, 4, 6)
    L.q(34, 2, "star")
    L.enemy("spiky", 36)
    L.mesa(39, 4, 7); L.faller(43, 7, 2)
    L.gap(43, 3)
    L.mesa(46, 4, 9); L.q(47, 6, "coins3")
    L.enemy("mouse", 48)
    L.checkpoint(52)
    L.flyer("fly", 54, 6)
    L.spikes(55, 2); L.spring(58)
    L.mesa(59, 3, 8); L.faller(62, 7, 2)
    L.gap(62, 3); L.coin_arc(61, 65, 5)
    L.enemy("spiky", 66)
    L.set_goal(69)
    return L

def L51():   # 5-1 Puente de Sombra — un puente largo sobre la lava, con torres y tramos rotos
    L = Level(74, "castle")
    L.set_start(2)
    L.coin_row(4, 10, 3)
    L.fluid(8, 58)                                  # lava bajo todo el puente
    def tower(x, w=2, top=7):
        L.pillar(x, w, top, "B")
    tower(8, 2, 9)
    L.oneway(10, 9, 6)                              # puente
    tower(16, 2, 8); L.enemy("ghost", 16, y=8)
    L.oneway(18, 8, 5)
    L.q(20, 5, "milk"); L.brick(19, 5); L.brick(21, 5)
    tower(23, 3, 9); L.enemy("spiky", 24, y=9)
    L.coin_arc(26, 30, 7)                           # tramo roto: salto
    tower(31, 2, 9); L.enemy("shooter", 31, y=9)
    L.oneway(33, 9, 5); L.coin_row(33, 8, 5)
    tower(38, 2, 8)
    L.mover(40, 8, 2, "h", 4, 0.7)
    tower(48, 4, 9); L.enemy("shell", 50, y=9)
    L.q(49, 6, "coins3")
    L.oneway(52, 9, 4)
    tower(56, 2, 7); L.spring(57, below=7) if False else None
    L.enemy("ghost", 55, y=8)
    L.oneway(58, 8, 4); L.q(60, 5, "star")
    tower(62, 2, 9); L.enemy("spiky", 63, y=9)
    L.coin_arc(64, 67, 7)
    L.mesa(66, 8, 12)
    L.enemy("mouse", 68)
    L.spikes(67, 1)
    L.set_goal(71)
    return L

def L52():   # 5-2 Torre de Ceniza — salas del castillo: escaleras al piso alto, fosos de lava
    L = Level(78, "castle")
    L.set_start(2)
    L.coin_row(4, 10, 3)
    L.enemy("ghost", 9)
    L.fluid(11, 4); L.mover(11, 9, 2, "h", 2, 0.8)
    L.stairs(16, 3, ch="B")                         # escalera de piedra
    L.mesa(19, 6, 9, "B"); L.enemy("shooter", 22)
    L.q(20, 5, "yarn"); L.brick(19, 5); L.brick(21, 5)
    L.fluid(25, 3); L.coin_arc(24, 28, 6)
    L.mesa(28, 4, 9, "B"); L.enemy("spiky", 30)
    L.steps(32, [10, 11], "B")
    L.checkpoint(35)
    L.flyer("bat", 37, 5)
    L.fluid(38, 6); L.faller(38, 9, 2); L.faller(41, 9, 2)
    L.coin_row(38, 8, 5)
    L.mesa(44, 3, 10, "B"); L.mesa(47, 3, 5, "B")   # galeria alta (repisa de la boveda)
    L.q(46, 6, "coins3")
    L.enemy("ghost", 48, below=7)
    L.mesa(50, 2, 9, "B")
    L.fluid(52, 3); L.mover(52, 10, 2, "v", 1, 0.7)
    L.mesa(55, 6, 9, "B"); L.enemy("shell", 57); L.enemy("shooter", 60)
    L.heart(64, 4)
    L.spikes(61, 0) if False else None
    L.fluid(61, 2)
    L.spring(64); L.spikes(66, 2)
    L.mesa(68, 4, 8, "B"); L.coin_row(68, 7, 4)
    L.enemy("spiky", 70)
    L.steps(72, [9, 10, 11], "B")
    L.secret = 50
    L.secret_exit = 66
    L.set_goal(75)
    return L

LEVELS = {"1-1":L11,"1-2":L12,"1-3":L13,"2-1":L21,"2-2":L22,"2-3":L23,"3-1":L31,"3-2":L32,
          "3-3":L33,"4-1":L41,"4-2":L42,"4-3":L43,"5-1":L51,"5-2":L52}

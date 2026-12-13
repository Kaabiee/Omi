# Pintor de niveles de Omi: se pinta sobre una rejilla 14 x W y se convierte al
# formato de DESIGN_DATA (gaps, ground, solids, oneway, qblocks, ...).
H = 14
SOLID = set("#B?3MYSUbc")

class Level:
    def __init__(s, W, theme):
        s.W, s.theme = W, theme
        s.t = [["." for _ in range(W)] for _ in range(H)]
        for x in range(W):
            s.t[12][x] = "#"; s.t[13][x] = "#"
        s.coins, s.hearts, s.enemies, s.springs, s.cps = [], [], [], [], []
        s.powerups, s.movers, s.fallers = [], [], []
        s.start = (2, 12); s.goal = None; s.secret = None; s.secret_exit = None
    # ---- terreno
    def put(s, x, y, ch):
        if 0 <= x < s.W and 0 <= y < H: s.t[y][x] = ch
    def gap(s, x, w):
        for i in range(x, x+w):
            for y in range(H):
                if s.t[y][i] == "#": s.t[y][i] = "."
    def fluid(s, x, w, depth=2):        # agua (o lava en el castillo) en un hueco del suelo
        s.gap(x, w)
        for i in range(x, x+w):
            for y in range(H-depth, H): s.t[y][i] = "~"
    def mesa(s, x, w, top, ch="#"):     # columna de terreno desde `top` hasta el suelo
        for i in range(x, x+w):
            for y in range(top, 12): s.t[y][i] = ch
            if ch == "#":
                s.t[12][i] = "#"; s.t[13][i] = "#"
    def pillar(s, x, w, top, ch="B"):   # columna hasta el fondo del mapa (en medio de un pozo)
        for i in range(x, x+w):
            for y in range(top, H): s.t[y][i] = ch
    def block(s, x, y, w=1, h=1, ch="B"):
        for i in range(x, x+w):
            for j in range(y, y+h): s.put(i, j, ch)
    def oneway(s, x, y, w):
        for i in range(x, x+w):
            if 0 <= i < s.W and s.t[y][i] == ".": s.put(i, y, "=")
    def stairs(s, x, n, base_top=12, up=True, ch="#", w=1):
        for k in range(n):
            xx = x + k*w if up else x + (n-1-k)*w
            s.mesa(xx, w, base_top-(k+1), ch)
    def steps(s, x, tops, ch="#"):     # una columna por escalon con su altura exacta
        for i, top in enumerate(tops): s.mesa(x+i, 1, top, ch)
    def q(s, x, y, item="coin"):
        s.put(x, y, {"coin":"?","coins3":"3","milk":"M","yarn":"Y","star":"S","chick":"U"}[item])
    def brick(s, x, y, w=1, coin=False):
        for i in range(x, x+w): s.put(i, y, "c" if coin else "b")
    def spikes(s, x, w):
        for i in range(x, x+w): s.put(i, s.floor(i)-1, "^")
    # ---- consultas
    def floor(s, x, below=0, oneway=True):
        for y in range(below, H):
            if s.t[y][x] in SOLID or (oneway and s.t[y][x] == "="): return y
        return H
    # ---- cosas
    def coin(s, x, y): s.coins.append([x, y])
    def coin_row(s, x, y, n):
        for i in range(n): s.coins.append([x+i, y])
    def coin_arc(s, x0, x1, y_top):
        n = x1-x0
        for i in range(n+1):
            k = abs((i - n/2) / (n/2 if n else 1))
            s.coins.append([x0+i, y_top + round(k*k*2)])
    def coins_above(s, x, w, lift=1):
        for i in range(x, x+w): s.coins.append([i, s.floor(i)-lift])
    def heart(s, x, y): s.hearts.append([x, y])
    def enemy(s, typ, x, below=0, y=None, perch=False):
        # por defecto los enemigos van al piso SOLIDO (no se suben solos a una copa/toldo)
        if y is None: y = s.floor(x, below, oneway=perch)
        s.enemies.append({"type": typ, "x": x, "y": y})
    def flyer(s, typ, x, y): s.enemies.append({"type": typ, "x": x, "y": y})
    def spring(s, x, below=0): s.springs.append({"x": x, "y": s.floor(x, below)-1})
    def checkpoint(s, x):
        assert s.t[12][x] == "#" and all(s.t[y][x] == "." for y in range(9, 12)), "checkpoint sin suelo bajo en x=%d" % x
        s.cps.append({"x": x})
    def powerup(s, x, y, typ): s.powerups.append({"x": x, "y": y, "type": typ})
    def mover(s, x, y, w=3, axis="h", rng=4, speed=0.7): s.movers.append({"x": x, "y": y, "w": w, "axis": axis, "range": rng, "speed": speed})
    def faller(s, x, y, w=2): s.fallers.append({"x": x, "y": y, "w": w})
    def set_start(s, x): s.start = (x, s.floor(x))
    def set_goal(s, x): s.goal = (x, s.floor(x))

    # ---- conversion al formato del juego
    def to_cfg(s, base):
        t, W = s.t, s.W
        cfg = {k: base[k] for k in ("id", "world", "name", "theme", "hint", "boss") if k in base}
        cfg["w"] = W
        cfg["startX"], cfg["startY"] = s.start[0], s.start[1]
        if s.goal:
            cfg["goalX"] = s.goal[0]; cfg["goalY"] = s.goal[1]-2
        gaps = []; x = 0
        while x < W:
            if t[12][x] != "#":
                x0 = x
                while x < W and t[12][x] != "#": x += 1
                gaps.append({"x": x0, "w": x-x0})
            else: x += 1
        def runs(ch, y):
            out = []; x = 0
            while x < W:
                if t[y][x] == ch:
                    x0 = x
                    while x < W and t[y][x] == ch: x += 1
                    out.append((x0, x-x0))
                else: x += 1
            return out
        ground, solids, oneway, spikes, lava = [], [], [], [], []
        for y in range(H):
            for (x0, w) in runs("#", y):
                if y >= 12: continue          # filas 12-13 ya son suelo (salvo huecos)
                ground.append({"x": x0, "y": y, "w": w, "h": 1})
            for (x0, w) in runs("B", y): solids.append({"x": x0, "y": y, "w": w, "h": 1})
            for (x0, w) in runs("=", y): oneway.append({"x": x0, "y": y, "w": w})
            for (x0, w) in runs("^", y): spikes.append({"x": x0, "y": y, "w": w})
            for (x0, w) in runs("~", y): lava.append({"x": x0, "y": y, "w": w, "h": 1})
        # suelo en filas 12-13 dentro de un hueco (p.ej. pilares) -> ground
        for y in (12, 13):
            for (x0, w) in runs("#", y):
                if any(g["x"] <= x0 < g["x"]+g["w"] for g in gaps): ground.append({"x": x0, "y": y, "w": w, "h": 1})
        qmap = {"?":"coin","3":"coins3","M":"milk","Y":"yarn","S":"star","U":"chick"}
        qb, bricks = [], []
        for y in range(H):
            for x in range(W):
                c = t[y][x]
                if c in qmap: qb.append({"x": x, "y": y, "item": qmap[c]})
                elif c == "b": bricks.append({"x": x, "y": y})
                elif c == "c": bricks.append({"x": x, "y": y, "item": "coin"})
        cfg.update({"gaps": gaps, "ground": ground, "solids": solids, "oneway": oneway,
                    "qblocks": qb, "bricks": bricks, "spikes": spikes, "lava": lava,
                    "coins": s.coins, "hearts": s.hearts, "enemies": s.enemies,
                    "springs": s.springs, "checkpoints": s.cps, "powerups": s.powerups,
                    "movers": s.movers, "fallers": s.fallers})
        if s.secret is not None: cfg["secretX"] = s.secret
        if s.secret_exit is not None: cfg["secretExitX"] = s.secret_exit
        # sanidad
        keep = []
        for c in s.coins:
            if 0 <= c[0] < W and 0 <= c[1] < H and t[c[1]][c[0]] in ".~" and c not in keep: keep.append(c)
            else: print("  [aviso]", base["id"], "moneda descartada", c)
        s.coins[:] = keep
        cfg["coins"] = keep
        for e in s.enemies:
            assert 0 <= e["x"] < W, (base["id"], "enemigo fuera", e)
        return cfg

    def ascii(s):
        return "\n".join("".join(r) for r in s.t)

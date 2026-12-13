# Genera los niveles rediseñados y los hornea en DESIGN_DATA.levels de index.html.
# Uso: python3 build.py [--write]
import json, sys, os
sys.path.insert(0, os.path.dirname(__file__))
from levels import LEVELS as DESIGNS

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "index.html")
OUTJ = os.path.join(os.path.dirname(__file__), "new_levels.json")
s = open(SRC).read()
S, E = "/*__DESIGN_START__*/", "/*__DESIGN_END__*/"
a, b = s.index(S)+len(S), s.index(E)
seg = s[a:b]
body = seg[seg.index("var DESIGN_DATA")+len("var DESIGN_DATA"):]
d = json.loads(body[body.index("=")+1:].strip().rstrip(";"))
old = {l["id"]: l for l in d["levels"]}

HINTS = {   # pistas que ya no decian la verdad
  "3-1": "Puedes nadar: en el agua pulsa salto para bracear.",
  "5-4": "El Rey Rata robó y quemó tus cartas. Libérala, a Vale. Cuatro golpes.",
}
ORDER = ["id","world","name","theme","w","startX","startY","goalX","goalY","boss","hint","secretX","secretExitX",
         "gaps","ground","solids","oneway","qblocks","bricks","spikes","lava","coins","hearts","enemies",
         "springs","checkpoints","powerups","movers","fallers"]
new_levels = []
for l in d["levels"]:
    lid = l["id"]
    if lid in DESIGNS:
        lv = DESIGNS[lid]()
        cfg = lv.to_cfg(l)
        if lid in HINTS: cfg["hint"] = HINTS[lid]
        new_levels.append(cfg)
    else:
        l = dict(l)
        if lid in HINTS: l["hint"] = HINTS[lid]
        new_levels.append(l)
json.dump(new_levels, open(OUTJ, "w"))

def fmt_level(l):
    keys = [k for k in ORDER if k in l] + [k for k in l if k not in ORDER]
    lines = ["  {"]
    for i, k in enumerate(keys):
        v = l[k]
        txt = json.dumps(v, ensure_ascii=False, separators=(",", ":")) if isinstance(v, (list, dict)) else json.dumps(v, ensure_ascii=False)
        lines.append('   "%s": %s%s' % (k, txt, "," if i < len(keys)-1 else ""))
    lines.append("  }")
    return "\n".join(lines)

if "--write" in sys.argv:
    txt = ' "levels": [\n' + ",\n".join(fmt_level(l) for l in new_levels) + "\n ],"
    i0 = seg.index(' "levels": [')
    # fin del array de niveles: siguiente clave de primer nivel
    i1 = seg.index('\n "story":', i0)
    newseg = seg[:i0] + txt + seg[i1:]
    body2 = newseg[newseg.index("var DESIGN_DATA")+len("var DESIGN_DATA"):]
    d2 = json.loads(body2[body2.index("=")+1:].strip().rstrip(";"))
    assert d2["story"] == d["story"] and d2["audio"] == d["audio"] and d2["art"] == d["art"]
    assert len(d2["levels"]) == 20
    open(SRC, "w").write(s[:a] + newseg + s[b:])
    print("escrito", len(new_levels), "niveles")
else:
    for lid in DESIGNS:
        print("=== " + lid); print(DESIGNS[lid]().ascii())

/* Tests de Omi — corren con `pnpm test`. Sin dependencias: usan node:test.
   No prueban "que el juego sea divertido" (eso se juega). Prueban los
   invariantes que, si se rompen, rompen el juego en silencio: que los datos
   sean coherentes, que la historia llegue al final, y que no se cuele un texto
   sin traducir. Cada test de aca nacio de un bug real. */
const { test, describe } = require("node:test");
const assert = require("node:assert");
const fs = require("node:fs");
const path = require("node:path");

const SRC = fs.readFileSync(path.join(__dirname, "..", "index.html"), "utf8");

// ---- helpers de extraccion (el juego es un solo HTML, no hay modulos) ----
function designData() {
  const S = "/*__DESIGN_START__*/", E = "/*__DESIGN_END__*/";
  const seg = SRC.slice(SRC.indexOf(S) + S.length, SRC.indexOf(E));
  const body = seg.slice(seg.indexOf("var DESIGN_DATA") + "var DESIGN_DATA".length);
  return JSON.parse(body.slice(body.indexOf("=") + 1).trim().replace(/;$/, ""));
}
function literal(name) {
  const m = SRC.match(new RegExp("const " + name + "\\s*=\\s*\\{[\\s\\S]*?\\n\\};"));
  if (!m) throw new Error("no encontre el literal " + name);
  return new Function("return " + m[0].replace(new RegExp("const " + name + "\\s*="), "").replace(/;$/, ""))();
}
const D = designData();

describe("estructura del archivo", () => {
  test("el script parsea", () => {
    const scripts = [...SRC.matchAll(/<script>([\s\S]*?)<\/script>/g)];
    assert.equal(scripts.length, 1, "se esperaba un solo <script>");
    assert.doesNotThrow(() => new Function(scripts[0][1]));
  });

  test("DESIGN_DATA esta des-minificado (diffeable)", () => {
    // Regresion de v15: antes era UNA linea de 43.761 chars, imposible de revisar.
    const longest = Math.max(...SRC.split("\n").map(l => l.length));
    assert.ok(longest < 2000, "hay una linea de " + longest + " chars: se re-minifico algo");
  });

  test("no volvieron los parches que v15 aplano", () => {
    // Si alguien reintroduce un IIFE de parche, DESIGN_DATA vuelve a mentir
    // sobre el juego real. Preferimos editar los datos directamente.
    for (const p of ["addMusicV7", "addStoryV9", "addEnemiesV6"]) {
      assert.ok(!SRC.includes("(function " + p + "(){"), p + " volvio a aparecer");
    }
  });

  test("nadie muta SCENES despues del arranque", () => {
    // Regresion de v16.4: SCENES.epilogo100 se inyectaba con un parche suelto
    // (SCENES = d.story.scenes es una REFERENCIA: el parche mutaba los datos).
    // El test de arriba no lo pillaba porque solo busca los tres nombres viejos.
    const muts = [...SRC.matchAll(/SCENES\s*[.[][^\n]*?=(?!=)/g)]
      .filter(m => !/^SCENES\s*=/.test(m[0]));
    assert.deepEqual(muts.map(m => m[0]), [],
      "mutacion de SCENES fuera de applyDesign: va en DESIGN_DATA.story.scenes");
  });
});

describe("niveles", () => {
  test("son 20: 5 mundos x 4", () => {
    assert.equal(D.levels.length, 20);
    for (let w = 1; w <= 5; w++) {
      assert.equal(D.levels.filter(l => l.world === w).length, 4, "mundo " + w);
    }
  });

  test("cada nivel tiene id coherente con su mundo y es unico", () => {
    const seen = new Set();
    D.levels.forEach((l, i) => {
      assert.match(l.id, /^[1-5]-[1-4]$/, "id raro en indice " + i + ": " + l.id);
      assert.equal(Number(l.id.split("-")[0]), l.world, "id vs world en " + l.id);
      assert.ok(!seen.has(l.id), "id duplicado: " + l.id);
      seen.add(l.id);
    });
  });

  test("cada nivel se puede terminar: tiene meta o jefe", () => {
    for (const l of D.levels) {
      assert.ok(l.goalX != null || l.boss, l.id + " no tiene ni goalX ni boss: es intransitable");
    }
  });

  test("la meta y el inicio caen dentro del ancho del nivel", () => {
    for (const l of D.levels) {
      assert.ok(l.w > 0, l.id + " sin ancho");
      assert.ok(l.startX >= 0 && l.startX < l.w, l.id + " arranca fuera del mapa");
      if (l.goalX != null) assert.ok(l.goalX > l.startX && l.goalX < l.w, l.id + " meta fuera del mapa");
    }
  });

  test("ningun enemigo arranca fuera del mapa", () => {
    for (const l of D.levels) {
      for (const e of (l.enemies || [])) {
        assert.ok(e.x >= 0 && e.x < l.w, l.id + ": enemigo " + e.type + " en x=" + e.x + " (ancho " + l.w + ")");
        assert.ok(e.y >= 0, l.id + ": enemigo " + e.type + " en y=" + e.y);
      }
    }
  });

  test("la fauna de cada mundo quedo horneada (no dependemos de un parche)", () => {
    // v15: antes casi todo era "mouse" y addEnemiesV6 lo reescribia al arrancar.
    const tipos = w => new Set(D.levels.filter(l => l.world === w)
      .flatMap(l => (l.enemies || []).map(e => e.type)));
    assert.ok(tipos(2).has("frog"), "mundo 2 sin ranas");
    assert.ok(tipos(3).has("bat"), "mundo 3 sin murcielagos");
    assert.ok(tipos(4).has("snowman"), "mundo 4 sin munecos de nieve");
    assert.ok(tipos(5).has("ghost"), "mundo 5 sin fantasmas");
  });
});

describe("historia", () => {
  const scenes = D.story.scenes;

  test("toda escena referida por SCENE_BEFORE existe", () => {
    const sb = literal("SCENE_BEFORE");
    for (const [lvl, name] of Object.entries(sb)) {
      assert.ok(scenes[name], "SCENE_BEFORE[" + lvl + "] apunta a la escena inexistente '" + name + "'");
    }
  });

  test("el final llega hasta Many y cierra", () => {
    // La cadena real: ratking final -> manyKidnap -> Many -> ending -> WIN.
    assert.ok(scenes.manyKidnap && scenes.manyKidnap.length, "falta la escena manyKidnap");
    assert.ok(scenes.ending && scenes.ending.length, "falta la escena ending");
    const fin = scenes.ending.map(b => b.text).join(" ");
    assert.match(fin, /Many/, "el final no menciona a Many: se re-horneo un ending viejo");
    assert.match(fin, /Fin\./, "el final no termina en 'Fin.'");
  });

  test("el epilogo del 100% esta en los datos (no en un parche)", () => {
    assert.ok(scenes.epilogo100 && scenes.epilogo100.length === 12,
      "epilogo100 debe vivir en DESIGN_DATA con sus 12 beats");
    assert.match(SRC, /startScene\("epilogo100"/, "nadie lanza el epilogo");
  });

  test("cada beat de cada escena tiene quien habla y que dice", () => {
    for (const [name, beats] of Object.entries(scenes)) {
      assert.ok(Array.isArray(beats) && beats.length, "escena vacia: " + name);
      beats.forEach((b, i) => {
        assert.ok(b.who, name + "[" + i + "] sin 'who'");
        assert.ok(b.text && b.text.trim(), name + "[" + i + "] sin texto");
      });
    }
  });
});

describe("audio", () => {
  test("existe el tema de cada mundo que usa THEME_MUSIC", () => {
    const tm = literal("THEME_MUSIC");
    for (const [theme, key] of Object.entries(tm)) {
      assert.ok(D.audio.themes[key], "el tema '" + theme + "' pide la musica '" + key + "' y no existe");
    }
  });

  test("estan los temas de pantalla que el juego pide por nombre", () => {
    for (const k of ["title", "boss", "victory", "gameover"]) {
      assert.ok(D.audio.themes[k], "falta la musica '" + k + "'");
    }
  });
});

describe("i18n", () => {
  test("toda llamada T(\"...\") tiene entrada en EN_TEXT", () => {
    // Este es EL bug de v14: T("PARTIDAS") existia, la entrada no, y la
    // pantalla se quedaba en espanol en modo ingles. Sin error, sin ruido.
    const EN = literal("EN_TEXT");
    const calls = [...new Set([...SRC.matchAll(/\bT\("((?:[^"\\]|\\.)*)"\)/g)].map(m => m[1]))];
    const missing = calls.filter(k => !(k in EN));
    assert.deepEqual(missing, [], "sin traducir: " + JSON.stringify(missing));
  });

  test("los anuncios de accesibilidad estan traducidos", () => {
    const EN = literal("EN_TEXT");
    const A = literal("A11Y_STATE");
    const missing = [...new Set(Object.values(A))].filter(v => !(v in EN));
    assert.deepEqual(missing, [], "estados sin traducir: " + JSON.stringify(missing));
  });
});

describe("v16: ambiente y demo", () => {
  test("el ambiente cuelga del volumen de efectos", () => {
    // Si ambGain se conectara a master en vez de a sfxGain, "Vol. efectos",
    // "Sonido: NO" y la tecla M dejarian de gobernar la lluvia y el viento.
    // El juego seguiria sonando: no hay error que avise. Solo el mute roto.
    assert.match(SRC, /ambGain\.connect\(sfxGain\)/, "el ambiente ya no cuelga de sfxGain");
  });

  test("el demo del titulo no puede escribir en el guardado", () => {
    // El bot del demo LLEGA a la meta de 1-1. Hoy no persiste nada porque el demo
    // se corta al entrar en CLEAR, justo antes de que se guarde — un orden fragil.
    // Estos guardias son la puerta de verdad: sin ellos, un cambio futuro que
    // adelante el guardado hace que el demo pise el "Continuar" del jugador.
    for (const fn of ["function writeSave()", "function saveAuto(nextLevel)", "function clearAuto()"]) {
      const i = SRC.indexOf(fn);
      assert.ok(i > 0, "no encontre " + fn);
      assert.match(SRC.slice(i, i + 700), /if \(G\.demo\) return;/,
        fn + " perdio el guardia 'if (G.demo) return;'");
    }
  });
});

describe("v18: motor de render y muerte", () => {
  test("la escala de render es entera", () => {
    // Con escala fraccionaria (p. ej. 8.77 en un MacBook) asomaban rayitas del
    // fondo entre tile y tile y los pixeles salian de dos anchos distintos.
    const i = SRC.indexOf("function fitCanvas()");
    const body = SRC.slice(i, i + 2500);
    assert.match(body, /ctx\.setTransform\(k, 0, 0, k, 0, 0\)/, "fitCanvas ya no usa una escala entera k");
    assert.match(body, /const w = VIEW_W \* k, h = VIEW_H \* k/, "el lienzo ya no mide VIEW x k");
  });

  test("la interpolacion se deshace siempre tras dibujar", () => {
    // Si render() lanzara y no se restauraran las posiciones reales, la fisica
    // seguiria desde posiciones interpoladas: el mundo "retrocederia" en silencio.
    assert.match(SRC, /try \{ render\(\); \} finally \{ if \(ipOn\) ipEnd\(\); \}/,
      "render() ya no esta envuelto en try/finally con ipEnd()");
  });

  test("morir dos veces en el mismo cuadro es imposible", () => {
    // Con la animacion de caida, Omi sigue en la escena unos cuadros: tocar a dos
    // enemigos a la vez restaria dos vidas si no hubiera este guardia.
    const i = SRC.indexOf("function hurtPlayerFor(p, fell)");
    assert.ok(i > 0, "no encontre hurtPlayerFor");
    assert.match(SRC.slice(i, i + 200), /if \(p\.dead\) return;/, "hurtPlayerFor perdio el guardia de p.dead");
  });

  test("salir del nivel cancela la animacion de muerte", () => {
    // Reiniciar o salir desde la pausa mientras Omi cae dejaba G.dying colgado.
    const i = SRC.indexOf("function spawnLevel(i)");
    assert.match(SRC.slice(i, i + 3000), /G\.dying=null/, "spawnLevel ya no limpia G.dying");
  });
});

describe("v18.3: diseño de niveles", () => {
  // reconstruye la rejilla de tiles de un nivel igual que buildLevel()
  function grid(l) {
    const W = l.w, t = Array.from({ length: 14 }, () => new Array(W).fill("."));
    const inGap = c => (l.gaps || []).some(g => c >= g.x && c < g.x + g.w);
    for (let c = 0; c < W; c++) if (!inGap(c)) { t[12][c] = "#"; t[13][c] = "#"; }
    const put = (x, y, v) => { if (y >= 0 && y < 14 && x >= 0 && x < W) t[y][x] = v; };
    (l.solids || []).forEach(s => { for (let r = 0; r < (s.h || 1); r++) for (let i = 0; i < s.w; i++) put(s.x + i, s.y + r, "B"); });
    (l.oneway || []).forEach(s => { for (let i = 0; i < s.w; i++) put(s.x + i, s.y, "="); });
    (l.qblocks || []).forEach(q => put(q.x, q.y, "?"));
    (l.bricks || []).forEach(b => put(b.x, b.y, "b"));
    (l.lava || []).forEach(s => { for (let r = 0; r < (s.h || 2); r++) for (let i = 0; i < (s.w || 1); i++) put(s.x + i, (s.y || 12) + r, "~"); });
    (l.ground || []).forEach(s => { for (let r = 0; r < (s.h || 1); r++) for (let i = 0; i < (s.w || 1); i++) put(s.x + i, s.y + r, "#"); });
    return t;
  }
  const solidCh = new Set(["#", "B", "?", "b", "="]);
  const regular = D.levels.filter(l => !l.boss);

  test("la meta y el inicio estan parados sobre piso firme", () => {
    for (const l of regular) {
      const t = grid(l);
      const fy = l.goalY != null ? l.goalY + 2 : 12, sy = l.startY != null ? l.startY : 12;
      assert.ok(solidCh.has(t[fy][l.goalX]), l.id + ": la meta flota (no hay piso bajo la puerta)");
      assert.ok(solidCh.has(t[Math.min(13, sy)][l.startX]), l.id + ": Omi empieza en el aire");
    }
  });

  test("los checkpoints estan a ras de suelo (alli reaparece Omi)", () => {
    // hurtPlayerFor reaparece en la fila 11 fija: un checkpoint sobre una loma metia a Omi en la tierra
    for (const l of regular) {
      const t = grid(l);
      for (const cp of (l.checkpoints || [])) {
        assert.equal(t[12][cp.x], "#", l.id + ": checkpoint x=" + cp.x + " sin suelo");
        for (let y = 9; y <= 11; y++) assert.equal(t[y][cp.x], ".", l.id + ": checkpoint x=" + cp.x + " enterrado");
      }
    }
  });

  test("ninguna moneda nace dentro de un bloque", () => {
    for (const l of D.levels) {
      const t = grid(l);
      for (const [x, y] of (l.coins || [])) assert.ok(t[y][x] === "." || t[y][x] === "~", l.id + ": moneda dentro de un bloque en " + x + "," + y);
    }
  });

  test("los niveles con secreto dicen donde va (y ahi hay cielo libre)", () => {
    for (const id of ["1-2", "2-2", "3-2", "4-2", "5-2"]) {
      const l = D.levels.find(x => x.id === id), t = grid(l);
      assert.ok(l.secretX != null && l.secretExitX != null, id + ": sin secretX/secretExitX");
      for (let c = l.secretX; c < l.secretX + 9; c++) for (let r = 1; r <= 6; r++)
        assert.equal(t[r][c], ".", id + ": algo ocupa el hueco de la boveda en " + c + "," + r);
      for (let c = l.secretExitX; c < l.secretExitX + 4; c++) for (let r = 1; r <= 6; r++)
        assert.equal(t[r][c], ".", id + ": algo ocupa el hueco de la salida secreta en " + c + "," + r);
    }
  });
});

describe("v18.2: identidad de los personajes", () => {
  const sprites = (D.art && D.art.sprites) || [];
  const byName = n => sprites.find(s => s.name === n);
  // color mas usado del sprite (sin transparencia)
  const mainColor = sp => {
    const cnt = {};
    for (const row of sp.grid) for (const ch of row) if (ch !== "." && sp.palette[ch]) cnt[sp.palette[ch]] = (cnt[sp.palette[ch]] || 0) + 1;
    return Object.entries(cnt).sort((a, b) => b[1] - a[1])[0][0];
  };
  const rgb = h => [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16));

  test("Omi sigue siendo un gato GRIS en todos sus cuadros", () => {
    // Pedido explicito del usuario: rediseñar sin que Omi cambie de color.
    for (const n of ["omi_idle", "omi_walk", "omi_walk2", "omi_jump", "omi_fall", "omi_hurt", "omi_crouch"]) {
      const sp = byName(n);
      assert.ok(sp, "falta el sprite " + n + " en DESIGN_DATA");
      const [r, g, b] = rgb(mainColor(sp));
      assert.ok(Math.max(r, g, b) - Math.min(r, g, b) < 28, n + ": el color principal ya no es gris (" + mainColor(sp) + ")");
      assert.ok(Math.max(r, g, b) < 140, n + ": Omi es gris OSCURO; el color principal salio demasiado claro");
    }
  });

  test("Omi es gordito: su cuerpo ocupa casi todo el ancho del sprite", () => {
    const sp = byName("omi_idle");
    const widest = Math.max(...sp.grid.map(r => r.replace(/^\.+|\.+$/g, "").length));
    assert.ok(widest >= 14, "omi_idle mide " + widest + "px de ancho: ya no es panzon");
  });

  test("los sprites del arte tienen filas parejas y paleta completa", () => {
    for (const sp of sprites) {
      const w = sp.grid[0].length;
      sp.grid.forEach((row, i) => {
        assert.equal(row.length, w, sp.name + ": la fila " + i + " mide distinto");
        for (const ch of row) if (ch !== ".") assert.ok(sp.palette[ch], sp.name + ": letra '" + ch + "' sin color");
      });
    }
  });
});

describe("v19: interfaz animada", () => {
  const body = (sig, n) => { const i = SRC.indexOf(sig); assert.ok(i > 0, "no encontre " + sig); return SRC.slice(i, i + (n || 900)); };

  test("las animaciones de interfaz respetan 'Reducir efectos'", () => {
    // Fotosensibilidad: con reduceFx la interfaz debe volver a ser instantanea.
    // Si alguien quita uiCalm() de estas puertas, todo se sigue moviendo sin aviso.
    for (const sig of ["function uiStartTransition(a, b)", "function uiSelBox(x,y,w,h,arrow)", "function uiPop(at, cx, cy, dur)", "function uiIn(at, dur, delay)"])
      assert.match(body(sig), /uiCalm\(\)/, sig + " ya no consulta uiCalm()");
  });

  test("la transicion de pantalla siempre se cierra (try/finally)", () => {
    // uiTrBefore hace ctx.save()+translate en el deslizamiento: si el dibujo de
    // la pantalla lanzara, sin el finally todo el juego quedaria desplazado.
    assert.match(SRC, /try \{ renderState\(\); \} finally \{ uiTrAfter\(slid\); \}/,
      "renderState() ya no esta envuelto en try/finally con uiTrAfter()");
  });

  test("el boton completa la frase antes de saltarla", () => {
    // Con la maquina de escribir, pulsar a media frase debe mostrarla entera,
    // no pasar a la siguiente (se perderia texto del guion sin leerlo).
    assert.match(body('case "STORY": {', 700), /if \(sceneTyping\(\)\)\{ G\.typeT=1e6; break; \}/,
      "STORY ya no completa la frase en curso antes de avanzar");
    for (const fn of ["function startScene(name, after)", "function sceneAdvance()"])
      assert.match(body(fn, 400), /G\.typeT=0/, fn + " ya no reinicia la maquina de escribir");
  });

  test("la interfaz no usa el reloj del juego para medir sus animaciones", () => {
    // G.t se congela en el hit-stop: un panel que se abre con G.t se trabaria.
    assert.match(body("function uiFrameBegin()"), /performance\.now\(\)/, "uiFrameBegin ya no usa el reloj real");
  });
});

describe("accesibilidad", () => {
  test("todo boton tiene nombre accesible", () => {
    const botones = [...SRC.matchAll(/<button[^>]*>/g)].map(m => m[0]);
    assert.ok(botones.length >= 7, "esperaba los botones de pantalla completa, pausa y tactiles");
    for (const b of botones) {
      assert.match(b, /aria-label=/, "boton sin aria-label: " + b);
    }
  });

  test("el lienzo se describe y existe la region viva", () => {
    assert.match(SRC, /<canvas[^>]*aria-label=/, "el canvas no tiene aria-label");
    assert.match(SRC, /id="a11y"[^>]*aria-live="polite"/, "falta la region viva #a11y");
  });

  test("hay red de seguridad para errores no atrapados", () => {
    assert.match(SRC, /addEventListener\("error"/, "sin handler global de error");
    assert.match(SRC, /addEventListener\("unhandledrejection"/, "sin handler de promesas");
  });
});

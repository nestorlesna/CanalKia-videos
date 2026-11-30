# PROGRESO_HISTORIAS — estado de los Shorts del banco de historias

> **Para retomar** (Claude Code u otra herramienta, abierta en `VideosKia/`):
> ```
> Leé PROGRESO_HISTORIAS.md y seguí GENERAR_VIDEOS.md. Hacé las historias de HISTORIAS_KIA.md
> desde la C1 en adelante, todo en Short (9x16), todas las que puedas.
> ```
> Pedido original del usuario (2026-11-29): todas las historias de `HISTORIAS_KIA.md`, desde la A1, **solo en Short**, con
> todo lo necesario para YouTube (video, miniatura, texto). Primero las poses/objetos nuevos; después los videos.

Última actualización: **2026-11-30**.

---

## 1. Estado

**Hechos: 9 de 53** (A1–A5, B1–B4). Cada uno tiene en `salida/`: `<clave>.short.mp4`, `.short.miniatura.png` y
`.youtube.txt`, con el check pasado. Todos con `"revisado": false` (falta el OK del usuario).

| # | Clave | Duración | Notas |
|---|---|---|---|
| A1 | `el-salto-que-no-llego` | 33,8 s | |
| A2 | `renga-con-drama` | 34,4 s | |
| A3 | `kia-vs-el-sillon` | 32,4 s | |
| A4 | `me-mandaron-reposo` | 29,1 s | |
| A5 | `tutorial-subirse-al-sillon` | 33,5 s | |
| B1 | `mi-vacuna-anual` | 29,2 s | `comida: true` |
| B2 | `mi-carnet-de-vacunas` | 28,6 s | |
| B3 | `el-dia-despues-de-la-vacuna` | 29,3 s | |
| B4 | `para-que-sirven-las-vacunas` | 30,8 s | |

**Pendientes: 44**, en este orden: C1–C5, D1–D5, E1–E5, F1–F5, G1–G4 (sensibles: el río), H1–H5, I1–I5, J1–J5, K1–K5.
Las claves están en `HISTORIAS_KIA.md` y ya cargadas en `guiones/guiones.csv` (formato `9x16`, estado `propuesto`).
Al terminar cada una: estado `guion listo` en el CSV y `node plantilla/make-video.mjs --checklist`.

**Todo lo nuevo que piden las 53 historias ya está construido** (poses, accesorios, objetos, sonidos; ver
`plantilla/README.md` → "Agregados para el banco de historias"). Probado en video: sillón, escalón, escalerita,
venda, collar, mesa-vete, vete, carnet, valija, gaviota, bichito, aro, corona, RENGA, SALTA, CUELGA, TRISTE, DIGNA, LAME.
**Sin probar todavía en un video** (mirar bien el primer contact sheet que los use): auto/paisaje/vidrio/boton +
VENTANILLA (H), playa/ola/piedra/arena (F), puente/agua/burbujas/brazos/chaleco + NADA (G), perros/reja/árbol + OLFATEA
(J), noche, cortina, mesa, ESCONDIDA (D), sonidos sintetizados (nadie los escuchó todavía).

---

## 2. Para revisar con el usuario

- Escuchar los sonidos sintetizados (`plantilla/sfx/splash.wav`, `slurp`, `estornudo`, `llaves`, `correa`, `bolsa`, `olas`,
  `viento`, `silbato`): se hicieron con `plantilla/sfx/generar-sfx.py` y no se oyeron. Si alguno suena mal, se cambia
  en el script o se reemplaza por uno CC0 (registrarlo en `CREDITOS.md`).
- Los detalles **"A confirmar"** de `HISTORIAS_KIA.md` (escalerita, reposo, hermano preocupado, etc.) siguen como estaban.
- Historias del río (G1–G4): la familia decide si se publican.
- Aprobar con `"revisado": true` en cada ficha.

---

## 3. Cómo se trabajó (lo que funcionó)

Por cada video, ~5–7 minutos:
1. Escribir `guiones/<clave>.json` (copiar la estructura de uno hecho, ej. `guiones/el-salto-que-no-llego.json`).
   `"formatos": ["9x16"]`, `"revisado": false`, `"notas": "HISTORIAS_KIA.md · <ID> (…)"`, bloque `youtube.9x16` con los
   avisos 🩺 🌊 🚗 🪨 🥕 que correspondan (textos en `HISTORIAS_KIA.md` → Avisos).
2. `node plantilla/make-video.mjs <clave>` (voz + check + contact sheet + miniatura). Para leer solo lo importante:
   `node plantilla/make-video.mjs <clave> 2>&1 | grep -E "✓|⚠|✗|passed|failed" | grep -vE "nested_structure|timeline_track_too_dense|composition_file_too_large|content_overlap|need 3:1"`
3. Mirar `videos/<clave>/9x16/snapshots/contact-sheet.jpg` y `salida/<clave>.short.miniatura.png`; corregir la ficha.
   Duraciones reales de cada frase: `videos/<clave>/audio_engine_meta.json`.
4. `node plantilla/make-video.mjs <clave> --render --no-snapshot` **en segundo plano** (incluye el check) y mientras tanto
   escribir la ficha siguiente. Máximo 2–3 procesos de navegador a la vez.

El cierre ya no se escribe: `{ "id": "NN", "kind": "cierre", "vo": "…" }` arma solo botón, campanita y ladrido.

---

## 4. Medidas y recetas que funcionaron en 9:16 (unidades del escenario)

- Visible: x −326…+326 (nada importante a la derecha de ~300). Cartel arriba hasta y ≈ −760. Subtítulo desde y ≈ +110.
- **Sillón**: `size 560` en `pos [230…260, 0]` → asiento en y ≈ −183. Kia arriba del asiento: `y −183…−190`, `sc 0.7–0.8`.
- **Escalerita** `size 240` en `pos [−60, 0]` → escalones: (x −140, y −64) · (x −66, y −125) · (x 8, y −186).
- **Escalón** `size 220` → alto 121 (Kia arriba: `y −121`).
- **Mesa de veterinaria** `size 400` → tabla en y −244 (Kia arriba: `y −244`, `sc 0.8`, `sombra: false`).
- **Veterinaria**: `puerta` `size 200` + `vete` `size 150` en `pos [x, −470]`. **No usar `cruz` para la veterinaria**
  (la X roja se lee como "prohibido"); `cruz` solo para "no / mal".
- **Paseo con correa**: papá `ma: 0.6` (con `ma: 1` la correa cruza toda la escena) + `{ "tipo": "correa", "a": "papa", "sag": 10 }` + `piso: 260`.
- **Humanos** en 9:16 con x entre −370 y 260 (son muy altos: se ven las piernas).
- **Globos con `pos` en una escena donde Kia se desplaza**: el globo se mueve con Kia → `pos` = posición deseada − desplazamiento de Kia.
- **Estrellas** (`estrella`) son amarillas sobre fondo amarillo: casi no se ven en grande. Para un "premio" usar `corona` o `check`.
- **Kia dormida arriba de algo**: efecto `zzz` con `alto 100–110` y `dy` positivo.
- **Pose con accesorio**: `{ "base": "RENGA_A", "vd": 1 }`, también dentro de `loop`/`seq` y en `cut` (si no, el accesorio desaparece al cambiar de pose).
- Miniatura de una escena `dormir` con otro texto: `"numero": null` + `"cartel": { "texto": "…" }`.
- Títulos del hook largos (8 letras) ya se achican solos.

Planeado pero sin probar (ajustar con el primer contact sheet):
- **Auto por dentro**: props en este orden: `paisaje` (pos [0, −380]) → `arbol` (con `mov` de derecha a izquierda) → `vidrio`
  (baja con `mov`) → `auto` (`pos [0, 250…300]`; ventanilla entre y ≈ −580 y −180). Kia `VENTANILLA` delante.
- **Río**: `puente` `size 900` `pos [0, 240]` → tablero en y ≈ −380; `agua` `pos [0, 480]` (adelante de Kia) → superficie en
  y ≈ −20. Kia nadando: `NADA_A/B` con `y` positiva (cuerpo bajo el agua).
- **Playa**: `playa` `pos [0, 400]` → arena desde y ≈ −250 (Kia parada en y 0 sobre la arena); `ola` atrás de Kia.
- **Escondida abajo de la mesa**: `mesa` va adelante de Kia (z por defecto) → solo asoman orejas y ojos.

---

## 5. Problemas ya resueltos en esta tanda (detalle en `plantilla/BITACORA.md`, filas 11-29)

- Líneas de `velocidad` que seguían titilando después de su `out` → corregido en el builder.
- Check que falla con `ERR_NETWORK_CHANGED` (GSAP y las fuentes vienen de internet) → no es de la ficha: repetir.
- Hojas de íconos con más de ~60 íconos no entran → `node plantilla/make-video.mjs --iconos=a,b,c`.
- Pose-lab con accesorios: `node plantilla/pose-lab.mjs "SENTADA:sv=1:cl=1,RENGA_A:vd=1"`.

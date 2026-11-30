# HISTORIAS_KIA — banco de historias para Shorts y videos

> **Estado de producción y cómo retomar:** ver [`PROGRESO_HISTORIAS.md`](PROGRESO_HISTORIAS.md).

> **Para el agente que lee esto:** cada historia de este archivo es un guion casi listo para pasar a ficha
> (`guiones/<slug>.json`) siguiendo `GENERAR_VIDEOS.md`. La voz de Kia ya está escrita (≤ 120 caracteres por escena) y la
> columna "En pantalla" dice qué pose, objetos, efectos y sonidos usar. Respetá el texto de la voz; ajustá solo lo técnico
> (tiempos, posiciones, overrides por formato). Si una historia pide algo 🆕 que todavía no existe, construilo primero
> (ver [Inventario de cosas nuevas](#inventario-de-cosas-nuevas-poses-objetos-y-sonidos)).

---

## Cómo usarlo (para el usuario)

Abrí la herramienta en la carpeta `VideosKia/` y pegá, por ejemplo:

```
Seguí GENERAR_VIDEOS.md. IDEA: la historia A1 de HISTORIAS_KIA.md
(usá su clave, escenas, voz y pantalla tal cual; ajustá solo lo técnico).
```

```
Seguí GENERAR_VIDEOS.md. Hacé las historias B3, E4 y K4 de HISTORIAS_KIA.md. SOLO_FICHAS: sí.
```

```
Seguí GENERAR_VIDEOS.md. Construí las cosas nuevas del lote 1 del Inventario de HISTORIAS_KIA.md
y después hacé todas las historias del escenario J.
```

- Cada historia trae su **clave** (slug). Al usarla, el agente agrega la fila a `guiones/guiones.csv` con estado
  `guion listo` (al final de este archivo están todas las filas listas para pegar, con estado `propuesto`).
- En la ficha, `"notas"` debería decir de dónde salió: `"HISTORIAS_KIA.md · A1"`.
- Las 🟡 **DERIVADAS** y 🔵 **INVENTADAS** tienen partes que no pasaron (o que no sabemos si pasaron). Están marcadas
  como **A confirmar**: leelas con tu hijo antes de publicarlas y cambiá lo que no sea como Kia.

---

## Lo que es verdad (la biblia de Kia)

Lo que contó la familia. Las historias 🟢 REAL salen directo de acá; las demás no lo pueden contradecir.

| # | Hecho real | Escenario |
|---|---|---|
| 1 | Jugando, saltó a un sillón, no llegó, se torció un poco la pata y anduvo renga. | A |
| 2 | Le dan su vacuna anual. | B |
| 3 | Se lame mucho las patas: los bulldogs franceses suelen tener alergias. | C |
| 4 | Cuando la van a sacar a pasear se pone tan nerviosa que se esconde en vez de dejarse poner el collar. | D |
| 5 | Cuando ve que juntan cosas para viajar va para un lado y para el otro, mira las valijas y corre, como diciendo "no me dejen". | E |
| 6 | En la playa juega con piedras: se las tirás, corre y las trae. Termina toda llena de arena. | F |
| 7 | Si la piedra (o lo que sea) cae al agua, llega a la orilla y se vuelve. | F |
| 8 | Desde un puente alto vio a su hermano bañándose en el río, saltó sin saber lo que había abajo y se hundía (patas cortas, un poco gordita). La salvó su hermano. | G |
| 9 | En el auto mira para afuera: se para en la puerta y aprieta el botón que baja el vidrio. No se sabe si sabe o si es casualidad. | H |
| 10 | En la veterinaria, aunque sea un control, desde que se da cuenta de que van a entrar hasta que se van tira para irse. | I |
| 11 | En la calle no les da bola a los otros perros, ni a los que quieren jugar ni a los que le ladran: mira para adelante y sigue. | J |

Y lo que ya está en el canal: se cree humana (y rottweiler), duerme todo el día ("Dormir" es el chiste fijo), ama la
pelota azul y lo que se le cae a mamá, acompaña al hermano al colegio, "pasea" al papá, no entiende la tecnología.

---

## Reglas de estas historias (además de las de `GENERAR_VIDEOS.md` §2)

1. **Privacidad:** siempre "mi hermano", "papá", "mamá". Ningún lugar identificable: ni el nombre de la playa, ni el río,
   ni el puente, ni la veterinaria (el cartel es una puerta con una cruz), ni la marca o patente del auto.
   Humanos genéricos de la cintura para abajo. **En el río**, del hermano se ven solo el agua que salpica y dos
   **brazos genéricos** (prop `brazos` 🆕), nunca la cara ni el cuerpo.
2. **Salud:** son historias de humor, no consejos veterinarios. Toda historia de salud (pata, vacuna, alergia,
   veterinaria) lleva el aviso 🩺 y **termina bien**. Nada de agujas en pantalla: el pinchazo es una estrellita y un
   `pop`.
3. **Peligro:** Kia nunca sufre en pantalla más de un segundo. Las historias del río, el auto y las piedras se cuentan
   tiernas y con el aviso que corresponde (🌊 🚗 🪨). El mensaje es siempre el seguro: chaleco cerca del agua, traba en
   los vidrios, pelota en vez de piedras chicas. Nada que un chico quiera imitar (saltar de un puente es "lo que NO hay
   que hacer", y lo dice Kia).
4. **Cuerpo:** "gordita" se dice con cariño ("redondita", "de huesos anchos", "panza feliz"). Nunca como burla.
5. **Comida:** solo la apta (zanahoria, pollito hervido, manzana sin semillas). Si aparece: `"comida": true` y aviso 🥕.

### Avisos para la descripción de YouTube

El 🥕 lo valida el script (`comida: true`). Los demás van **a mano** en la `descripcion`, después del bloque 🐾 y antes
de `{{CIERRE}}`:

| Aviso | Cuándo | Texto |
|---|---|---|
| 🩺 | pata, vacuna, alergia, veterinaria | `🩺 Esto es humor, no un consejo veterinario: ante cualquier duda con tu perro, consultá a tu veterinario.` |
| 🌊 | río, mar, agua | `🌊 Ojo: muchos perros de patas cortas y hocico chato, como los bulldogs franceses, no nadan bien. Cerca del agua: chaleco salvavidas y siempre con un adulto.` |
| 🚗 | auto, ventanilla | `🚗 Ojo: en el auto, que tu perro viaje con arnés o en su transportadora, y con la traba de los vidrios puesta.` |
| 🪨 | piedras en la playa | `🪨 Ojo: las piedras pueden gastar o romper los dientes, y las chicas se pueden tragar. Para jugar en la playa, mejor una pelota.` |
| 🥕 | aparece comida | `🥕 Ojo: no todo lo que comen los humanos es sano para los perros. Si dudás, preguntale a tu veterinario.` |

---

## Leyenda (cómo leer cada historia)

- **Base:** 🟢 REAL (pasó así) · 🟡 DERIVADA (sale de algo real, con partes inventadas) · 🔵 INVENTADA (encaja con
  Kia, no pasó). **A confirmar** = detalle inventado que conviene chequear con la familia.
- **Formato:** `Short` = solo 9:16 (entran todas las escenas). `16:9 + Short` = las dos; el Short usa solo las escenas
  con **★** en la columna `#` (`"short": true`).
- **Duración:** estimada con la voz real de Kia (~20 caracteres/s + ~1,2 s por escena). Los Shorts quedan en 25–45 s.
- **Tipo** = `kind` de la ficha: `hook`, `escena`, `ranking`, `dormir`, `cierre`.
- **En pantalla:** poses de Kia en MAYÚSCULAS (`SENTADA`, `CORRE`…), objetos/efectos/sfx en `código`. Las recetas
  ("receta 09") son las escenas de `guiones/presentacion-kia.json` de la tabla 6.2 de `GENERAR_VIDEOS.md`.
  **Cierre estándar** = `APRIETA` + `suscribite` + `campana` `sacude` + sfx `campanita` y `ladrido` (receta 19).
- **Nuevo:** lo que hay que construir antes (🆕). Todo lo demás ya existe.

---

## Índice

| Escenario | Historias |
|---|---|
| [A · El sillón y la pata renga](#a--el-sillón-y-la-pata-renga) | A1 El salto que no llegó · A2 Renga, pero con drama · A3 Kia vs. el sillón: la revancha · A4 Me mandaron reposo · A5 Tutorial: cómo subirse a un sillón |
| [B · La vacuna anual](#b--la-vacuna-anual) | B1 Mi vacuna anual · B2 Mi carnet de vacunas · B3 El día después de la vacuna · B4 Para qué sirven las vacunas |
| [C · Las patas y la alergia](#c--las-patas-y-la-alergia) | C1 ¿Por qué me lamo tanto las patas? · C2 ASMR de patas · C3 Cosas que me dan alergia · C4 Spa de patitas · C5 Lamer o no lamer |
| [D · El collar y el paseo](#d--el-collar-y-el-paseo) | D1 Quiero pasear… pero me escondo · D2 Misión collar · D3 Mis escondites · D4 El ruidito de la correa · D5 Un paseo minuto a minuto |
| [E · Las valijas](#e--las-valijas-no-me-dejen) | E1 Cuando veo las valijas · E2 Yo también hice mi valija · E3 La noche antes del viaje · E4 Se fueron sin mí (veinte minutos) · E5 Mi diario de vacaciones |
| [F · La playa y las piedras](#f--la-playa-y-las-piedras) | F1 Piedra, arena y nada de agua · F2 Hasta la orilla nomás · F3 Arena en todos lados · F4 Califico piedras · F5 Mi primera vez en la playa |
| [G · El puente y el río](#g--el-puente-y-el-río) | G1 El día que salté del puente · G2 Mi hermano, mi héroe · G3 Mi chaleco salvavidas · G4 Primero se mira, después se salta |
| [H · El auto y el botón](#h--el-auto-y-el-botón-del-vidrio) | H1 ¿Sabe o no sabe? · H2 Kia, la copiloto · H3 Orejas al viento · H4 ¿Ya llegamos? · H5 Soñé que manejaba |
| [I · La veterinaria](#i--la-veterinaria) | I1 Operativo escape · I2 La sala de espera · I3 Detective Kia · I4 La balanza · I5 Kia vs. la veterinaria (relato) |
| [J · Los otros perros](#j--los-otros-perros-ni-ahí) | J1 Ni ahí · J2 ¿Por qué al pasillo sí y a los perros no? · J3 Modo ignorar · J4 El perro que quería ser mi amigo · J5 Caminar como una reina |
| [K · Cruces y especiales](#k--cruces-y-especiales) | K1 Mis dos personalidades · K2 Mis miedos (siendo rottweiler) · K3 Mi año en un minuto · K4 Preguntas rápidas · K5 Diez cosas que aprendí |
| [Banco de ideas rápidas](#banco-de-ideas-rápidas) | 16 ideas más, en una línea cada una |
| [Compilados 16:9](#compilados-169-videos-largos-con-las-mismas-historias) | 8 videos largos armados con las historias de cada escenario |

---

## A · El sillón y la pata renga

### A1 · El salto que no llegó
`el-salto-que-no-llego` · 🟢 REAL · Short · ~36 s · Avisos: 🩺

**Idea:** el salto heroico al sillón contado como una epopeya en cámara lenta, que termina en papelón, renguera y mimos.
**Remate:** el sillón "la sigue mirando".

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01 | hook | Esta es la historia de un salto. Un salto heroico. Un salto… que no llegó. | Título «¡SALTO!» bajada «en cámara lenta» · PARADA de perfil, `sillon` a la derecha |
| 02 | escena | Yo venía jugando a toda velocidad, vi el sillón y pensé: ese sillón es mío. | `loop` CORRE + efecto `velocidad` · `sillon` entra `der` · efecto `exclamacion` con cue «mío» |
| 03 | escena | Calculé la distancia, la altura, el viento… y salté. | PARADA con ceño (`br`) + `pregunta` ×3 ("cálculos") → SALTA (`jy` alto, `dur` lento) · sfx `whoosh` |
| 04 | escena | Llegué con las patas de adelante. Las de atrás opinaron distinto. | CUELGA del borde del `sillon`, patas de atrás pataleando (`seq`) · `sudor` → se resbala (`set y`) · sfx `boing` |
| 05 | escena | Caí de panza y me doblé un poquito la pata. Nada grave, pero… ¡qué papelón! | DORMIDA_PLOP con ojos abiertos (`eo 1`) + `estrellas` → SENTADA con la pata levantada (`pl`) |
| 06 | escena | Anduve renga un par de días. Mamá me revisó la patita y me llenó de mimos. | `loop` RENGA_A/RENGA_B cruzando · `humano` mamá entra `izq` · `corazones` |
| 07 | escena | Ya estoy perfecta. Y el sillón… sigue ahí. Mirándome. | SENTADA frente al `sillon`, ceño (`br`), mirada fija (`lx 1`) · el sillón con `loop: tiembla` suave |
| 08 | cierre | Si a tu perro le pasa, que lo vea el veterinario. ¡Y suscribite! | Cierre estándar |

**Nuevo:** 🆕 `sillon` · poses `SALTA`, `CUELGA`, `RENGA_A/B`.
**Miniatura:** CUELGA del sillón, título «¡CASI!». **Título:** `El salto que no llegó 🛋️ (y el papelón) #Shorts`

### A2 · Renga, pero con drama
`renga-con-drama` · 🟡 DERIVADA · Short · ~35 s · Avisos: 🩺

**Idea:** Kia descubre que rengueando le dan mimos y sigue rengueando cuando ya está curada… hasta que aparece la
pelota azul y sale corriendo con las cuatro patas. **A confirmar:** lo de "hacerse la renga" es inventado (chiste).

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01 | hook | Descubrí algo increíble: si rengueás, te dan mimos. | Título «MIMOS» bajada «un descubrimiento» · SENTADA, `venda` en la pata, `estrellas` |
| 02 | escena | Me doblé un poquito la pata saltando al sillón. Y de repente, todos me querían. | `loop` RENGA · `humano` mamá y hermano entran · `corazones` en cue «querían» |
| 03 | escena | Mimos de mamá. Mimos de papá. Y mi hermano me trajo el almohadón a la cama. | CONTENTA · `corazon` `pop` ×2 · `almohadon` entra `izq` empujado por el `humano` hermano |
| 04 | escena | Ya estaba curada, pero… ¿para qué contarles? | SENTADA mirando a cámara, ojos a medias (`eo 0.4`), `lx -1` cómplice · `nota` (silbando) |
| 05 | escena | Seguí rengueando. Con la pata de atrás. No, con la de adelante. Bueno, con alguna. | `loop` RENGA y a mitad cambia de pata (`pl`↔`pr`) · `pregunta` |
| 06 | escena | Hasta que papá agarró la pelota azul… | `humano` papá con `pelota` (`ma 1`) · Kia frena, orejas arriba (`el/er`), `exclamacion` |
| 07 | escena | Y salí corriendo como una flecha. Con las cuatro patas. Me descubrieron. | `loop` CORRE + `velocidad` · después CONFUNDIDA + `sudor` · sfx `whoosh` |
| 08 | cierre | Curada al cien por ciento. Los mimos, igual, los sigo aceptando. ¡Suscribite! | Cierre estándar |

**Nuevo:** 🆕 `venda` (vendita en la pata, prop pegado a Kia) · poses `RENGA_A/B`.
**Miniatura:** RENGA con `venda` y cara de pena, título «¿RENGA?». **Título:** `Me hice la renga para tener mimos 🐾 #Shorts`

### A3 · Kia vs. el sillón: la revancha
`kia-vs-el-sillon` · 🟡 DERIVADA · Short · ~34 s · Avisos: 🩺

**Idea:** parodia de película de boxeo: Kia entrena tres días para vencer al sillón. El día de la pelea, papá pone una
escalerita. Sube, llega… y se duerme. **A confirmar:** la escalerita (si no tienen, que sea un almohadón grande o un
banquito).

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01 | hook | El sillón me ganó una vez. Una sola. Hoy viene la revancha. | Título «REVANCHA» · RUDA + `sombra` `fade` · `sillon` a la derecha |
| 02 | escena | Entrenamiento, día uno: saltar el almohadón. Superado. | cartel «DÍA 1» · SALTA sobre el `almohadon` · `check` `pop` |
| 03 | escena | Día dos: subir un escalón. Superado. Con dos intentos, pero superado. | cartel «DÍA 2» · `escalon` · primer intento rebota (`sq`), segundo llega · `check` |
| 04 | dormir | Día tres: dormir para recuperar fuerzas. | cartel DORMIR `numero` 3 · DORMIDA_SPLOOT |
| 05 | escena | Llegó el día. Tomo carrera, miro el sillón, el sillón me mira… | PARADA lejos del `sillon` · `sudor` · zoom lento (`sc` 1 → 1,1) · sfx `whoosh` suave |
| 06 | escena | Y papá me puso una escalerita al lado. ¿Así cualquiera, eh? | `humano` papá entra con `escalerita` (`mov`) · CONFUNDIDA + `pregunta` |
| 07 | escena | Subí escalón por escalón. Llegué. Y me dormí. Ganamos, sillón. | sube (`set x/y` por escalón) → DORMIDA arriba del `sillon` (`zzz` con `alto` 100, `dy` +) |
| 08 | cierre | Para los perros de patas cortas: escalerita y cero saltos locos. ¡Suscribite! | Cierre estándar |

**Nuevo:** 🆕 `sillon`, `escalon`, `escalerita` · pose `SALTA`.
**Miniatura:** RUDA frente al sillón, título «REVANCHA». **Título:** `Kia vs. el sillón: la revancha 🥊🛋️ #Shorts`

### A4 · Me mandaron reposo (mi deporte favorito)
`me-mandaron-reposo` · 🟡 DERIVADA · Short · ~31 s · Avisos: 🩺

**Idea:** después de la pata, le indican reposo: Kia no puede creer su suerte, porque eso es lo que hace todos los días.
El chiste fijo "Dormir" vuelve tres veces, cada vez más ridículo. **A confirmar:** si de verdad le indicaron reposo.

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01 | hook | Después de mi accidente con el sillón, me recetaron algo terrible: reposo. | Título «REPOSO» · SENTADA con `venda` · `exclamacion` |
| 02 | escena | Reposo. O sea: quedarme quieta y dormir mucho. | CONFUNDIDA → CONTENTA en cue «dormir» · `estrellas` |
| 03 | escena | Esperá… ¿eso no es lo que hago todos los días? | MIRA a cámara · `pregunta` |
| 04 | dormir | Dormir. | DORMIDA (`numero` 1) |
| 05 | dormir | Dormir. | DORMIDA_PANZA_ARRIBA (`numero` 2) |
| 06 | escena | Mi hermano me armó una cama con mantas, almohadón y la pelota azul de compañía. | DORMIDA_SENTADA sobre `almohadon` + `ropa` (mantas) · `pelota` `pop` al lado · `humano` hermano |
| 07 | dormir | Dormir, con la pata en alto. | DORMIDA_PANZA_ARRIBA con `venda` y la pata más alta (`pl`) (`numero` 3) |
| 08 | escena | Mañana me dan el alta. Una lástima: era la mejor paciente del mundo. | CONTENTA · `estrella` grande `pop` (medalla) |
| 09 | cierre | ¡Suscribite, que yo sigo en reposo! | Cierre estándar, pero Kia lo aprieta acostada (DORMIDA_SPLOOT + pata) |

**Nuevo:** 🆕 `venda`.
**Miniatura:** DORMIDA_PANZA_ARRIBA con venda, título «REPOSO». **Título:** `Me mandaron reposo: mi deporte favorito 😴 #Shorts`

### A5 · Tutorial: cómo subirse a un sillón (según Kia)
`tutorial-subirse-al-sillon` · 🟡 DERIVADA · 16:9 + Short · 16:9 ~35 s · Short ~30 s (7 escenas) · Avisos: 🩺

**Idea:** tutorial en pasos numerados para perros de patas cortas. El paso cuatro es el papelón; el paso cinco, el
mejor: ladrar hasta que un humano te suba a upa.

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01★ | hook | Bienvenidos a mi tutorial: cómo subirse a un sillón si tenés patas cortas. | Título «TUTORIAL» bajada «patas cortas» · SALUDO |
| 02★ | ranking | Paso uno: mirar el sillón con mucha seguridad. | tarjeta `titulo` «PASOS» con `vacios` 5 · RUDA mirando el `sillon` |
| 03★ | escena | Paso dos: tomar carrera. Mucha carrera. Bueno, la que entre en el living. | cartel `numero` 2 · `loop` CORRE muy corto, choca con el borde (`set x` ida y vuelta) |
| 04★ | escena | Paso tres: saltar con todo el corazón. | cartel `numero` 3 · SALTA + `corazones` |
| 05★ | escena | Paso cuatro: si no llegaste, hacete la que querías quedarte en el piso. | cartel `numero` 4 · cae → DORMIDA_SPLOOT "como si nada" + `nota` (silbando) |
| 06 | escena | Este paso me lo salteé una vez y anduve renga dos días. No lo recomiendo. | `marco` (recuerdo) con RENGA y `venda` · `cruz` |
| 07★ | escena | Paso cinco, el mejor: ladrar hasta que un humano te suba a upa. | cartel `numero` 5 · LADRA_FRENTE + globo «¡GUAU!» · `humano` papá → Kia arriba del `sillon`, CONTENTA |
| 08★ | cierre | Fin del tutorial. Si te sirvió, ¡suscribite! Y si no, también. | Cierre estándar |

**Nuevo:** 🆕 `sillon`, `venda` · poses `SALTA`, `RENGA_A/B`.
**Miniatura:** CONTENTA arriba del sillón, título «TUTORIAL». **Título:** `Cómo subirse a un sillón si tenés patas cortas 🛋️🐶` (Short: `… #Shorts`)

---

## B · La vacuna anual

### B1 · Mi vacuna anual (y lo valiente que fui)
`mi-vacuna-anual` · 🟢 REAL · Short · ~31 s · Avisos: 🩺 🥕

**Idea:** Kia cuenta lo valiente que fue y la imagen la contradice todo el tiempo (tiembla, mira para otro lado, se le
cae una gotita). Premio final: pollito.

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01 | hook | Hoy les cuento cómo fui la perra más valiente de la historia. | Título «VALIENTE» · RUDA + `estrellas` |
| 02 | escena | Me llevaron a la veterinaria para mi vacuna de todos los años. | `loop` CAMINA + `correa` a papá · `puerta` con `cruz` encima entra `der` |
| 03 | escena | Entré tranquila, sin temblar ni un poquito. | SENTADA temblando (`seq` `rot` ±3 rápido) + `sudor` (la imagen contradice a la voz) |
| 04 | escena | Me subieron a la mesa y yo, mirando para otro lado, como una profesional. | sobre `mesa-vete`, MIRA_B con ojos apretados (`eo 0.1`) |
| 05 | escena | Un pinchacito y listo. Ni me enteré. | `estrella` chica `pop` sobre el lomo + sfx `pop` · CONFUNDIDA: «¿ya está?» |
| 06 | escena | Bueno, un poquito me enteré. Pero no lloré. Casi. | `gota` que asoma en un ojo y se va · CONTENTA de golpe |
| 07 | escena | Y después, premio: un pedacito de pollo y mimos de mi hermano. | `pollo` `cae` → COME → MASTICA + sfx `mordisco` · `humano` hermano · `corazones` |
| 08 | cierre | Vacunas al día, panza feliz. ¡Suscribite! | Cierre estándar |

**Nuevo:** 🆕 `mesa-vete` (camilla). La puerta de la veterinaria = `puerta` + `cruz` (ya existen). Sin agujas.
`"comida": true`. **Miniatura:** RUDA con `estrellas`, título «VALIENTE». **Título:** `Mi vacuna anual 💉 (fui re valiente… casi) #Shorts`

### B2 · Mi carnet de vacunas (es mi documento)
`mi-carnet-de-vacunas` · 🟡 DERIVADA · Short · ~31 s · Avisos: 🩺

**Idea:** los humanos tienen documento; Kia tiene el carnet de vacunas y lo usa como prueba de que es humana.
Remate: con el carnet entra a cualquier lado… menos a la cocina cuando mamá dice que no.

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01 | hook | Los humanos tienen documento. Yo tengo algo mejor: mi carnet de vacunas. | Título «CARNET» · CONTENTA · `carnet` `pop` + `loop: flota` |
| 02 | escena | Tiene mi nombre, mi peso y una pila de sellitos de colores. | `carnet` grande al centro · `estrella` ×3 `pop` (sellitos) |
| 03 | escena | Cada sellito es una vacuna. O sea: un día de valentía. | `check` ×3 que entran de a uno · RUDA |
| 04 | escena | Mi hermano dice que el peso es lo que pesé. Yo digo que es un número cualquiera. | MIRA_B mirando al costado (`lx -1`) · `pregunta` |
| 05 | escena | Con este carnet puedo viajar, ir a la playa y entrar a cualquier lado. | SALUDO con el `carnet` · `valija` y `sol` `pop` alrededor |
| 06 | escena | Bueno, a cualquier lado menos a la cocina cuando mamá dice que no. | `mesada` + `humano` mamá · `cruz` `pop` · CONFUNDIDA |
| 07 | cierre | ¿Tu perro tiene las vacunas al día? Contame. ¡Y suscribite! | Cierre estándar |

**Nuevo:** 🆕 `carnet`, `valija`.
**Miniatura:** SALUDO con el carnet, título «MI DNI». **Título:** `Mi carnet de vacunas es mi documento 🪪🐶 #Shorts`

### B3 · El día después de la vacuna
`el-dia-despues-de-la-vacuna` · 🟡 DERIVADA · Short · ~31 s · Avisos: 🩺

**Idea:** "hoy, tranquila", y Kia se lo toma muy en serio: tres "Dormir", servicio cinco estrellas y un hermano que
pregunta cada cinco minutos si está bien. **Casi todo con lo que ya existe** (buena para arrancar).
**A confirmar:** el rayito de sol y el hermano preocupado.

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01 | hook | Después de la vacuna me dijeron: hoy, tranquila. Y yo me lo tomé muy en serio. | Título «TRANQUI» · SENTADA → bostezo (sfx `bostezo`) |
| 02 | dormir | Dormir. | DORMIDA (`numero` 1) |
| 03 | escena | Me pusieron el almohadón en el rayito de sol. Servicio cinco estrellas. | DORMIDA_SENTADA sobre `almohadon` + `sol` en el piso (`pos y +65`) · `estrella` ×5 en fila |
| 04 | dormir | Dormir. | DORMIDA_SPLOOT sobre el `sol` (`numero` 2) |
| 05 | escena | Mi hermano preguntaba cada cinco minutos: ¿estás bien, Kia? Sí. Estoy durmiendo. | `humano` hermano + globo «¿ESTÁS BIEN?» · DORMIDA_SENTADA abre un ojo (`eo 0.5`) y lo cierra |
| 06 | dormir | Dormir… con ronquido de campeona. | DORMIDA_PLOP (`numero` 3) · `ronquido` fuerte |
| 07 | escena | Al otro día, como nueva. Y con ganas de pelota. | `loop` CORRE + `pelota` `rebota` · CONTENTA |
| 08 | cierre | Si tu perro está raro después de una vacuna, consultá al veterinario. ¡Suscribite! | Cierre estándar |

**Nuevo:** nada.
**Miniatura:** DORMIDA_PLOP con 5 estrellas, título «TRANQUI». **Título:** `El día después de la vacuna 😴 (me lo tomé en serio) #Shorts`

### B4 · Para qué sirven las vacunas (explicado por Kia)
`para-que-sirven-las-vacunas` · 🟡 DERIVADA · 16:9 + Short · 16:9 ~34 s · Short ~29 s (6 escenas) · Avisos: 🩺

**Idea:** explicación para chicos: la vacuna "entrena" al cuerpo para reconocer a los bichitos invisibles; Kia queda
con un escudo y los bichitos rebotan. Sin datos médicos específicos (eso lo dice el veterinario).

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01★ | hook | ¿Sabés por qué todos los años me llevan a vacunar? Te lo explico yo, que soy experta. | Título «VACUNAS» bajada «explicado por Kia» · SALUDO |
| 02★ | escena | Afuera hay bichitos invisibles que te pueden enfermar. No se ven, pero están. | `bichito` ×4 `flota` alrededor · CONFUNDIDA + `pregunta` |
| 03★ | escena | La vacuna le enseña a mi cuerpo a reconocerlos antes de que lleguen. | `aro` alrededor de Kia (escudo) + `estrellas` · CONTENTA |
| 04★ | escena | Es como un entrenamiento: mi cuerpo practica, y después los bichitos rebotan. | `bichito` que se acercan y rebotan en el `aro` (`mov`) · sfx `boing` · RUDA |
| 05 | escena | Por eso es una vez por año: para repasar. Como mi hermano antes de una prueba. | `pantalla` con `lapiz` · `humano` hermano · MIRA |
| 06★ | escena | El pinchacito dura un segundo. El escudo dura todo el año. Buen negocio. | RUDA con el `aro` brillando · `check` |
| 07★ | cierre | Vacunas al día, y a dormir tranquila. ¡Suscribite! | Cierre estándar |

**Nuevo:** 🆕 `bichito` (germen simpático, verde, sin cara de miedo).
**Miniatura:** RUDA con el aro-escudo y bichitos rebotando, título «ESCUDO». **Título:** `¿Para qué sirven las vacunas? Te lo explica una bulldog 🛡️🐶` (Short: `… #Shorts`)

---

## C · Las patas y la alergia

### C1 · ¿Por qué me lamo tanto las patas?
`por-que-me-lamo-las-patas` · 🟢 REAL · Short · ~35 s · Avisos: 🩺

**Idea:** Kia explica, sin vergüenza, que los bulldogs franceses tienen la piel sensible y a veces alergias; mamá le
dice "¡basta!" y ella para… durante un segundo. Termina con el mensaje de llevarlo al veterinario.

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01 | hook | Slurp, slurp, slurp. Sí, soy yo, lamiéndome las patas. Otra vez. | Título «SLURP» · `seq` LAME_A/LAME_B · sfx `slurp` |
| 02 | escena | Los bulldogs franceses somos así: tenemos la piel sensible y, a veces, alergias. | cartel «PIEL SENSIBLE» · SENTADA explicando (SEÑALA hacia el cartel) |
| 03 | escena | Me pica la patita y yo, ¿qué hago? La lamo. Es lo que tengo a mano. Bueno, a boca. | LAME · `pregunta` → CONTENTA en cue «boca» (cara de "chiste") |
| 04 | escena | Mamá me dice: ¡Kia, basta! Y yo paro. | `humano` mamá + globo «¡KIA, BASTA!» `sacude` · Kia se congela con la lengua afuera (`tg`) |
| 05 | escena | Durante un segundo. | `min` 1.8 · `cut` LAME + sfx `slurp` |
| 06 | escena | Por eso me lleva al veterinario: él sabe qué me pica y cómo ayudarme. | `puerta` + `cruz` · CAMINA hacia la puerta · `check` |
| 07 | escena | Y ahora me cuidan las patitas para que me piquen menos. Cada vez lamo menos. | CONTENTA · `corazones` · `huella` ×4 `pop` (patitas limpias) |
| 08 | cierre | Si tu perro se lame mucho, consultá al veterinario. ¡Slurp! Digo… ¡suscribite! | Cierre estándar (Kia apenas lame la pata antes de apretar) |

**Nuevo:** 🆕 poses `LAME_A/B` (de frente, pata a la boca, lengua) · sfx `slurp`.
**Miniatura:** LAME con los ojos cerrados, título «SLURP». **Título:** `¿Por qué mi perra se lame tanto las patas? 🐾 #Shorts`

### C2 · ASMR de patas (no recomendado)
`asmr-de-patas` · 🟡 DERIVADA · Short · ~29 s · Avisos: 🩺

**Idea:** Kia conduce un "canal de relajación" con micrófono y el sonido de sus lamidas. La familia se queja de que es
a las tres de la mañana. **A confirmar:** lo de la noche (si no lame de noche, cambiar por "mientras miran una película").

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01 | hook | Hola. Bienvenidos a mi canal de relajación. Hoy: el sonido de mis patas. | `voSpeed` 0.9 · Título «ASMR» · SENTADA con `microfono` adelante |
| 02 | escena | Pata derecha… slurp, slurp. Relajante, ¿no? | `voSpeed` 0.9 · LAME_A · `nota` · sfx `slurp` |
| 03 | escena | Pata izquierda… slurp, slurp, slurp. Un clásico. | `voSpeed` 0.9 · LAME_B con `fx -1` · sfx `slurp` |
| 04 | escena | Patas de atrás… acá se complica, porque tengo panza. | PANZA_B intentando llegar (`seq` PANZA/PANZA_B), no llega · `sudor` |
| 05 | escena | Mi familia dice que no es relajante. Que son las tres de la mañana. Detalles. | fondo de noche (`noche` 🆕) · `cama` · globo «¡KIA!» desde afuera de cuadro · LAME |
| 06 | escena | Por eso el veterinario me controla la alergia. Así lamo menos y duermo más. | `check` · DORMIDA + `zzz` |
| 07 | cierre | Suscribite para más relajación. Slurp. | Cierre estándar con `voSpeed` 0.9 |

**Nuevo:** 🆕 `microfono`, `noche` (fondo oscuro con luna) · poses `LAME_A/B` · sfx `slurp`.
**Miniatura:** LAME con micrófono, título «ASMR». **Título:** `ASMR de bulldog francés: lamiendo patas 🎧🐾 #Shorts`

### C3 · Cosas que me dan alergia (según Kia)
`cosas-que-me-dan-alergia` · 🟡 DERIVADA · 16:9 + Short · 16:9 ~29 s · Short ~21 s (5 escenas) · Avisos: 🩺

**Idea:** ranking de "alergias": mezcla de verdad (las patas que pican) y de chiste (el baño, el collar cuando está
cómoda, que el hermano se vaya al colegio sin ella). El número uno es el de verdad y termina tierno.

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01★ | hook | El veterinario dice que tengo alergias. Yo hice mi propia lista. | Título «ALERGIAS» bajada «según yo» · SENTADA con `lapiz` |
| 02★ | ranking | Número cinco: el polvo de abajo del sillón. ¡Achís! | tarjeta `titulo` «ME DA ALERGIA» `vacios` 5 · `polvo` · sfx `estornudo` + `sq` |
| 03★ | escena | Número cuatro: el baño. No me da alergia, pero lo digo igual. | `numero` 4 · `banera` con espuma · CONFUNDIDA + `sudor` |
| 04 | escena | Número tres: el collar, cuando estoy cómoda en el almohadón. | `numero` 3 · DORMIDA_SENTADA en el `almohadon` · `collar` `pop` · `cruz` |
| 05 | escena | Número dos: que mi hermano se vaya al colegio sin mí. | `numero` 2 · `humano` hermano con `mochila` se va `der` · TRISTE |
| 06★ | escena | Y número uno: las patas que pican. Esas son de verdad, y por eso me cuidan. | `numero` 1 · LAME → CONTENTA · `corazones` · `check` |
| 07★ | cierre | ¿A tu perro qué le da alergia? Contame. ¡Y suscribite! | Cierre estándar |

**Nuevo:** 🆕 `banera`, `collar` · poses `LAME_A/B`, `TRISTE` (orejas caídas, ojos grandes) · sfx `estornudo`.
**Miniatura:** estornudo (`sq`, ojos cerrados) con `polvo`, título «¡ACHÍS!». **Título:** `Cosas que me dan alergia (según mi perra) 🤧🐶` (Short: `… #Shorts`)

### C4 · Spa de patitas
`spa-de-patitas` · 🔵 INVENTADA · Short · ~29 s · Avisos: 🩺

**Idea:** limpiar y secar las patas al volver de la calle (cuidado común en perros con alergia) contado como un spa de
lujo, con Kia de diva y toalla en la cabeza. **A confirmar:** si le limpian las patas y quién lo hace.

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01 | hook | Bienvenidos al spa de patitas. Clienta número uno: yo. | Título «SPA» · SENTADA con `toalla` en la cabeza (turbante) · `estrellas` |
| 02 | escena | Primero, toallita en cada pata. Una, dos, tres… ¿cuántas patas tengo? Cuatro. Listo. | `seq` levantando patas (`pl`, `pr`) · cartel con `numero` 1 → 4 · `pregunta` en cue «cuántas» |
| 03 | escena | Después, secado profesional. Que no quede ni una gotita entre los deditos. | `gota` ×3 que desaparecen (`out`) · sfx `whoosh` |
| 04 | escena | Mi hermano es el encargado del spa. Le pago con lamidas. | `humano` hermano · `corazones` · CONTENTA |
| 05 | escena | Todo esto porque tengo la piel sensible. Patas limpias, patas felices. | `huella` ×4 brillando · `check` |
| 06 | escena | Y al final del spa, lo mejor del paquete: la siesta. | DORMIDA en el `almohadon`, con la `toalla` todavía puesta |
| 07 | cierre | Reservá tu turno: ¡suscribite! | Cierre estándar |

**Nuevo:** 🆕 `toalla` (también como turbante pegado a Kia).
**Miniatura:** SENTADA con turbante y estrellas, título «SPA». **Título:** `Spa de patitas para mi bulldog 🧖‍♀️🐾 #Shorts`

### C5 · Lamer o no lamer: el dilema
`lamer-o-no-lamer` · 🟡 DERIVADA · Short · ~30 s · Avisos: 🩺

**Idea:** parodia de "ser o no ser": la conciencia le dice que no, la pata le dice que sí. Mamá mira, mamá se da vuelta,
¡slurp!, mamá vuelve a mirar y Kia mira el techo silbando.

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01 | hook | Lamer o no lamer. Esa es la cuestión. | Título «¿LAMER?» · SENTADA con la pata levantada, dramática (`ht`) |
| 02 | escena | Me pica la pata. De un lado, mi conciencia me dice: no, Kia, que te hace mal. | globo izquierdo «NO, KIA» con un `aro` arriba (aureola) · Kia mira a la izquierda (`lx -1`) |
| 03 | escena | Del otro lado, mi pata me dice: lameme, lameme. | globo derecho «LAMEME» `sacude` · Kia mira a la derecha (`lx 1`) |
| 04 | escena | Miro a mamá. Mamá me mira. Silencio total. | `humano` mamá · MIRA_B · `sudor` · la música baja |
| 05 | escena | Mamá se da vuelta… ¡slurp! | `humano` mamá con `fx -1` · `cut` LAME + sfx `slurp` |
| 06 | escena | Mamá vuelve a mirar… y yo, mirando el techo, como si nada. | `cut` SENTADA mirando arriba (`ly -1`) · `nota` (silbando) |
| 07 | escena | Igual ya me están cuidando la alergia. Cada vez me pica menos. | CONTENTA · `check` |
| 08 | cierre | ¿Ganó la conciencia o la pata? Comentá. ¡Y suscribite! | Cierre estándar |

**Nuevo:** poses `LAME_A/B` · sfx `slurp`.
**Miniatura:** Kia entre los dos globos, título «¿LAMER?». **Título:** `Lamer o no lamer: el dilema de mi bulldog 🤔🐾 #Shorts`

---

## D · El collar y el paseo

### D1 · Quiero pasear… pero me escondo
`quiero-pasear-pero-me-escondo` · 🟢 REAL · Short · ~32 s

**Idea:** la contradicción de Kia: ama el paseo, pero cuando ve la correa se pone tan nerviosa que se esconde. Final
feliz en la vereda.

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01 | hook | Amo salir a pasear. Lo amo. Por eso, cuando veo la correa… me escondo. | Título «¿PASEO?» · CONTENTA → `cut` ESCONDIDA en cue «escondo» |
| 02 | escena | Papá agarra la correa y yo ya estoy temblando de la emoción. | `humano` papá con `correa-suelta` en la mano · SENTADA temblando (`seq` `rot` ±3) + `exclamacion` |
| 03 | escena | Corro para un lado, corro para el otro… ¡y me meto abajo de la mesa! | `loop` CORRE con cambio de `fx` · `mesa` entra · ESCONDIDA abajo de la mesa (solo orejas y ojos) |
| 04 | escena | Papá me dice: Kia, vení, que vamos a pasear. ¡Ya sé! ¡Por eso me escondo! | globo de papá «¡KIA, VENÍ!» · ojos de Kia que espían (`lx`) |
| 05 | escena | No me pregunten por qué. Son los nervios. Me desbordan. | CONFUNDIDA + `pregunta` + `sudor` (primer plano, `sc` 1.3) |
| 06 | escena | Al final me agarra, me pone el collar y… ¡a la calle, feliz de la vida! | `collar` `pop` + sfx `pop` · `loop` CAMINA + `correa` a papá + `piso` 260 · `corazones` |
| 07 | cierre | ¿Tu perro también se esconde antes del paseo? ¡Contame y suscribite! | Cierre estándar |

**Nuevo:** 🆕 `mesa`, `correa-suelta`, `collar` · pose `ESCONDIDA` (agachada, orejas bajas, para ponerla atrás o abajo de algo).
**Miniatura:** ESCONDIDA abajo de la mesa con los ojos grandes, título «¿PASEO?». **Título:** `Mi perra ama pasear… pero se esconde del collar 🙈 #Shorts`

### D2 · Misión collar
`mision-collar` · 🟡 DERIVADA · Short · ~35 s

**Idea:** película de espías: "Misión: ponerle el collar a Kia". Cuatro intentos fallidos con carteles, y el que
funciona es el de siempre: la pelota azul. **A confirmar:** que la pelota sirva para agarrarla.

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01 | hook | Misión: ponerle el collar a Kia. Dificultad: muy, muy alta. | Título «MISIÓN» bajada «collar» · RUDA · `collar` `flota` |
| 02 | escena | Intento uno: papá se acerca despacito. Yo me hago la dormida. Esquivado. | cartel «INTENTO 1» · DORMIDA_SENTADA · `humano` papá se acerca (`mov`) · Kia rueda (`set x`) · `cruz` |
| 03 | escena | Intento dos: me llaman con voz dulce. Yo me voy para atrás, de a poquito. | cartel «INTENTO 2» · SENTADA que retrocede (`set x` lento) · globo «KIIIA…» · `cruz` |
| 04 | escena | Intento tres: me acorralan en el pasillo. Me hago una bolita. Imposible de agarrar. | cartel «INTENTO 3» · `puerta` · DORMIDA (bollito) con ojos abiertos · `cruz` |
| 05 | escena | Intento cuatro: mi hermano agarra la pelota azul. | cartel «INTENTO 4» · `humano` hermano con `pelota` · orejas arriba + `exclamacion` |
| 06 | escena | Y yo salgo corriendo a buscarla. ¡Clic! Collar puesto. | `loop` CORRE + `pelota` `cae` `rebota` → PELOTA · `collar` `pop` + sfx `pop` · `check` |
| 07 | escena | Me ganaron con la pelota. Siempre me ganan con la pelota. | CONFUNDIDA con la `pelota` en la boca |
| 08 | cierre | Misión cumplida. ¡Suscribite antes de que me escape! | Cierre estándar |

**Nuevo:** 🆕 `collar`.
**Miniatura:** RUDA con el collar flotando, título «MISIÓN». **Título:** `Misión: ponerle el collar a mi perra 🕵️‍♂️🐶 #Shorts`

### D3 · Mis escondites cuando viene el collar
`mis-escondites` · 🟡 DERIVADA · Short · ~36 s

**Idea:** ranking de escondites cada vez peores, hasta el puesto uno: cerrar los ojos ("si yo no te veo, vos no me
ves"). **A confirmar:** los escondites (cambialos por los de verdad de Kia).

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01 | hook | Ranking oficial de mis escondites cuando me quieren poner el collar. | Título «ESCONDITES» · ESCONDIDA · `collar` `flota` |
| 02 | ranking | Puesto cinco: abajo de la mesa. Clásico, pero se me ven las orejas. | tarjeta `titulo` «ESCONDITES» `vacios` 5 → ESCONDIDA abajo de la `mesa` |
| 03 | escena | Puesto cuatro: atrás de la cortina. Perfecto… salvo por la panza que sobresale. | `numero` 4 · `cortina` · la panza asoma abajo (Kia `x` corrida) |
| 04 | escena | Puesto tres: abajo del almohadón. Entra la cabeza. El resto, no. | `numero` 3 · `almohadon` sobre la cabeza, `z` adelante · la cola se mueve (`tw`) |
| 05 | escena | Puesto dos: atrás de mi hermano. Me entrega en dos segundos. Traidor. | `numero` 2 · `humano` hermano se corre (`mov`) · RUDA |
| 06 | escena | Y el puesto uno: cerrar los ojos. Si yo no te veo, vos no me ves. | `numero` 1 · SENTADA en el medio, ojos cerrados (`eo 0`) · `humano` papá con el `collar` |
| 07 | escena | Ups. Parece que no funciona. Bueno… ¡vamos a pasear! | `collar` `pop` · abre los ojos + `exclamacion` · `loop` CAMINA |
| 08 | cierre | ¿Cuál es el escondite de tu perro? ¡Contame y suscribite! | Cierre estándar |

**Nuevo:** 🆕 `mesa`, `cortina`, `collar` · pose `ESCONDIDA`.
**Miniatura:** panza que asoma abajo de la cortina, título «¿DÓNDE?». **Título:** `Ranking: los escondites de mi perra para no ponerse el collar 🙈 #Shorts`

### D4 · El ruidito de la correa
`el-ruidito-de-la-correa` · 🟡 DERIVADA · Short · ~30 s

**Idea:** Kia puede estar en la otra punta de la casa durmiendo, pero distingue cada ruido: llaves, bolsa… y la correa.
Su cuerpo dice "¡paseo!" y sus nervios dicen "¡escondete!". Remate: el único ruidito que le encanta es la campanita de
suscribirse.

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01 | hook | Puedo estar durmiendo en la otra punta de la casa, pero ese ruidito lo escucho siempre. | Título «¿OÍSTE?» · DORMIDA · una oreja se levanta (`el`) |
| 02 | escena | Clic, clic. ¿Llaves? Pueden ser del auto… o del paseo. | sfx `llaves` · `llaves` `pop` · orejas arriba (`el/er`) + `pregunta` |
| 03 | escena | Crac, crac. ¿Una bolsa? Puede ser comida. Puede ser basura. Me levanto igual. | sfx `bolsa` · SENTADA · `pregunta` |
| 04 | escena | Pero cuando suena la correa… ¡alerta máxima! | sfx `correa` · `correa-suelta` · `exclamacion` grande · `seq` temblando |
| 05 | escena | Mi cuerpo dice: ¡paseo! Mis nervios dicen: ¡escondete! | CONTENTA en cue «paseo» → `cut` ESCONDIDA en cue «escondete» |
| 06 | escena | Y así termino: escondida, feliz y nerviosa al mismo tiempo. Es complicado ser yo. | ESCONDIDA + `corazones` + `sudor` juntos |
| 07 | cierre | ¡Suscribite! Ese ruidito sí que me encanta. | Cierre estándar (la `campanita` suena fuerte, Kia levanta las orejas) |

**Nuevo:** 🆕 `llaves`, `correa-suelta` · pose `ESCONDIDA` · sfx `llaves`, `bolsa`, `correa` (tintineo).
**Miniatura:** DORMIDA con una oreja parada y `exclamacion`, título «¿OÍSTE?». **Título:** `El ruidito que mi perra escucha desde cualquier lado 👂🐶 #Shorts`

### D5 · Un paseo minuto a minuto
`paseo-minuto-a-minuto` · 🟡 DERIVADA · Short · ~32 s

**Idea:** reloj en pantalla: 12 minutos para ponerle el collar, 27 de paseo feliz y vuelta a dormir. Muestra bien la
contradicción. **A confirmar:** horarios (son de ejemplo).

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01 | hook | Así es un paseo conmigo, minuto a minuto. | Título «PASEO» bajada «minuto a minuto» · SENTADA |
| 02 | escena | Diez en punto. Papá dice la palabra prohibida: paseo. | cartel «10:00» · `humano` papá + globo «¿PASEO?» · orejas arriba + `exclamacion` |
| 03 | escena | Diez y uno. Desaparezco. Nadie sabe dónde estoy. | cartel «10:01» · `polvo` donde estaba Kia (`out`) → ESCONDIDA atrás de la `cortina` |
| 04 | escena | Diez y siete. Sigo desaparecida. Papá me busca abajo de la cama. | cartel «10:07» · `cama` · `humano` papá agachado (`mov`) · Kia asoma atrás de la `cortina` |
| 05 | escena | Diez y doce. Me encontraron. Collar puesto. Qué injusticia. | cartel «10:12» · `collar` `pop` · CONFUNDIDA |
| 06 | escena | Diez y trece. ¡Estoy en la calle y soy la perra más feliz del mundo! | cartel «10:13» · `loop` CAMINA + `correa` + `piso` 260 · `corazones` |
| 07 | escena | Diez y cuarenta. De vuelta en casa. ¿Adivinás qué hago? | cartel «10:40» · SENTADA · sfx `bostezo` |
| 08 | dormir | Dormir. | DORMIDA_PLOP (`numero` 1) |
| 09 | cierre | Mañana, otra vez. ¡Suscribite! | Cierre estándar |

**Nuevo:** 🆕 `cortina`, `collar` · pose `ESCONDIDA`.
**Miniatura:** reloj grande «10:07» y Kia asomando de la cortina, título «¿DÓNDE?». **Título:** `Un paseo con mi perra, minuto a minuto ⏱️🐶 #Shorts`

---

## E · Las valijas: "no me dejen"

### E1 · Cuando veo las valijas
`cuando-veo-las-valijas` · 🟢 REAL · Short · ~34 s

**Idea:** aparece la valija y empieza el pánico: corre para un lado y para el otro, mira la valija, mira a mamá.
Se queda pegada a la valija y se sienta arriba. Final feliz: ¡la llevan!

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01 | hook | Hay algo en esta casa que me da miedo. No es la aspiradora. Es esto. | Título «PELIGRO» · `valija` `pop` + `exclamacion` · `sudor` |
| 02 | escena | Cuando aparece la valija, yo ya sé: alguien se va de viaje. | `valija` abierta + `ropa` que entra (`mov`) · `humano` mamá |
| 03 | escena | Corro para un lado. Corro para el otro. Miro la valija. Miro a mamá. | `loop` CORRE ida y vuelta (cambio de `fx`) → MIRA_B a la `valija` → MIRA a mamá |
| 04 | escena | ¿Me llevan? ¿No me llevan? ¿Me llevan? ¡Nadie me dice nada! | CONFUNDIDA · `pregunta` ×3 que entran de a una |
| 05 | escena | Por las dudas, me quedo pegada a la valija. Si se va ella, me voy yo. | SENTADA apoyada en la `valija` · RUDA |
| 06 | escena | Y si hace falta, me siento arriba. A ver quién la cierra ahora. | SALTA → SENTADA arriba de la `valija` (`y` negativa) · `check` |
| 07 | escena | ¡Me llevan! ¡Me llevan! ¡Soy la perra más feliz del planeta! | CONTENTA saltando (`seq` `jy`) + `estrellas` + `corazones` · sfx `ladrido-doble` |
| 08 | cierre | ¿Tu perro también vigila las valijas? ¡Suscribite! | Cierre estándar |

**Nuevo:** 🆕 `valija` (abierta y cerrada) · pose `SALTA`.
**Miniatura:** sentada arriba de la valija con `pregunta`, título «¿ME LLEVAN?». **Título:** `Mi perra cuando ve las valijas: ¡no me dejen! 🧳🐶 #Shorts`

### E2 · Yo también hice mi valija
`yo-tambien-hice-mi-valija` · 🔵 INVENTADA · Short · ~34 s

**Idea:** Kia arma su propia valija: pelota azul, almohadón, hueso de juguete y el carnet de vacunas. No cierra; se
sienta arriba. Remate: lo único que no tuvo que meter son las ganas de dormir, que las lleva puestas.

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01 | hook | Si mi familia se va de viaje, yo también. Ya armé mi valija. | Título «MI VALIJA» · SENTADA al lado de una `valija` chica abierta |
| 02 | escena | Primero, lo importante: la pelota azul. | `pelota` entra a la `valija` (`mov`) · `check` |
| 03 | escena | Después, mi almohadón. Sin almohadón no duermo. Bueno, duermo igual, pero no es lo mismo. | `almohadon` que entra apretado · CONFUNDIDA |
| 04 | escena | Mi hueso de juguete, por si hay que morder algo. | `hueso` (de juguete, de color) entra · sfx `mordisco` |
| 05 | escena | Y mi carnet de vacunas, que una viajera tiene que tener los papeles al día. | `carnet` entra · RUDA |
| 06 | escena | La valija no cierra. Me siento arriba. Sigue sin cerrar. Pero con estilo. | Kia arriba de la `valija`, que se abre y se cierra (`loop: sacude`) · `sudor` |
| 07 | escena | ¿Me olvido de algo? Ah, sí: las ganas de dormir. Esas las llevo puestas. | `pregunta` → sfx `bostezo` → DORMIDA_SENTADA arriba de la valija + `zzz` |
| 08 | cierre | ¡Suscribite, y buen viaje para todos! | Cierre estándar |

**Nuevo:** 🆕 `valija`, `carnet`. El `hueso` tiene que verse de juguete (de color), nunca un hueso cocido.
**Miniatura:** Kia sentada arriba de la valija que no cierra, título «¡YO VOY!». **Título:** `Mi perra armó su propia valija 🧳🎾 #Shorts`

### E3 · La noche antes del viaje
`la-noche-antes-del-viaje` · 🟡 DERIVADA · Short · ~28 s · Avisos: 🚗

**Idea:** Kia hace guardia toda la noche al lado de las valijas para que no se vayan sin ella. Los ojos se le van
cerrando hora tras hora… se duerme, y se despierta en el auto con el viento en la cara. ¡La llevaron!

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01 | hook | Esta noche no duermo. Esta noche hago guardia. | Título «GUARDIA» · `noche` · RUDA al lado de la `puerta` |
| 02 | escena | Las valijas están en la puerta. Si se van sin mí, me van a tener que pasar por arriba. | `valija` ×2 · DORMIDA_SPLOOT atravesada en la puerta, ojos abiertos (`eo 1`) |
| 03 | escena | Once de la noche. Ojos bien abiertos. | cartel «23:00» · `eo 1` |
| 04 | escena | Doce de la noche. Ojos bastante abiertos. | cartel «00:00» · `eo 0.6` |
| 05 | escena | Una de la mañana. Ojos… un poquito abiertos. | cartel «01:00» · `eo 0.2` · sfx `bostezo` |
| 06 | dormir | Dormir. | DORMIDA_PLOP arriba de una `valija` (`numero` 1) |
| 07 | escena | Me desperté en el auto, con el viento en la cara. ¡Me llevaron! | `auto` · VENTANILLA con las orejas al viento (`ew`) + `velocidad` · `corazones` |
| 08 | cierre | Guardia cumplida. Más o menos. ¡Suscribite! | Cierre estándar |

**Nuevo:** 🆕 `valija`, `noche`, `auto` (interior con ventanilla y paisaje que pasa) · pose `VENTANILLA`.
**Miniatura:** DORMIDA_PLOP arriba de la valija con la `noche`, título «GUARDIA». **Título:** `La noche antes del viaje: mi perra hizo guardia 🌙🧳 #Shorts`

### E4 · Se fueron sin mí (veinte minutos)
`se-fueron-sin-mi` · 🟡 DERIVADA · Short · ~32 s

**Idea:** cuando la dejan sola un rato, para Kia pasan años: se sienta frente a la puerta, suspira, y cuando vuelven
hace una fiesta como si volvieran de la guerra. Habían ido veinte minutos al almacén. **Casi todo con lo que ya existe.**

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01 | hook | Se fueron. Sin mí. Calculo que hace como… tres años. | Título «SOLA» · `puerta` cerrándose (`mov`) · SENTADA de espaldas a cámara (`fx`) |
| 02 | escena | Me siento frente a la puerta. Miro la puerta. La puerta no hace nada. | SENTADA frente a la `puerta` · `pregunta` |
| 03 | escena | Me acuesto frente a la puerta. Tampoco. | DORMIDA_SPLOOT con ojos abiertos (`eo 1`) |
| 04 | escena | Suspiro. Un suspiro largo, de esos que se escuchan desde la cocina. | TRISTE · sfx `bostezo` lento · `nube` chiquita (suspiro) |
| 05 | escena | ¿Ese ruido…? ¿Son las llaves…? ¡Son ellos! | orejas arriba (`el/er`) · sfx `llaves` · `exclamacion` · la `puerta` se abre |
| 06 | escena | ¡Fiesta! ¡Saltos! ¡Vueltas! ¡Lamidas! ¡Volvieron de la guerra! | `humano` mamá y papá · CONTENTA con `seq` de saltos (`jy`) y giro (`rot`) · `estrellas` + `corazones` · sfx `ladrido-doble` |
| 07 | escena | Mamá dice que fueron al almacén. Veinte minutos. Para mí, una eternidad. | cartel «20 MINUTOS» · CONFUNDIDA |
| 08 | cierre | ¡Suscribite, que el tiempo sin vos pasa lento! | Cierre estándar |

**Nuevo:** pose `TRISTE` (o `set` de orejas caídas `el/er` + `eo 1`) · sfx `llaves` (si no está, sin sfx).
**Miniatura:** TRISTE frente a la puerta, título «SOLA». **Título:** `Cuando se van 20 minutos y mi perra siente que fueron años 🚪🐶 #Shorts`

### E5 · Mi diario de vacaciones
`mi-diario-de-vacaciones` · 🟡 DERIVADA · 16:9 + Short · 16:9 ~39 s · Short ~26 s (6 escenas) · Avisos: 🚗 🌊 🪨

**Idea:** diario de viaje, día por día: el auto (y el vidrio que "se bajó solo"), revisar la casa nueva, la playa
llena de arena, el mar que la quiere mojar, dormir, y volver al almohadón. Junta varios escenarios en uno.

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01★ | hook | Me fui de vacaciones con mi familia. Este es mi diario de viaje. | Título «DIARIO» bajada «de vacaciones» · SALUDO · `valija` |
| 02★ | escena | Día uno: auto. Viento en la cara, orejas al viento y el vidrio bajado. No sé cómo se bajó. | cartel «DÍA 1» · `auto` · VENTANILLA + `boton` · `nota` (silbando) |
| 03 | escena | Día dos: revisé cada rincón de la casa nueva. Todo en orden. Ahora es mía. | cartel «DÍA 2» · OLFATEA cruzando · `huella` ×3 · `check` |
| 04★ | escena | Día tres: playa. Piedras, arena y más arena. Volví con media playa en la panza. | cartel «DÍA 3» · `playa` · PELOTA con `piedra` · después Kia con `arena` encima |
| 05★ | dormir | Día cuatro: dormir. | DORMIDA en la `playa` (`numero` 4, `9x16` → 1) |
| 06 | escena | Día cinco: el mar me quiso mojar. Le gané: llegué a la orilla y me volví. | cartel «DÍA 5» · `ola` que avanza · CORRE para atrás (`fx -1`) |
| 07 | dormir | Día seis: dormir. Fue un día muy intenso. | DORMIDA_PANZA_ARRIBA (`numero` 6) |
| 08★ | escena | Día siete: volvemos. Lo mejor de viajar es volver a mi almohadón. | cartel «DÍA 7» · DORMIDA en el `almohadon` · `corazones` |
| 09★ | cierre | ¡Suscribite, que el próximo viaje también te lo cuento! | Cierre estándar |

**Nuevo:** 🆕 `valija`, `auto`, `boton`, `playa` (fondo), `ola`, `piedra`, `arena` (puntitos sobre Kia) · poses
`VENTANILLA`, `OLFATEA`. **Miniatura:** VENTANILLA con orejas al viento, título «¡VACACIONES!».
**Título:** `Mi diario de vacaciones (por Kia, la bulldog) 🏖️🚗` (Short: `… #Shorts`)

---

## F · La playa y las piedras

> Las piedras son el juego real de Kia: se muestran, pero **solo las lleva en la boca para traerlas** (nunca las muerde ni
> las mastica en pantalla) y todas estas historias llevan el aviso 🪨.

### F1 · Piedra, arena y nada de agua
`piedra-arena-y-nada-de-agua` · 🟢 REAL · Short · ~30 s · Avisos: 🪨

**Idea:** el juego de la piedra en la playa: el hermano la tira, Kia corre, la trae, otra y otra. Termina tan llena de
arena que "es una milanesa". Remate en suspenso: ¿y si la piedra cae al agua? (lo cuenta F2).

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01 | hook | La playa es mi lugar favorito. Bueno, después de mi almohadón. | Título «PLAYA» · `playa` + `sol` · SALUDO |
| 02 | escena | Mi hermano agarra una piedra, la tira lejos… ¡y yo salgo disparada! | `humano` hermano tira la `piedra` (arco con `mov`) · `loop` CORRE + `velocidad` · sfx `whoosh` |
| 03 | escena | La agarro, la traigo y la dejo a sus pies. Otra. Otra. Otra. | PELOTA con la `piedra` en la boca · `seq` ida y vuelta ×3 (cada vez más rápido) |
| 04 | escena | Cada vez que corro, levanto arena. Cada vez que me tiro, más arena. | `polvo` color arena a cada paso · PANZA_B (se revuelca) |
| 05 | escena | Al final del día no soy una bulldog francés. Soy una milanesa. | SENTADA cubierta de `arena` · cartel «MILANESA» · `estrellas` |
| 06 | escena | Pero si la piedra cae al agua… eso ya es otra historia. | la `piedra` cae en la `ola` + sfx `splash` · Kia frena en la orilla, CONFUNDIDA |
| 07 | cierre | La historia del agua, en el próximo video. ¡Suscribite! | Cierre estándar |

**Nuevo:** 🆕 `playa` (fondo: arena + mar al fondo), `piedra`, `ola`, `arena` (puntitos sobre Kia) · sfx `splash`.
**Miniatura:** SENTADA cubierta de arena, título «MILANESA». **Título:** `Mi perra en la playa terminó hecha una milanesa 🏖️🐶 #Shorts`

### F2 · Hasta la orilla nomás
`hasta-la-orilla-nomas` · 🟢 REAL · Short · ~32 s · Avisos: 🌊 🪨

**Idea:** la piedra cae al agua: Kia corre, corre… y frena en la orilla. Viene la ola, ella para atrás; se va la ola,
ella para adelante. La piedra queda "de regalo para los peces". Remate: la siguiente, en la arena, sí la trae.

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01 | hook | Les presento a mi enemigo número uno: el mar. | Título «EL MAR» · `playa` · `ola` `loop` · RUDA |
| 02 | escena | Mi hermano tira la piedra al agua. Yo corro, corro, corro… | `piedra` en arco hacia el agua · `loop` CORRE + `velocidad` · `piso` 380 |
| 03 | escena | Llego a la orilla y… freno de mano. | `cut` PARADA con `rot` hacia atrás (frenada) · `polvo` · `exclamacion` · sfx `whoosh` |
| 04 | escena | Viene una ola: yo, para atrás. Se va la ola: yo, para adelante. | `ola` que avanza y retrocede (`mov`) · Kia va y viene (`set x` en `seq`) con `fx` cambiando |
| 05 | escena | Así veinte minutos. La ola y yo. Un baile. | mismo vaivén en `loop` · `nota` ×3 |
| 06 | escena | La piedra, que se quede en el mar. Es un regalo para los peces. | SENTADA con la nariz arriba (`ht`, `eo 0.5`) · `pez` 🆕 que asoma con la `piedra` (opcional) |
| 07 | escena | Mi hermano me tira otra en la arena. ¡Esa sí la traigo, como una campeona! | PELOTA con la `piedra` · `estrellas` · `check` |
| 08 | cierre | ¿Tu perro se mete al agua o es como yo? ¡Contame y suscribite! | Cierre estándar |

**Nuevo:** 🆕 `playa`, `ola`, `piedra`, `pez` (opcional) · sfx `olas` (ambiente suave).
**Miniatura:** Kia en la orilla con una ola enorme enfrente, título «¡NO!». **Título:** `Mi perra corre al mar… hasta la orilla nomás 🌊🐶 #Shorts`

### F3 · Arena en todos lados
`arena-en-todos-lados` · 🟡 DERIVADA · Short · ~30 s · Avisos: 🪨

**Idea:** una semana después de la playa sigue apareciendo arena: en el auto, en el almohadón, en la cama de mamá.
Kia se sacude y "llueve arena". Llega el baño. Al otro día vuelven a la playa: Arena 1, Baño 0.
**A confirmar:** el baño después de la playa.

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01 | hook | Volví de la playa hace una semana. La arena todavía no se fue. | Título «ARENA» · SENTADA con `arena` · `polvo` |
| 02 | escena | Hay arena en el auto. Hay arena en mi almohadón. Hay arena en la cama de mamá. | `almohadon` y `cama` con puntitos de `arena` · MIRA arriba con cara de nada + `nota` |
| 03 | escena | Me sacudo y llueve arena. Es como tener mi propia playa portátil. | SACUDE · `polvo` color arena que sale para los costados · sfx `whoosh` |
| 04 | escena | Papá dijo una palabra que no me gustó: baño. | cartel «BAÑO» · `exclamacion` + `sudor` → ESCONDIDA |
| 05 | escena | Agua, espuma, toalla. Salí limpita, perfumada y ofendida. | `banera` con espuma → SENTADA con `toalla` en la cabeza, ceño (`br`) |
| 06 | escena | Al otro día volvimos a la playa. | cartel «AL OTRO DÍA» · `playa` · `loop` CORRE |
| 07 | escena | Arena: uno. Baño: cero. | `min` 2.2 · CONTENTA cubierta de `arena` · cartel «1 - 0» |
| 08 | cierre | ¡Suscribite desde la playa o desde donde estés! | Cierre estándar |

**Nuevo:** 🆕 `arena`, `banera`, `toalla`, `playa` · poses `SACUDE`, `ESCONDIDA`.
**Miniatura:** SACUDE con la lluvia de arena, título «ARENA». **Título:** `Volvimos de la playa y la arena sigue acá 🏖️😅 #Shorts`

### F4 · Califico piedras de playa
`califico-piedras` · 🔵 INVENTADA · Short · ~33 s · Avisos: 🪨

**Idea:** Kia, experta, califica lo que encuentra en la playa como jurado: piedra redonda 10, piedra chata 6 (rebota en
el agua: traición), caracol 0 (se mueve solo), alga −5. Remate: la pelota azul de playa, 11, nueva campeona (y cuida
los dientes). **A confirmar:** si cambiaron las piedras por una pelota; si no, sacar 06 y dejar solo el aviso 🪨.

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01 | hook | Soy experta en piedras de playa. Hoy las califico. | Título «JURADO» · `playa` · SENTADA con cara seria (`br`) |
| 02 | escena | Piedra redonda y lisa: diez puntos. Se agarra fácil y rueda lindo. | `piedra` `pop` · cartel «10» · `estrellas` |
| 03 | escena | Piedra chata: seis puntos. Mi hermano la tira al agua, rebota y se va. Traición. | `piedra` que rebota 3 veces en el agua (`mov`) · sfx `splash` ×3 · CONFUNDIDA · cartel «6» |
| 04 | escena | Caracol: cero puntos. Se mueve solo. No confío. | `caracol` 🆕 que camina · LADRA + globo «¡GUAU!» · cartel «0» |
| 05 | escena | Alga: menos cinco puntos. Es mojada, es verde y huele raro. No. | `alga` 🆕 · cara de asco (boca cerrada, `br`) · cartel «-5» |
| 06 | escena | El veterinario dice que con las piedras me puedo lastimar los dientes. Así que ahora… | `puerta` + `cruz` chiquitas en un `marco` · CONFUNDIDA |
| 07 | escena | Pelota azul de playa: once puntos. ¡Nueva campeona! | `pelota` `pop` grande · cartel «11» · CONTENTA + `estrellas` |
| 08 | cierre | ¡Suscribite! Diez puntos para vos. | Cierre estándar |

**Nuevo:** 🆕 `playa`, `piedra`, `caracol`, `alga` · sfx `splash`.
**Miniatura:** Kia de jurado con cartel «10», título «JURADO». **Título:** `Mi perra califica piedras de playa 🪨⭐ #Shorts`

### F5 · Mi primera vez en la playa
`mi-primera-vez-en-la-playa` · 🔵 INVENTADA · Short · ~32 s

**Idea:** el descubrimiento de la playa: un piso blandito que se mete entre los dedos, un "charco gigante" que se mueve
solo, pájaros que se ríen desde arriba… y lo mejor: hacer un pozo de su tamaño y dormirse adentro.
**A confirmar:** si se acuerdan de la primera vez, adaptala a lo que pasó.

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01 | hook | ¿Te acordás de tu primera vez en la playa? Yo sí. Fue un escándalo. | Título «PLAYA» bajada «primera vez» · SALUDO · `playa` |
| 02 | escena | Primero, el piso: blandito, calentito, y se te mete entre los dedos. ¿Qué es esto? | CAMINA en cámara lenta levantando mucho las patas · `pregunta` |
| 03 | escena | Después, un charco gigante que se movía solo. Le ladré. No se fue. | `ola` · LADRA + globo «¡GUAU!» · la ola sigue igual |
| 04 | escena | Después, unos pájaros que se reían de mí desde arriba. | `gaviota` 🆕 ×2 `flota` · MIRA arriba con ceño (`br`, `ly -1`) |
| 05 | escena | Y al final descubrí lo mejor: hacer un pozo. | CAVA · `polvo` color arena volando para atrás · sfx `whoosh` cortito |
| 06 | escena | Hice el pozo perfecto, de mi tamaño exacto… y me acosté adentro. | `pozo` 🆕 en la arena · Kia adentro (solo cabeza y orejas) · CONTENTA |
| 07 | dormir | Dormir. Con vista al mar. | DORMIDA adentro del `pozo` (`numero` 1) |
| 08 | cierre | ¡Suscribite y contame tu lugar favorito de vacaciones! | Cierre estándar |

**Nuevo:** 🆕 `playa`, `ola`, `gaviota`, `pozo` · pose `CAVA`.
**Miniatura:** Kia dormida adentro del pozo con el mar atrás, título «¡MI POZO!». **Título:** `La primera vez de mi perra en la playa 🏖️ #Shorts`

---

## G · El puente y el río

> **Historia sensible:** pasó de verdad y salió bien gracias al hermano. Se cuenta con ternura y orgullo, nunca con
> miedo: sin sonidos dramáticos, sin mostrar a Kia sufriendo, con el rescate rápido y el mensaje de seguridad.
> Del hermano se ven solo **brazos genéricos** y el agua que salpica (regla de privacidad). Ningún lugar identificable.
> Todas llevan el aviso 🌊. **Que la familia decida si las publica.**

### G1 · El día que salté del puente
`el-dia-que-salte-del-puente` · 🟢 REAL · Short · ~41 s · Avisos: 🌊

**Idea:** Kia cuenta cómo vio a su hermano en el río desde el puente, saltó sin mirar, se hundía con sus patitas
cortas… y él la sacó. Termina con la lección ("primero se mira, después se salta") y el chaleco.

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01 | hook | Esta es la historia del día que mi hermano me salvó. | Título «MI HÉROE» · SENTADA · `corazones` |
| 02 | escena | Estábamos arriba de un puente. Abajo había un río, y mi hermano se estaba bañando. | `puente` 🆕 + `rio` 🆕 · PARADA arriba del puente mirando abajo · en el agua, salpicones (`gota`) y un `brazos` que saluda |
| 03 | escena | Lo vi abajo, en el agua, y pensé: ¡ahí voy, hermano! Y salté. Sin mirar. | CONTENTA → SALTA para abajo + `velocidad` vertical · sfx `whoosh` |
| 04 | escena | ¡Splash! El río era mucho más hondo de lo que pensaba. | sfx `splash` · `gota` ×5 · solo asoman las orejas · `burbujas` 🆕 |
| 05 | escena | Movía las patitas con todas mis fuerzas, pero son cortitas… y yo soy un poquito redonda. | NADA con las patitas en `loop` rápido, cara de esfuerzo (no de miedo) · baja despacito · `burbujas` |
| 06 | escena | Y ahí llegó mi hermano, nadando rapidísimo. Me agarró y me sacó del agua. | `brazos` que entran y la levantan (`mov` de Kia hacia arriba) · `estrellas` |
| 07 | escena | Salí empapada, y le di mil lamidas. Mi héroe. | MOJADA → SACUDE con `gota` para los costados · `corazones` muchos |
| 08 | escena | Aprendí algo: los bulldogs no somos de nadar. Primero se mira, después se salta. | SENTADA con `chaleco` 🆕 · cartel «PRIMERO SE MIRA» · `check` |
| 09 | cierre | Gracias, hermano. Y a vos, gracias por mirar. ¡Suscribite! | Cierre estándar con `chaleco` puesto |

**Nuevo:** 🆕 `puente`, `rio`, `burbujas`, `brazos` (genéricos), `chaleco` · poses `SALTA`, `NADA`, `MOJADA`, `SACUDE` ·
sfx `splash`. **Miniatura:** Kia con chaleco y corazones, `rio` atrás, título «MI HÉROE» (no la usen hundiéndose).
**Título:** `El día que mi hermano me salvó del río 🌊❤️ #Shorts`

### G2 · Mi hermano, mi héroe
`mi-hermano-mi-heroe` · 🟡 DERIVADA · 16:9 + Short · 16:9 ~38 s · Short ~28 s (6 escenas) · Avisos: 🌊 🪨

**Idea:** homenaje al hermano (el que hace el canal): ranking de sus "hazañas", de la más chica a la más grande. La número
uno es el rescate del río. Termina con Kia durmiendo al lado de él "por si necesita que lo salve ella".
**A confirmar:** que Kia duerma cerca del hermano.

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01★ | hook | Hoy no hablo de mí. Hoy hablo de mi hermano. Bueno, un poquito de mí también. | Título «MI HERMANO» · SALUDO · `corazones` |
| 02★ | ranking | Hazaña número cinco: me lleva al colegio todas las mañanas. Bueno, lo llevo yo. | tarjeta `titulo` «SUS HAZAÑAS» `vacios` 5 → receta 06 (CAMINA + hermano con `mochila` + `correa`) |
| 03 | escena | Hazaña número cuatro: me tira la piedra en la playa mil veces, sin cansarse. | `numero` 4 · `playa` · PELOTA con `piedra` |
| 04★ | escena | Hazaña número tres: sabe de tecnología. Yo no entiendo nada, pero lo admiro. | `numero` 3 · receta 17 (MIRA + `pantalla` + `joystick`) · `pregunta` ×2 |
| 05 | escena | Hazaña número dos: hace los videos de este canal. Gracias a él, soy famosa. | `numero` 2 · `camara` · SALUDO + `estrellas` |
| 06★ | escena | Y la número uno: el día que salté del puente, se tiró al agua y me salvó. | `numero` 1 · `rio` + `brazos` que la levantan · `corazones` |
| 07★ | escena | Por eso, cuando él duerme, yo duermo al lado. Por si necesita que lo salve yo. | `cama` · DORMIDA al lado, con un ojo abierto (`eo 0.4`) · RUDA de a ratos |
| 08★ | cierre | Dale un like por mi hermano. ¡Y suscribite! | Cierre estándar |

**Nuevo:** 🆕 `rio`, `brazos`, `playa`, `piedra`.
**Miniatura:** Kia con un `corazon` gigante, título «MI HÉROE». **Título:** `Mi hermano es mi héroe (y me salvó del río) ❤️🐶` (Short: `… #Shorts`)

### G3 · Mi chaleco salvavidas
`mi-chaleco-salvavidas` · 🟡 DERIVADA · Short · ~33 s · Avisos: 🌊

**Idea:** después del río le regalan un chaleco: al principio cree que es un disfraz, la manija sirve para levantarla
como una valija (poco digno)… pero en el agua ¡flota como un patito! Mensaje claro para dueños de perros de patas cortas.
**A confirmar:** si tiene chaleco (si no, la historia funciona como recomendación: "me van a comprar uno").

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01 | hook | Después de mi aventura en el río, me regalaron esto: un chaleco salvavidas. | Título «CHALECO» · `chaleco` `pop` + `flota` · CONFUNDIDA |
| 02 | escena | Al principio pensé que era un disfraz. Naranja, apretadito y con una manija en la espalda. | SENTADA con `chaleco` · se mira la panza (`hy`) · `pregunta` |
| 03 | escena | La manija es para que los humanos me levanten como si fuera una valija. Muy digno todo. | `brazos` que la levantan de la manija · Kia colgando, CONFUNDIDA + `sudor` |
| 04 | escena | Pero en el agua… ¡floto! ¡Floto como un patito! | `rio` · NADA flotando arriba (sin hundirse) · CONTENTA + `estrellas` |
| 05 | escena | Los perros de patas cortas y cabeza grande, como yo, nos hundimos fácil. | cartel «PATAS CORTAS + CABEZA GRANDE» · SENTADA · SEÑALA sus patas |
| 06 | escena | Por eso, si tu perro es como yo: chaleco siempre que haya agua cerca. | RUDA con `chaleco` (pose de superhéroe) · `check` |
| 07 | cierre | Kia, la nadadora más segura del río. ¡Suscribite! | Cierre estándar con `chaleco` |

**Nuevo:** 🆕 `chaleco`, `brazos`, `rio` · pose `NADA`.
**Miniatura:** RUDA con chaleco, título «A SALVO». **Título:** `Mi perra no sabe nadar: por eso usa chaleco 🦺🌊 #Shorts`

### G4 · Primero se mira, después se salta
`primero-se-mira` · 🟡 DERIVADA · Short · ~32 s · Avisos: 🌊 🩺

**Idea:** Kia tiene una regla nueva y cuenta las dos veces que la aprendió a la fuerza: el sillón y el puente. Ahora
mira tanto antes de saltar que se duerme mirando. Une los escenarios A y G con un mensaje para chicos.

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01 | hook | Tengo una regla nueva en mi vida: primero se mira, después se salta. | Título «LA REGLA» · SENTADA · SEÑALA arriba |
| 02 | escena | La aprendí a la fuerza. Varias veces. | CONFUNDIDA + `sudor` |
| 03 | escena | Vez número uno: el sillón. Salté sin mirar y terminé renga. | `marco` (recuerdo) con el `sillon` · CUELGA · `numero` 1 |
| 04 | escena | Vez número dos: el puente. Salté sin mirar y terminé en el fondo del río. | `marco` con el `puente` y el `rio` · `burbujas` · `numero` 2 |
| 05 | escena | Por suerte mi hermano estaba ahí y me sacó del agua. Héroe total. | `brazos` que la levantan · `corazones` |
| 06 | escena | Ahora, antes de saltar, miro. Miro bien. Miro mucho. | PARADA al borde del `almohadon` (un escalón chiquito) mirando abajo (`ly 1`) · zoom lento |
| 07 | escena | Tanto miro que a veces me duermo mirando. Pero no me caigo. | DORMIDA_SENTADA al borde · `zzz` |
| 08 | cierre | Mirá antes de saltar, y después… ¡suscribite! | Cierre estándar |

**Nuevo:** 🆕 `sillon`, `puente`, `rio`, `burbujas`, `brazos` · pose `CUELGA`.
**Miniatura:** Kia mirando para abajo desde el almohadón con cara seria, título «¡MIRÁ!». **Título:** `La regla de mi perra: primero se mira, después se salta 👀 #Shorts`

---

## H · El auto y el botón del vidrio

> Todas llevan el aviso 🚗. En pantalla Kia asoma solo la nariz y las orejas (nunca medio cuerpo afuera) y el vidrio
> baja hasta la mitad. Auto genérico: sin marca, sin patente.

### H1 · ¿Sabe o no sabe? El misterio del botón
`sabe-o-no-sabe` · 🟢 REAL · Short · ~35 s · Avisos: 🚗

**Idea:** el gran misterio familiar: Kia se para en la puerta, apoya la pata justo en el botón y el vidrio baja.
¿Casualidad o genio? Ella no revela sus secretos. Remate: papá pone la traba. **A confirmar:** la traba (si no la usan,
dejá el remate igual: es el mensaje de seguridad).

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01 | hook | Mi familia tiene una pregunta sin respuesta: ¿Kia sabe bajar el vidrio del auto? | Título «¿SABE?» · `auto` · SENTADA en el asiento |
| 02 | escena | Voy en el auto, me paro en la puerta y miro para afuera. Como cualquier humana. | VENTANILLA · paisaje que pasa (`arbol` 🆕 que cruzan) |
| 03 | escena | Apoyo la pata… justo, justito, en el botón. | primer plano (`sc` 1.4) de la pata sobre el `boton` · sfx `pop` (clic) |
| 04 | escena | Y el vidrio baja solito. Viento en la cara. Orejas al viento. Felicidad. | el vidrio baja (`mov`) · orejas que flamean (`ew`) · `velocidad` · `corazones` |
| 05 | escena | Papá dice que es casualidad. Mi hermano dice que soy un genio. | globo «¡CASUALIDAD!» a la izquierda y «¡GENIO!» a la derecha |
| 06 | escena | Yo no digo nada. Una dama no revela sus secretos. | SENTADA mirando a cámara, ojos a medias (`eo 0.4`) · `estrellas` |
| 07 | escena | Bueno: papá puso la traba del vidrio. Por seguridad, dice. Aguafiestas. | `traba` 🆕 `pop` · aprieta el `boton` y no pasa nada · CONFUNDIDA |
| 08 | cierre | ¿Sabe o no sabe? Votá en los comentarios. ¡Y suscribite! | Cierre estándar |

**Nuevo:** 🆕 `auto` (interior con ventanilla y vidrio que baja), `boton`, `traba`, `arbol` · pose `VENTANILLA`.
**Miniatura:** primer plano de la pata en el botón, título «¿SABE?». **Título:** `¿Mi perra sabe bajar el vidrio del auto? 🚗🤔 #Shorts`

### H2 · Kia, la copiloto
`kia-la-copiloto` · 🔵 INVENTADA · Short · ~35 s · Avisos: 🚗

**Idea:** Kia hace de GPS: "en cien metros, doblá…", "recalculando: olor a pollito". Cuando el GPS dice "llegaste a
destino: la veterinaria", entra en pánico… era la plaza. A la vuelta, la copiloto se duerme.

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01 | hook | Cuando viajamos en auto, yo soy la copiloto. Alguien tiene que guiar a papá. | Título «COPILOTO» · `auto` · SENTADA RUDA |
| 02 | escena | En cien metros, doblá a la derecha. Hay un perro. No lo saludes. | VENTANILLA · `flecha` · `perro` 🆕 que pasa afuera |
| 03 | escena | Seguí derecho. Seguí derecho. Seguí derecho… ¿Falta mucho? | `arbol` que pasan en `loop` · `pregunta` |
| 04 | escena | Recalculando: olor a pollito. Doblá ya mismo hacia el olor. | `olor` 🆕 (líneas onduladas) que entra por la ventanilla · OLFATEA · `flecha` |
| 05 | escena | Llegaste a destino: la veterinaria. ¿Cómo que la veterinaria? ¡Recalculando! | `puerta` + `cruz` afuera · `exclamacion` · ESCONDIDA en el asiento |
| 06 | escena | Ah, no. Era la plaza. Falsa alarma. Copiloto feliz. | `arbol` ×3 · CONTENTA |
| 07 | escena | A la vuelta, la copiloto se durmió. El GPS funciona de ida nomás. | DORMIDA en el asiento · `zzz` |
| 08 | cierre | ¡Suscribite! En cien metros, doblá hacia el botón rojo. | Cierre estándar |

**Nuevo:** 🆕 `auto`, `arbol`, `perro`, `olor` · poses `VENTANILLA`, `OLFATEA`, `ESCONDIDA`.
**Miniatura:** RUDA de copiloto con `flecha`, título «GPS». **Título:** `Mi perra de copiloto: el peor GPS del mundo 🗺️🐶 #Shorts`

### H3 · Orejas al viento
`orejas-al-viento` · 🟡 DERIVADA · Short · ~30 s · Avisos: 🚗

**Idea:** el momento favorito de Kia, en cámara lenta: el vidrio baja, despegan las orejas, flamean los cachetes, la
lengua afuera… "soy un comercial de shampoo". Papá sube el vidrio un poquito por las dudas, y igual es feliz.

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01 | hook | Hay pocas cosas en la vida mejores que esto. | `voSpeed` 0.9 · Título «VIENTO» · `auto` · VENTANILLA quieta |
| 02 | escena | El vidrio baja… el viento entra… y mis orejas despegan. | vidrio que baja · `ew` grande en `loop` · `velocidad` |
| 03 | escena | Los cachetes también. Mis cachetes tienen vida propia en el auto. | primer plano · cachetes que flamean (`bl` + `hx` en `seq` rápido) |
| 04 | escena | Lengua afuera, ojos chiquitos, pelo para atrás. Soy un comercial de shampoo. | `tg` · `eo 0.3` · `estrellas` (brillos) |
| 05 | escena | Huele a pasto, a lluvia, a otro perro, a panadería… | `olor` + íconos que pasan volando: `nube`, `gota`, `huella`, `corazon` |
| 06 | escena | Papá sube un poquito el vidrio, por las dudas. Igual llega el viento. Igual soy feliz. | el vidrio sube hasta la mitad (`mov`) · solo la nariz afuera · CONTENTA |
| 07 | cierre | Si sos feliz como yo con el viento en la cara, ¡suscribite! | Cierre estándar |

**Nuevo:** 🆕 `auto`, `olor` · pose `VENTANILLA` · sfx `viento` (suave).
**Miniatura:** VENTANILLA con orejas y cachetes al viento, título «¡VIENTO!». **Título:** `Orejas al viento: el momento favorito de mi perra 🌬️🐶 #Shorts`

### H4 · ¿Ya llegamos?
`ya-llegamos` · 🔵 INVENTADA · Short · ~26 s · Avisos: 🚗

**Idea:** viaje largo: Kia pregunta "¿ya llegamos?" cada cinco minutos, como un chico. Se aburre, se para, se sienta,
se para… se duerme. Llegan, y ahora no se quiere bajar.

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01 | hook | Viaje largo en auto. Cinco minutos después de salir… | Título «¿FALTA?» · `auto` · SENTADA |
| 02 | escena | ¿Ya llegamos? | `min` 1.8 · globo «¿YA?» · cartel «5 MIN» |
| 03 | escena | ¿Y ahora? ¿Ya llegamos? | `min` 1.8 · cartel «10 MIN» · CONFUNDIDA |
| 04 | escena | ¿Falta mucho? Porque ya miré todos los árboles. Dos veces. | VENTANILLA · `arbol` que pasan en `loop` |
| 05 | escena | Me aburro. Me paro en la puerta. Me siento. Me paro. Me siento. | `seq` SENTADA/VENTANILLA rápido, cada vez más rápido |
| 06 | dormir | Dormir. | DORMIDA en el asiento (`numero` 1) |
| 07 | escena | ¡Llegamos! ¿Y ahora quién me despierta? Nadie. Yo me quedo en el auto. | la puerta del auto se abre · DORMIDA_PANZA_ARRIBA · `zzz` |
| 08 | cierre | ¡Suscribite antes de que lleguemos! | Cierre estándar |

**Nuevo:** 🆕 `auto`, `arbol` · pose `VENTANILLA`.
**Miniatura:** CONFUNDIDA con globo «¿YA?», título «¿FALTA?». **Título:** `Viajar en auto con mi perra: ¿ya llegamos? 🚗😴 #Shorts`

### H5 · Soñé que manejaba
`sone-que-manejaba` · 🔵 INVENTADA · Short · ~32 s · Avisos: 🚗

**Idea:** sueño: Kia maneja con anteojos de sol, va a la plaza dos veces, pasa por la veterinaria y acelera, baja todos
los vidrios. La despiertan… y está en el auto de verdad, con la pata en el botón. Sospechoso.

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01 | hook | Anoche soñé que manejaba el auto. | Título «SUEÑO» · DORMIDA + `nube` grande (globo de sueño) |
| 02 | escena | Volante, cinturón y anteojos de sol. Una profesional. | dentro del sueño (fondo celeste, `nube`) · SENTADA con `volante` 🆕 y `anteojos` 🆕 · RUDA |
| 03 | escena | Primera parada: la plaza. Segunda parada: la plaza otra vez. Me gusta la plaza. | `arbol` ×2 · `check` ×2 |
| 04 | escena | Paso por la veterinaria… ¡y acelero! Ni loca paro ahí. | `puerta` + `cruz` que pasa rápido · `velocidad` · sfx `whoosh` |
| 05 | escena | Bajo todos los vidrios a la vez. Viento por todos lados. Libertad. | orejas al viento (`ew`) · `estrellas` |
| 06 | escena | Y de repente, una voz: Kia… Kia… ¡Kia, despertate! | globo «¡KIA!» que `sacude` · la imagen tiembla |
| 07 | escena | Me desperté en el auto de verdad. Con la pata en el botón del vidrio. Sospechoso. | `auto` · VENTANILLA con la pata en el `boton` · `pregunta` |
| 08 | cierre | ¡Suscribite y soñá en grande! | Cierre estándar |

**Nuevo:** 🆕 `volante`, `anteojos`, `auto`, `boton`, `arbol` · pose `VENTANILLA`.
**Miniatura:** Kia con anteojos y volante, título «¡MANEJO!». **Título:** `Mi perra soñó que manejaba el auto 😎🚗 #Shorts`

---

## I · La veterinaria

> El veterinario siempre es bueno y Kia siempre sale bien: el chiste es ella, no el lugar. Puerta = `puerta` + `cruz`
> (sin nombre ni cartel). Todas llevan el aviso 🩺.

### I1 · Operativo escape
`operativo-escape-veterinaria` · 🟢 REAL · Short · ~35 s · Avisos: 🩺

**Idea:** van caminando tranquilos hasta que Kia ve LA puerta. Desde ese segundo y hasta que se van, su único plan es
irse: tira para atrás, se hace de plomo, mira la salida mientras todos dicen "qué buena que es".

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01 | hook | Hay un lugar al que no quiero entrar nunca. Y siempre me llevan. | Título «NO» · `puerta` + `cruz` · RUDA mirándola |
| 02 | escena | Vamos caminando tranquilos. Todo bien. Hasta que veo esa puerta. | `loop` CAMINA + `correa` a papá + `piso` 260 → `cut` PARADA congelada + `exclamacion` · la música se corta |
| 03 | escena | Desde ese momento, tengo un solo plan: irme. | TIRA (cuerpo para atrás, patas clavadas) · `correa` tensa (`sag` 0) |
| 04 | escena | Tiro para atrás. Tiro para el costado. Me hago de plomo. | `seq` TIRA con `fx` · `sq` (aplastada en el piso) · cartel «MODO PLOMO» |
| 05 | escena | Adentro, todos dicen: ¡qué buena que es! Sí, sí, muy buena… ¿ya nos vamos? | `mesa-vete` · SENTADA mirando la `puerta` (`lx -1`) · `pregunta` |
| 06 | escena | El veterinario dice que estoy perfecta. Yo ya estoy mirando la salida. | MIRA_B hacia la puerta · `check` · `estrellas` |
| 07 | escena | Y cuando por fin salimos… ¡libertad! Tiro para casa con todas mis fuerzas. | `loop` CORRE + `velocidad` · `humano` papá arrastrado (`mov` rápido) · sfx `whoosh` |
| 08 | cierre | Si tu perro también tira para irse del veterinario, ¡suscribite! | Cierre estándar |

**Nuevo:** 🆕 `mesa-vete` · pose `TIRA`.
**Miniatura:** TIRA con la correa tensa delante de la puerta con cruz, título «¡ME VOY!». **Título:** `Mi perra en la veterinaria: operativo escape 🏃‍♀️🐶 #Shorts`

### I2 · La sala de espera
`la-sala-de-espera` · 🔵 INVENTADA · Short · ~38 s · Avisos: 🩺

**Idea:** la sala de espera, "el lugar más largo del mundo": un perro enorme que tiembla más que ella, un gato que la
mira raro, un cachorro que quiere jugar. Kia los ignora a todos (escenario J) y mira la puerta. Cuando la llaman, se
hace la que no se llama Kia.

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01 | hook | La sala de espera de la veterinaria. El lugar más largo del mundo. | Título «ESPERA» · `banco` 🆕 · SENTADA · `puerta` + `cruz` |
| 02 | escena | A mi izquierda, un perro enorme. Tiembla más que yo. Eso me da un poquito de orgullo. | `perro` grande con `loop: tiembla` + `sudor` · RUDA |
| 03 | escena | A mi derecha, un gato en su jaula. Me mira raro. Yo lo ignoro. Soy una profesional. | `gato` 🆕 en transportadora · DIGNA (nariz arriba, `eo 0.5`) |
| 04 | escena | Un cachorrito quiere jugar. Lo siento: no estoy para juegos. Estoy para irme. | `perro` chico que salta con `corazones` · Kia mira la `puerta` (`lx`) |
| 05 | escena | Miro la puerta de salida. Miro a papá. Miro la puerta. Miro a papá. | `seq` MIRA/MIRA_B cada vez más rápido |
| 06 | escena | Dicen mi nombre: Kia. Yo me hago la que no me llamo Kia. | globo «¡KIA!» · mira el techo (`ly -1`) · `nota` (silbando) |
| 07 | escena | No funcionó. Pero el control salió perfecto. Y a la vuelta, ¡a dormir! | `check` · DORMIDA + `zzz` |
| 08 | cierre | ¡Suscribite! Y saludos al gato, que sigue mirándome raro. | Cierre estándar · el `gato` asoma en un costado |

**Nuevo:** 🆕 `banco`, `perro` (grande y chico), `gato` · pose `DIGNA` (o `set` sobre SENTADA: `ht`, `eo 0.5`).
**Miniatura:** Kia digna entre el perro gigante temblando y el gato, título «ESPERA». **Título:** `La sala de espera de la veterinaria, según mi perra 🐶🐱 #Shorts`

### I3 · Detective Kia
`detective-kia` · 🟡 DERIVADA · Short · ~31 s · Avisos: 🩺

**Idea:** Kia junta pistas como detective para saber si la llevan a la veterinaria: papá agarra el carnet, el auto no
dobla para la plaza, el olor a limpio y otros perros nerviosos, la puerta con la crucecita. Caso resuelto… tarde, como
siempre. **A confirmar:** que vayan en auto (si van caminando, la pista 2 es "doblamos para la otra esquina").

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01 | hook | Soy detective. Y tengo un caso: ¿me están llevando a la veterinaria? | Título «CASO» · RUDA con `lupa` 🆕 |
| 02 | escena | Pista uno: papá agarra mi carnet de vacunas. Sospechoso. | cartel «PISTA 1» · `carnet` · `pregunta` |
| 03 | escena | Pista dos: el auto no dobla para la plaza. Dobla para el otro lado. | cartel «PISTA 2» · `auto` · `flecha` que se da vuelta |
| 04 | escena | Pista tres: ese olor. Olor a limpio, a jabón y a otros perros nerviosos. | cartel «PISTA 3» · `olor` · OLFATEA · ceño (`br`) |
| 05 | escena | Pista cuatro: la puerta con la crucecita. Caso resuelto. Me quiero ir. | cartel «PISTA 4» · `puerta` + `cruz` · `check` → TIRA |
| 06 | escena | Lo peor: soy tan buena detective que siempre me doy cuenta en la puerta. | CONFUNDIDA + `sudor` |
| 07 | cierre | Detective Kia, caso cerrado. ¡Suscribite! | Cierre estándar con la `lupa` |

**Nuevo:** 🆕 `lupa`, `carnet`, `auto`, `olor` · poses `OLFATEA`, `TIRA`.
**Miniatura:** RUDA con lupa gigante, título «CASO». **Título:** `Detective Kia: ¿me llevan a la veterinaria? 🔍🐶 #Shorts`

### I4 · La balanza
`la-balanza` · 🟡 DERIVADA · Short · ~30 s · Avisos: 🩺 🥕

**Idea:** la balanza de la veterinaria "no le cae bien". No sabe leer números, pero por la cara de papá era grande.
Kia defiende su panza ("soy de huesos anchos y panza feliz") y mamá ahora cocina con más cuidado.
**A confirmar:** lo que dijo el veterinario (es inventado y suave). Ojo regla 4: con cariño, nunca burla.

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01 | hook | Hay un aparato en la veterinaria que no me cae bien: la balanza. | Título «BALANZA» · `balanza` 🆕 · RUDA |
| 02 | escena | Me suben, la balanza piensa… y dice un número. | Kia arriba de la `balanza` · el visor muestra «. . .» y después «??» |
| 03 | escena | Yo no sé leer números. Pero por la cara de papá, era un número grande. | `humano` papá + globo «¡UH!» · `sudor` |
| 04 | escena | Yo no estoy gordita. Soy de huesos anchos. Y de panza feliz. | PANZA + `aro` + `corazones` (receta 03) |
| 05 | escena | El veterinario dijo que estoy muy bien, pero con lo que se le cae a mamá… despacito. | `mesada` · `zanahoria` `cae` · CONFUNDIDA |
| 06 | escena | Desde ese día, mamá cocina con mucho cuidado. Y yo espero con mucha paciencia. | receta del video «lo que se le cae a mamá»: SENTADA de guardia abajo de la `mesada`, ojos arriba |
| 07 | cierre | Panza redondita y feliz. ¡Suscribite! | Cierre estándar |

**Nuevo:** 🆕 `balanza`. `"comida": true` (zanahoria).
**Miniatura:** Kia arriba de la balanza con «??», título «¿CUÁNTO?». **Título:** `Mi perra vs. la balanza de la veterinaria ⚖️🐶 #Shorts`

### I5 · Kia vs. la veterinaria (relatado como un partido)
`kia-vs-la-veterinaria` · 🔵 INVENTADA · Short · ~37 s · Avisos: 🩺 🥕

**Idea:** la visita relatada como un clásico de fútbol, con marcador: «KIA 0 – VETE 0». Gol de la veterinaria cuando
logran entrar; en el último minuto, premio y golazo de Kia: empate con sabor a victoria.

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01 | hook | Señoras y señores, empieza el clásico: Kia contra la veterinaria. | Título «CLÁSICO» · cartel «KIA 0 - 0 VETE» · sfx `silbato` 🆕 |
| 02 | escena | Kia ve la puerta, frena, se clava… ¡qué defensa, señores! | `puerta` + `cruz` · TIRA · `estrellas` |
| 03 | escena | Papá tira de la correa, Kia resiste, resiste… ¡y entra! Gol de la veterinaria. | `humano` papá + `correa` · Kia se desliza (`set x`) · cartel «0 - 1» |
| 04 | escena | Segundo tiempo. Kia en la mesa. Mira la salida. Busca el contraataque. | `mesa-vete` · MIRA_B · `flecha` hacia la puerta |
| 05 | escena | Revisión de orejas, de dientes, de panza… Kia aguanta como una campeona. | `check` ×3 que entran de a uno · RUDA |
| 06 | escena | Y en el último minuto… ¡premio! ¡Pollito para Kia! ¡Golazo! ¡Empate! | `pollo` `cae` → COME → MASTICA · cartel «1 - 1» · `estrellas` · sfx `mordisco` |
| 07 | escena | Kia sale tirando para su casa. Final del partido: empate con sabor a victoria. | `loop` CORRE + `velocidad` · sfx `silbato` |
| 08 | cierre | ¡Suscribite, que el próximo partido es contra el baño! | Cierre estándar |

**Nuevo:** 🆕 `mesa-vete` · pose `TIRA` · sfx `silbato` (opcional). `"comida": true` (pollo).
**Miniatura:** marcador «1 - 1» gigante y Kia RUDA, título «¡GOL!». **Título:** `Kia vs. la veterinaria: el clásico ⚽🐶 #Shorts`

---

## J · Los otros perros: "ni ahí"

> Los perros de la calle son personajes nuevos (`perro` 🆕): mismo estilo plano que Kia, de otras razas inventadas, sin
> parecido con perros reales del barrio. Ni la casa ni el número de la reja.

### J1 · Ni ahí
`ni-ahi-con-los-perros` · 🟢 REAL · Short · ~33 s

**Idea:** Kia en la calle: pasa un perrito que quiere jugar, uno grandote que le ladra desde la reja, uno que la quiere
oler… y ella mira para adelante y sigue. No es antisocial: tiene una agenda muy ocupada.

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01 | hook | En la calle hay muchos perros. A mí no me importa ninguno. | Título «NI AHÍ» · `loop` CAMINA con DIGNA (nariz arriba) + `piso` 260 |
| 02 | escena | Pasa uno chiquito que quiere jugar. Salta, mueve la cola… Yo, mirando para adelante. | `perro` chico que salta al lado (`mov`) + `corazones` · Kia sigue igual |
| 03 | escena | Pasa uno grandote que me ladra desde la reja. ¡Guau! Yo, mirando para adelante. | `reja` 🆕 + `perro` grande + globo «¡GUAU!» + sfx `ladrido` · Kia ni parpadea |
| 04 | escena | Pasa otro que me quiere oler. Perdón… ¿nos conocemos? | `perro` mediano se acerca · Kia frena, mirada de reojo (`lx`, `br`) · `pregunta` · sigue |
| 05 | escena | Mi familia dice que soy antisocial. Yo digo que tengo una agenda muy ocupada. | cartel «AGENDA» · `lapiz` · SENTADA SEÑALA |
| 06 | escena | Llegar a la esquina, oler el árbol y volver a dormir. No tengo tiempo. | `arbol` · OLFATEA → `cut` DORMIDA + `zzz` |
| 07 | cierre | Si vos también vas por la vida mirando para adelante, ¡suscribite! | Cierre estándar |

**Nuevo:** 🆕 `perro` (chico, grande, mediano), `reja`, `arbol` · poses `DIGNA`, `OLFATEA`.
**Miniatura:** Kia digna adelante y un perro ladrando atrás, título «NI AHÍ». **Título:** `Mi perra ignora a todos los perros de la calle 😎🐶 #Shorts`

### J2 · ¿Por qué al pasillo sí y a los perros no?
`pasillo-si-perros-no` · 🟡 DERIVADA · Short · ~32 s

**Idea:** cruce con «Soy rottweiler»: ¿por qué le ladra a cualquiera en el pasillo pero ignora a los perros de la calle?
"El pasillo es mío. La calle es de todos." Rottweiler en casa, señora en la calle.

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01 | hook | Me preguntan: Kia, si le ladrás a todos en el pasillo, ¿por qué a los perros de la calle no? | Título «¿POR QUÉ?» · CONFUNDIDA |
| 02 | escena | Es muy simple. El pasillo es mío. La calle es de todos. | pantalla partida: `puerta` a la izquierda, `arbol` a la derecha · SEÑALA |
| 03 | escena | Si alguien pasa por MI pasillo: modo rottweiler. Pecho inflado, sombra gigante. | receta 10 (RUDA + `sombra` `fade`) · LADRA_FRENTE + globo «¡GUAU!» |
| 04 | escena | Si un perro me ladra en SU vereda: problema de él. Yo sigo. | `reja` + `perro` grande ladrando · `loop` CAMINA DIGNA |
| 05 | escena | Es como los humanos: en tu casa mandás vos. En la calle, educación. | SENTADA · `check` |
| 06 | escena | Bueno, y también porque en la calle estoy muy ocupada oliendo cosas. | OLFATEA el `arbol` · `huella` ×3 |
| 07 | cierre | Rottweiler en casa, señora en la calle. ¡Suscribite! | Cierre estándar |

**Nuevo:** 🆕 `perro`, `reja`, `arbol` · poses `DIGNA`, `OLFATEA`.
**Miniatura:** mitad RUDA con sombra gigante / mitad DIGNA, título «¿POR QUÉ?». **Título:** `Le ladra al pasillo pero ignora a los perros: la explicación 🐶 #Shorts`

### J3 · Modo ignorar: activado
`modo-ignorar` · 🟡 DERIVADA · Short · ~30 s

**Idea:** estilo videojuego (guiño al hermano gamer): el "sistema" de Kia escanea cada perro. Interés: cero, cero…
hasta que aparece uno con una pelota azul: ¡error, interés cien! Se reinicia: no es SU pelota.

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01 | hook | Activando modo paseo. Sistema de ignorar perros: encendido. | Título «MODO IGNORAR» · cartel «ON» con `check` · `loop` CAMINA DIGNA |
| 02 | escena | Perro detectado. Tamaño: chiquito. Quiere jugar. Nivel de interés: cero. | `perro` chico con `corazones` · cartel «INTERÉS: 0» |
| 03 | escena | Perro detectado. Tamaño: enorme. Está ladrando. Nivel de interés: cero. | `perro` grande + globo «¡GUAU!» · cartel «INTERÉS: 0» |
| 04 | escena | Perro detectado. Tiene una pelota azul… Error. Error. Interés: cien. | `perro` mediano con `pelota` · `exclamacion` · cartel «INTERÉS: 100» que parpadea · Kia frena |
| 05 | escena | Reiniciando sistema… Es solo una pelota. No es MI pelota. Interés: cero otra vez. | `seq` de cabeza que niega (`hx`) · cartel «INTERÉS: 0» · sigue caminando |
| 06 | escena | Paseo completado. Iniciando siesta. | `cut` DORMIDA + `zzz` · cartel «OFF» |
| 07 | cierre | Sistema de suscripción: tocá el botón. ¡Gracias! | Cierre estándar |

**Nuevo:** 🆕 `perro` · pose `DIGNA`.
**Miniatura:** Kia con cartel «INTERÉS: 0» y un perro saltando, título «0». **Título:** `Modo ignorar perros: activado 🤖🐶 #Shorts`

### J4 · El perro que quería ser mi amigo
`el-perro-que-queria-ser-mi-amigo` · 🔵 INVENTADA · Short · ~33 s

**Idea:** un perrito de la cuadra intenta ser su amigo toda la semana: le mueve la cola, le trae un palito, se pone
panza arriba. Kia sigue caminando. El jueves no viene… y ella lo busca. El viernes le mueve la cola una vez. Tierna.

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01 | hook | Hay un perrito en la cuadra que todos los días quiere ser mi amigo. | Título «¿AMIGOS?» · `perro` chico con `corazones` · Kia DIGNA |
| 02 | escena | Lunes: me mueve la cola. Yo sigo caminando. | cartel «LUNES» · `perro` mueve la cola · `loop` CAMINA |
| 03 | escena | Martes: me trae un palito. Yo sigo caminando. | cartel «MARTES» · `palito` 🆕 · sigue |
| 04 | escena | Miércoles: se pone panza arriba. Yo sigo caminando… pero lo miré de reojo. | cartel «MIÉRCOLES» · `perro` panza arriba · Kia mira de reojo (`lx`) |
| 05 | escena | Jueves: no vino. Y yo… lo busqué. Un poquito. Nada más. | cartel «JUEVES» · TRISTE mirando a los lados · `pregunta` |
| 06 | escena | Viernes: ahí estaba. Le moví la cola. Una vez. No se lo cuenten a nadie. | cartel «VIERNES» · `perro` con `corazones` · Kia mueve la cola (`tw`) una vez · `corazon` chico |
| 07 | escena | No somos amigos. Somos conocidos que se mueven la cola. Es distinto. | caminan juntos (`loop` CAMINA los dos) · DIGNA |
| 08 | cierre | ¡Suscribite! Y no le cuentes a nadie que soy buena. | Cierre estándar |

**Nuevo:** 🆕 `perro` (chico, con poses: cola, panza arriba), `palito` · poses `DIGNA`, `TRISTE`.
**Miniatura:** los dos caminando juntos, título «¿AMIGOS?». **Título:** `El perrito que quería ser amigo de mi perra 🥹🐶 #Shorts`

### J5 · Cómo caminar como una reina
`caminar-como-una-reina` · 🟡 DERIVADA · Short · ~31 s

**Idea:** tutorial de Kia para caminar por la vereda "como una reina": mirada al frente, orejas paradas, mover lo poco
que tiene de cola, no mirar al que ladra… y el paso cinco, que contradice todo: parar a oler absolutamente todo.

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01 | hook | Tutorial: cómo caminar por la vereda como una reina. | Título «REINA» · DIGNA con `corona` 🆕 |
| 02 | escena | Paso uno: la mirada siempre al frente. El horizonte es tu destino. | cartel `numero` 1 · `loop` CAMINA DIGNA + `piso` 200 |
| 03 | escena | Paso dos: orejas bien paradas, como antenas de la elegancia. | cartel `numero` 2 · orejas arriba (`el/er`) · `estrellas` en las puntas |
| 04 | escena | Paso tres: mover la cola. Bueno, lo que tengo de cola. Es chiquita, pero se mueve. | cartel `numero` 3 · primer plano de la cola (`tw` en `seq` rápido) |
| 05 | escena | Paso cuatro: si un perro te ladra, no lo mires. Las reinas no discuten. | cartel `numero` 4 · `perro` grande ladrando · DIGNA |
| 06 | escena | Paso cinco: parar a oler absolutamente todo. Las reinas también se informan. | cartel `numero` 5 · OLFATEA el `arbol` · `humano` papá esperando (`ma 0.5`) |
| 07 | cierre | Reina de la vereda, a sus órdenes. ¡Suscribite! | Cierre estándar con la `corona` |

**Nuevo:** 🆕 `corona` (opcional), `perro`, `arbol` · poses `DIGNA`, `OLFATEA`.
**Miniatura:** DIGNA con corona, título «REINA». **Título:** `Cómo caminar como una reina (tutorial de mi perra) 👑🐶 #Shorts`

---

## K · Cruces y especiales

### K1 · Mis dos personalidades
`mis-dos-personalidades` · 🟡 DERIVADA · Short · ~34 s

**Idea:** cruce de D y J: Kia adentro (ve la correa, corre, se esconde, festeja a los gritos) contra Kia en la vereda
(tranquila, elegante, ignora a todos los perros). Ni la familia ni ella saben cuál es la verdadera.

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01 | hook | Tengo dos personalidades: Kia en casa y Kia en la vereda. | Título «2 KIAS» · cartel «EN CASA / EN LA VEREDA» · SENTADA |
| 02 | escena | Kia en casa: ve la correa, grita, corre y se esconde abajo de la mesa. | cartel «EN CASA» · LADRA_FRENTE → `loop` CORRE → ESCONDIDA abajo de la `mesa` (todo rápido) |
| 03 | escena | Kia en la vereda: tranquila, elegante, mirando para adelante. | cartel «EN LA VEREDA» · `loop` CAMINA DIGNA + `piso` 200 · `nota` |
| 04 | escena | Pasa un perro que quiere jugar. Kia en la vereda: ni lo mira. | `perro` chico con `corazones` · sigue igual |
| 05 | escena | Pasa un perro que ladra. Kia en la vereda: sigue de largo. | `perro` grande + globo «¡GUAU!» · sigue igual |
| 06 | escena | Volvemos a casa. Kia en casa: ¡corre, salta, ladra, festeja! | `puerta` · CONTENTA con saltos (`jy`) + `estrellas` · sfx `ladrido-doble` |
| 07 | escena | Mi familia todavía no sabe cuál de las dos soy. Yo tampoco. | CONFUNDIDA + `pregunta` ×2 |
| 08 | cierre | ¿Tu perro también tiene dos personalidades? ¡Suscribite! | Cierre estándar |

**Nuevo:** 🆕 `mesa`, `perro` · poses `ESCONDIDA`, `DIGNA`.
**Miniatura:** Kia mitad escondida / mitad digna, título «2 KIAS». **Título:** `Mi perra tiene dos personalidades 😱😎 #Shorts`

### K2 · Mis miedos (siendo rottweiler)
`mis-miedos-de-rottweiler` · 🟡 DERIVADA · 16:9 + Short · 16:9 ~37 s · Short ~32 s (7 escenas) · Avisos: 🩺 🌊

**Idea:** Kia "es rottweiler", pero tiene algunas… precauciones: la ola, la puerta de la veterinaria, el collar, el
sillón y, el número uno, las valijas (porque pueden significar que se van sin ella). Cierre tierno: con su familia
al lado, no le tiene miedo a casi nada.

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01★ | hook | Soy rottweiler, ya lo saben. Pero hasta las rottweiler tienen algunos… cuidados. | Título «MIEDOS» · receta 10 (RUDA + `sombra`) |
| 02★ | ranking | Número cinco: la ola. Viene, se va, viene. No confío. | tarjeta `titulo` «MIS CUIDADOS» `vacios` 5 · `ola` que avanza · Kia retrocede |
| 03★ | escena | Número cuatro: la puerta de la veterinaria. Ahí tiro para casa con todo. | `numero` 4 · `puerta` + `cruz` · TIRA |
| 04 | escena | Número tres: el collar. No me da miedo, me da nervios. Pero me escondo igual. | `numero` 3 · `collar` · ESCONDIDA atrás de la `cortina` |
| 05★ | escena | Número dos: el sillón. Desde que me ganó, lo respeto. | `numero` 2 · `sillon` · RUDA mirándolo con respeto (`br` suave) |
| 06★ | escena | Y número uno: las valijas. Porque una valija puede significar que se van sin mí. | `numero` 1 · `valija` · TRISTE |
| 07★ | escena | Pero con mi familia al lado no le tengo miedo a nada. Bueno, a casi nada. | `humano` mamá, papá y hermano · CONTENTA + `corazones` |
| 08★ | cierre | ¿A qué le tiene miedo tu perro? ¡Contame y suscribite! | Cierre estándar |

**Nuevo:** 🆕 `ola`, `collar`, `cortina`, `sillon`, `valija` · poses `TIRA`, `ESCONDIDA`, `TRISTE`.
**Miniatura:** RUDA con sombra gigante y una valija chiquita que la asusta, título «¿MIEDO YO?».
**Título:** `Los miedos de una bulldog que se cree rottweiler 😨🐶` (Short: `… #Shorts`)

### K3 · Mi año en un minuto
`mi-anio-en-un-minuto` · 🟡 DERIVADA · Short · ~38 s · Avisos: 🩺 🌊

**Idea:** resumen del año (para publicar a fin de diciembre): la playa, el río, la vacuna, el sillón, la veterinaria,
los perros ignorados y, sobre todo, dormir. Junta todos los escenarios reales.

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01 | hook | Se termina el año. Este es mi resumen en un minuto. | Título «MI AÑO» · SALUDO · `estrellas` |
| 02 | escena | En el verano fui a la playa, traje piedras y media playa en la panza. | `playa` · PELOTA con `piedra` · `arena` |
| 03 | escena | Salté de un puente, me hundí como una piedra, y mi hermano me salvó. | `rio` · `brazos` que la levantan · `corazones` |
| 04 | escena | Me dieron mi vacuna anual. Fui valiente. Casi. | `estrella` + sfx `pop` · RUDA → `gota` |
| 05 | escena | Salté al sillón, no llegué, y anduve renga un par de días. Ya estoy perfecta. | CUELGA → RENGA → CONTENTA |
| 06 | escena | Tiré para irme de la veterinaria todas las veces. Récord invicto. | TIRA · cartel «INVICTA» |
| 07 | escena | Ignoré a todos los perros de la cuadra. Sin excepción. | `loop` CAMINA DIGNA · `perro` ×2 |
| 08 | escena | Y dormí. Dormí muchísimo. Más que nadie. | `seq` de todas las poses de dormir (DORMIDA → SENTADA → PANZA_ARRIBA → SPLOOT → PLOP) |
| 09 | cierre | Gracias por acompañarme este año. ¡Suscribite, que el que viene hay más! | Cierre estándar |

**Nuevo:** reusa todo lo de los escenarios anteriores (hacerla al final).
**Miniatura:** SALUDO con estrellas, título «MI AÑO». **Título:** `Mi año en un minuto (por Kia) 🎉🐶 #Shorts`

### K4 · Preguntas rápidas
`preguntas-rapidas` · 🟡 DERIVADA · Short · ~30 s · Avisos: 🩺

**Idea:** ronda de preguntas con respuestas cortitas y secas, una por escena (ritmo de Short). La última ("¿qué es lo
que más te gusta?") no la contesta: se duerme. **Casi todo con lo que ya existe** (LAME se puede reemplazar por COME).
Sirve como formato fijo con preguntas de los comentarios.

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01 | hook | Ronda de preguntas rápidas. Respondo todo. O casi. | Título «PREGUNTAS» · SENTADA · `pregunta` ×3 |
| 02 | escena | ¿Sabés nadar? No. Próxima pregunta. | cartel «¿SABÉS NADAR?» · RUDA · `cruz` |
| 03 | escena | ¿Sabés bajar el vidrio del auto? Sin comentarios. | cartel «¿EL VIDRIO?» · mira al costado (`lx -1`) + `nota` |
| 04 | escena | ¿Por qué te escondés cuando te quieren poner el collar? Nervios. Muchos nervios. | cartel «¿EL COLLAR?» · `sudor` · `seq` temblando |
| 05 | escena | ¿Qué pensás de los otros perros? ¿Qué perros? | cartel «¿PERROS?» · CONFUNDIDA |
| 06 | escena | ¿Por qué te lamés tanto las patas? Porque pican. Siguiente. | cartel «¿LAS PATAS?» · LAME (o COME) · `check` |
| 07 | escena | ¿Qué es lo que más te gusta hacer? | cartel «¿LO QUE MÁS TE GUSTA?» · `cut` DORMIDA_PLOP en el medio de la pregunta · `zzz` + `ronquido` |
| 08 | cierre | Dejá tu pregunta en los comentarios, y ¡suscribite! | Cierre estándar |

**Nuevo:** nada obligatorio (LAME opcional).
**Miniatura:** Kia con signos de pregunta, título «¿?». **Título:** `Preguntas rápidas a mi perra 🎤🐶 #Shorts`

### K5 · Diez cosas que aprendí
`diez-cosas-que-aprendi` · 🟡 DERIVADA · 16:9 + Short · 16:9 ~49 s · Short ~32 s (8 escenas) · Avisos: 🩺 🌊 🚗

**Idea:** el video que resume todo el banco de historias en diez lecciones, del puente al botón del vidrio.
La número diez, obvio: dormir arregla todo.

| # | Tipo | Voz de Kia | En pantalla |
|---|---|---|---|
| 01★ | hook | Diez cosas que aprendí en mi vida de perra. Bueno, de humana de cuatro patitas. | Título «10 COSAS» · SALUDO |
| 02★ | ranking | Una: primero se mira, después se salta. Lo aprendí en un puente. | tarjeta `titulo` «LO QUE APRENDÍ» `vacios` 10 · `puente` chiquito |
| 03★ | escena | Dos: la pelota azul gana siempre. Hasta con el collar. | `numero` 2 · `pelota` + `collar` · PELOTA |
| 04 | escena | Tres: la arena de la playa vuelve con vos. Y se queda una semana. | `numero` 3 · SACUDE con `polvo` color arena |
| 05★ | escena | Cuatro: el mar se mira desde la orilla. Yo llego, freno y vuelvo. | `numero` 4 · `ola` · Kia frena y vuelve |
| 06 | escena | Cinco: la veterinaria me cuida, aunque yo tire para irme. | `numero` 5 · TIRA · `corazon` |
| 07★ | escena | Seis: si un perro te ladra en la calle, seguís caminando. | `numero` 6 · `perro` + globo «¡GUAU!» · DIGNA |
| 08 | escena | Siete: si aparece una valija, no te despegás de tu familia. | `numero` 7 · `valija` · Kia arriba |
| 09★ | escena | Ocho: el botón del vidrio existe. No digo más. | `numero` 8 · `boton` · `nota` (silbando) |
| 10 | escena | Nueve: si te mandan reposo, festejá. Es dormir con permiso. | `numero` 9 · `venda` · CONTENTA |
| 11★ | dormir | Y diez… dormir. Dormir arregla todo. | DORMIDA_PLOP (`numero` 10, `9x16` → 6) |
| 12★ | cierre | ¿Cuál te gustó más? Contame. ¡Y suscribite! | Cierre estándar |

**Nuevo:** reusa todo lo de los escenarios anteriores (hacerlo al final).
**Miniatura:** Kia con la tarjeta «10», título «10 COSAS». **Título:** `10 cosas que aprendí siendo perra (por Kia) 🐶📋` (Short: `… #Shorts`)

---

## Banco de ideas rápidas

Más ideas, en una línea, para cuando se terminen las de arriba. Para usarlas: `Seguí GENERAR_VIDEOS.md. IDEA: <la fila>`.
Todas son Short.

| Clave | Título | Gancho (voz de Kia) | Remate | Sale de |
|---|---|---|---|---|
| `inspectora-de-valijas` | Inspectora de valijas | "Nada entra a esta valija sin mi aprobación." | Aprueba el buzo del hermano porque huele a él… y se acuesta arriba | E |
| `la-foto-del-carnet` | La foto de mi carnet | "Para el carnet necesito una foto. Soy muy fotogénica." | Todas las fotos salen con la lengua afuera o dormida | B |
| `kia-veterinaria-de-peluches` | Kia, veterinaria | "Hoy la veterinaria soy yo. Paciente: la pelota azul." | Le "pone la vacuna" con una estrellita y la pelota rebota y se escapa: ahora entiende | I |
| `el-vecino-que-ladra` | El vecino que ladra | "Hay un perro que me ladra todos los días a la misma hora." | Ella lo usa de despertador para ir a dormir la siesta | J |
| `jurado-de-perros` | Jurado de perros | "No miro a los perros de la calle. Pero les pongo nota." | Se pone 10 a sí misma | J |
| `el-puente-la-revancha` | El puente: la revancha | "Volví al puente. Esta vez, primero miré." | Miró tanto que se acostó a dormir en el medio del puente (con chaleco) | G |
| `aprendo-a-nadar` | Aprendo a nadar (en la orilla) | "Con chaleco, mi hermano me enseña a nadar." | Nada tres segundos, sale y se seca en la toalla del hermano | G |
| `semaforo-de-nervios` | El semáforo de mis nervios | "Verde: dormida. Amarillo: escucho llaves. Rojo: veo la correa." | Rojo titilante: me escondo abajo de la mesa | D |
| `cuento-piedras-para-dormir` | Cuento piedras para dormir | "Los humanos cuentan ovejas. Yo cuento piedras de playa." | Se duerme en la piedra dos | F + Dormir |
| `lo-que-me-cuentan-mis-patas` | Lo que me cuentan mis patas | "Mis patas saben dónde estuve: arena, pasto, barro…" | La última huella es de almohadón: "estuve durmiendo" | C + F |
| `la-ojota-ajena` | La ojota ajena | "En la playa traje una piedra, otra piedra… y una ojota." | No era de nadie de la familia. La devolvimos | F |
| `volver-al-almohadon` | El reencuentro con mi almohadón | "Volvimos de vacaciones. Lo primero: mi almohadón." | Escena de película romántica en cámara lenta | E |
| `siesta-en-el-auto` | La siesta en el auto | "El auto es la mejor cama: se mueve solo." | Cuando el auto para, se despierta indignada | H |
| `ruidos-del-auto` | Los ruidos del auto | "El auto hace ruidos raros: clic-clac, piii, bocina." | Al único que le ladra es al limpiaparabrisas | H |
| `ultimo-paso-del-paseo` | El último paso del paseo | "A la ida camino como una reina. A la vuelta…" | Se planta a una cuadra de casa y la llevan a upa | D + J |
| `patitas-de-invierno` | Patitas de invierno | "En invierno las baldosas están heladas." | Camina en puntitas y termina sobre el almohadón al sol | C |

---

## Compilados 16:9 (videos largos con las mismas historias)

Las versiones 16:9 de arriba duran 30–50 s. Para tener videos largos (2–3 min, mejores para el canal principal), se
juntan varias historias de un escenario en **una sola ficha 16:9**: cada historia es un capítulo que arranca con su
`hook` (tarjeta de título) y pierde su `cierre`, salvo la última. La voz y la pantalla son las mismas; solo cambia el
orden. Hacelos **después** de los Shorts que los componen (todo lo 🆕 ya va a estar construido).

| Clave | Título | Capítulos | Duración aprox. |
|---|---|---|---|
| `compilado-playa` | Kia en la playa: piedras, arena y el mar enemigo | F5 → F1 → F2 → F4 → F3 | ~2 min 30 s |
| `compilado-veterinaria` | Kia y la veterinaria: todos los capítulos | I3 → I1 → I2 → B1 → I4 → I5 | ~3 min |
| `compilado-auto` | Kia en el auto: el misterio del botón y más | H1 → H3 → H2 → H4 → H5 | ~2 min 30 s |
| `compilado-perros` | Kia vs. los perros de la calle | J1 → J2 → J3 → J4 → J5 | ~2 min 30 s |
| `compilado-nervios` | Kia y el paseo: nervios, escondites y collar | D4 → D1 → D2 → D3 → D5 → K1 | ~3 min |
| `compilado-valijas` | Kia y los viajes: ¡no me dejen! | E1 → E2 → E3 → E4 → E5 | ~2 min 30 s |
| `compilado-salud` | Kia, la paciente: pata, vacuna y alergias | A1 → A2 → A4 → B3 → C1 → C5 | ~3 min |
| `compilado-heroe` | El día que mi hermano me salvó (y lo que aprendí) | G1 → G3 → G4 → G2 | ~2 min 10 s |

---

## Inventario de cosas nuevas (poses, objetos y sonidos)

Todo lo 🆕 que piden las historias, agrupado en **lotes** según cuántas historias destraba cada uno. Construí un lote
entero (pose-lab + `--iconos`), mostralo al usuario y recién después hacé las historias que dependen de él.
Mismo estilo que lo actual: contorno grueso `${L}`, colores de `identidad/kia.css`, sin emojis.

### Lote 1 — destraba más historias

| Qué | Tipo | Cómo es | Historias |
|---|---|---|---|
| `perro` | personaje | Perros genéricos de perfil, planos, de 3 tamaños (chico juguetón, mediano, grande que ladra), con cola animable y variante panza arriba | H2, I2, J1–J5, K1, K5 |
| `ESCONDIDA` | pose | Agachada, panza al piso, orejas bajas, ojos grandes; pensada para ir atrás o abajo de un objeto | D1, D3, D4, D5, F3, H2, K1, K2 |
| `DIGNA` | pose | Caminando o sentada con la nariz arriba y los ojos entrecerrados (puede ser `set` sobre CAMINA/SENTADA: `ha`, `ht`, `eo 0.5`) | I2, J1–J5, K1, K3, K5 |
| `auto` + `boton` + `arbol` | objetos | Interior genérico de auto: puerta con ventanilla, vidrio que baja (`mov`), botón visible; afuera, árboles que pasan | E3, E5, H1–H5, I3 |
| `VENTANILLA` | pose | Parada en dos patas con las delanteras apoyadas en la puerta, mirando afuera; orejas que flamean (`ew`) | E3, E5, H1–H5 |
| `playa` + `ola` + `piedra` + `arena` | objetos | Fondo de arena y mar; ola que avanza y retrocede; piedra redonda gris; puntitos de arena para pegar sobre Kia | E5, F1–F5, G2, K2, K3, K5 |

### Lote 2

| Qué | Tipo | Cómo es | Historias |
|---|---|---|---|
| `sillon` | objeto | Sillón de living de perfil, alto para Kia (el asiento a la altura de sus orejas) | A1, A3, A5, G4, K2 |
| `SALTA` · `CUELGA` | poses | Perfil en el aire, patas estiradas · colgada del borde con las delanteras, traseras en el aire | A1, A3, A5, E1, G1, G4 |
| `RENGA_A/B` · `venda` | pose + objeto | Caminar de perfil con una pata delantera levantada · vendita blanca pegada a la pata | A1, A2, A4, A5, K3, K5 |
| `TIRA` | pose | Perfil, cuerpo hacia atrás, patas delanteras clavadas, cabeza baja; con la `correa` tensa | I1, I3, I5, K2, K3, K5 |
| `mesa-vete` | objeto | Camilla de metal con patas finas (la puerta de la veterinaria = `puerta` + `cruz`) | B1, I1, I5 |
| `valija` | objeto | Valija con ruedas, abierta (con ropa) y cerrada; también chica | B2, E1–E3, E5, K2, K5 |
| `collar` · `correa-suelta` | objetos | Collar azul con chapita · correa colgada o en la mano de un humano | C3, D1–D5, K2, K5 |
| `mesa` · `cortina` | objetos | Mesa de comedor de perfil (para esconderse abajo) · cortina hasta el piso | D1, D3, D5, K1, K2 |
| `LAME_A/B` + sfx `slurp` | pose + sonido | De frente, pata levantada a la boca, lengua afuera | C1, C2, C3, C5, K4 |
| `TRISTE` | pose | Orejas caídas, ojos grandes y brillantes, cabeza baja (puede ser `set`) | C3, E4, J4, K2 |
| `OLFATEA` | pose | Perfil, nariz al piso, cola arriba | E5, H2, I3, J1, J2, J5 |

### Lote 3 — el río (escenario G)

| Qué | Tipo | Cómo es | Historias |
|---|---|---|---|
| `puente` + `rio` | objetos | Puente genérico de baranda simple (sin lugar reconocible) · agua azul con superficie ondulada | G1–G4, K3, K5 |
| `NADA` | pose | Perfil con solo cabeza y orejas fuera del agua, patitas que se mueven en `loop`; cara de esfuerzo, no de miedo | G1, G3 |
| `MOJADA` · `SACUDE` | poses | Pelo aplastado con gotitas · sacudida de frente con borrones y gotas o arena volando | F3, G1, K5 |
| `burbujas` | objeto | Burbujitas que suben | G1, G4 |
| `brazos` | objeto | Dos brazos humanos genéricos (manga y mano, sin cuerpo) que la levantan | G1–G4, K3 |
| `chaleco` | objeto | Chaleco salvavidas naranja con manija, pegado a Kia | G1, G3 |

### Lote 4 — sueltos (uno o dos videos cada uno)

`escalon` y `escalerita` (A3) · `carnet` (B2, E2, I3) · `bichito` (B4) · `microfono`, `noche` (C2, E3) · `banera`,
`toalla` (C3, C4, F3) · `llaves` (D4) · `caracol`, `alga`, `pez` (F2, F4) · `gaviota`, `pozo` y pose `CAVA` (F5) ·
`traba` (H1) · `olor` (H2, H3, I3) · `volante`, `anteojos` (H5) · `banco`, `gato` (I2) · `lupa` (I3) · `balanza` (I4) ·
`reja` (J1, J2) · `palito` (J4) · `corona` (J5).

### Sonidos nuevos

`slurp` (lamido), `splash`, `estornudo`, `llaves`, `bolsa`, `correa` (tintineo), `olas` (ambiente), `viento`, `silbato`.
Solo generados localmente o CC0 / CC BY, registrados en `plantilla/CREDITOS.md` (regla 11). Si falta alguno, el video
sale sin ese sonido (no frena nada).

---

## Orden sugerido de producción

1. **Ya, sin construir casi nada:** B3 · E4 · K4 · D5 (con `puerta` en vez de cortina) · B1 (sin `mesa-vete`: Kia en
   el piso) · A4 (sin `venda`).
2. **Lote 1** → todo J, todo H, todo F, K1.
3. **Lote 2** → todo A, todo D, todo E, I1–I5, C1–C5, B2, B4, K2.
4. **Lote 3** → todo G (consultarlo antes con la familia).
5. **Al final:** K3 (publicar a fin de diciembre), K5 (el que junta todo) y los compilados 16:9.

Ritmo posible: 3 Shorts por semana + un compilado 16:9 cada dos semanas = las 53 historias y los 8 compilados en
~4 meses, sin contar las 16 ideas rápidas.

---

## Material real para ir filmando (para cuando esté el formato `real` / `mixto`)

Cada escenario real es todavía mejor con un clip de verdad al lado del animado. Ideas de tomas con el celular, cuidando
la regla de privacidad (sin caras, sin uniformes, sin carteles, patentes ni números de casa):

| Escenario | Toma |
|---|---|
| A | Kia mirando el sillón desde el piso (cámara baja); Kia subiendo por una escalerita o almohadón |
| C | Primer plano de Kia lamiéndose la pata, con el sonido (el "ASMR" real) |
| D | Kia escondida abajo de la mesa cuando aparece la correa (sin caras: solo la mano con la correa) |
| E | Kia mirando una valija abierta; Kia sentada arriba de la valija |
| F | Cámara lenta: Kia corriendo a buscar la piedra; Kia frenando en la orilla cuando viene la ola; Kia llena de arena |
| H | Desde el asiento de atrás: la pata en el botón y el vidrio que baja (sin la patente ni el paisaje reconocible) |
| I | El tirón en la vereda antes de entrar (sin el cartel de la veterinaria) |
| J | Kia caminando con un perro que ladra atrás de una reja (sin la casa ni el número) |

---

## Filas para `guiones/guiones.csv`

Listas para pegar al final del CSV (UTF-8 con BOM, separador `;`). Estado `propuesto`: cuando se use una, el agente la
pasa a `guion listo`.

```
el-salto-que-no-llego;El salto que no llegó;animado;9x16;A1 de HISTORIAS_KIA.md. El salto heroico al sillón contado como una epopeya en cámara lenta, que termina en papelón, renguera y mimos.;propuesto
renga-con-drama;Renga, pero con drama;animado;9x16;A2 de HISTORIAS_KIA.md. Kia descubre que rengueando le dan mimos y sigue rengueando cuando ya está curada… hasta que aparece la pelota azul y sale corriendo con las cuatro patas.;propuesto
kia-vs-el-sillon;Kia vs. el sillón: la revancha;animado;9x16;A3 de HISTORIAS_KIA.md. Parodia de película de boxeo: Kia entrena tres días para vencer al sillón.;propuesto
me-mandaron-reposo;Me mandaron reposo (mi deporte favorito);animado;9x16;A4 de HISTORIAS_KIA.md. Después de la pata, le indican reposo: Kia no puede creer su suerte, porque eso es lo que hace todos los días.;propuesto
tutorial-subirse-al-sillon;Tutorial: cómo subirse a un sillón (según Kia);animado;16x9,9x16;A5 de HISTORIAS_KIA.md. Tutorial en pasos numerados para perros de patas cortas.;propuesto
mi-vacuna-anual;Mi vacuna anual (y lo valiente que fui);animado;9x16;B1 de HISTORIAS_KIA.md. Kia cuenta lo valiente que fue y la imagen la contradice todo el tiempo (tiembla, mira para otro lado, se le cae una gotita).;propuesto
mi-carnet-de-vacunas;Mi carnet de vacunas (es mi documento);animado;9x16;B2 de HISTORIAS_KIA.md. Los humanos tienen documento, Kia tiene el carnet de vacunas y lo usa como prueba de que es humana.;propuesto
el-dia-despues-de-la-vacuna;El día después de la vacuna;animado;9x16;B3 de HISTORIAS_KIA.md. 'hoy, tranquila', y Kia se lo toma muy en serio: tres 'Dormir', servicio cinco estrellas y un hermano que pregunta cada cinco minutos si está bien.;propuesto
para-que-sirven-las-vacunas;Para qué sirven las vacunas (explicado por Kia);animado;16x9,9x16;B4 de HISTORIAS_KIA.md. Explicación para chicos: la vacuna 'entrena' al cuerpo para reconocer a los bichitos invisibles, Kia queda con un escudo y los bichitos rebotan.;propuesto
por-que-me-lamo-las-patas;¿Por qué me lamo tanto las patas?;animado;9x16;C1 de HISTORIAS_KIA.md. Kia explica, sin vergüenza, que los bulldogs franceses tienen la piel sensible y a veces alergias, mamá le dice '¡basta!' y ella para… durante un segundo.;propuesto
asmr-de-patas;ASMR de patas (no recomendado);animado;9x16;C2 de HISTORIAS_KIA.md. Kia conduce un 'canal de relajación' con micrófono y el sonido de sus lamidas.;propuesto
cosas-que-me-dan-alergia;Cosas que me dan alergia (según Kia);animado;16x9,9x16;C3 de HISTORIAS_KIA.md. Ranking de 'alergias': mezcla de verdad (las patas que pican) y de chiste (el baño, el collar cuando está cómoda, que el hermano se vaya al colegio sin ella).;propuesto
spa-de-patitas;Spa de patitas;animado;9x16;C4 de HISTORIAS_KIA.md. Limpiar y secar las patas al volver de la calle (cuidado común en perros con alergia) contado como un spa de lujo, con Kia de diva y toalla en la cabeza.;propuesto
lamer-o-no-lamer;Lamer o no lamer: el dilema;animado;9x16;C5 de HISTORIAS_KIA.md. Parodia de 'ser o no ser': la conciencia le dice que no, la pata le dice que sí.;propuesto
quiero-pasear-pero-me-escondo;Quiero pasear… pero me escondo;animado;9x16;D1 de HISTORIAS_KIA.md. La contradicción de Kia: ama el paseo, pero cuando ve la correa se pone tan nerviosa que se esconde.;propuesto
mision-collar;Misión collar;animado;9x16;D2 de HISTORIAS_KIA.md. Película de espías: 'Misión: ponerle el collar a Kia'.;propuesto
mis-escondites;Mis escondites cuando viene el collar;animado;9x16;D3 de HISTORIAS_KIA.md. Ranking de escondites cada vez peores, hasta el puesto uno: cerrar los ojos ('si yo no te veo, vos no me ves').;propuesto
el-ruidito-de-la-correa;El ruidito de la correa;animado;9x16;D4 de HISTORIAS_KIA.md. Kia puede estar en la otra punta de la casa durmiendo, pero distingue cada ruido: llaves, bolsa… y la correa.;propuesto
paseo-minuto-a-minuto;Un paseo minuto a minuto;animado;9x16;D5 de HISTORIAS_KIA.md. Reloj en pantalla: 12 minutos para ponerle el collar, 27 de paseo feliz y vuelta a dormir.;propuesto
cuando-veo-las-valijas;Cuando veo las valijas;animado;9x16;E1 de HISTORIAS_KIA.md. Aparece la valija y empieza el pánico: corre para un lado y para el otro, mira la valija, mira a mamá.;propuesto
yo-tambien-hice-mi-valija;Yo también hice mi valija;animado;9x16;E2 de HISTORIAS_KIA.md. Kia arma su propia valija: pelota azul, almohadón, hueso de juguete y el carnet de vacunas.;propuesto
la-noche-antes-del-viaje;La noche antes del viaje;animado;9x16;E3 de HISTORIAS_KIA.md. Kia hace guardia toda la noche al lado de las valijas para que no se vayan sin ella.;propuesto
se-fueron-sin-mi;Se fueron sin mí (veinte minutos);animado;9x16;E4 de HISTORIAS_KIA.md. Cuando la dejan sola un rato, para Kia pasan años: se sienta frente a la puerta, suspira, y cuando vuelven hace una fiesta como si volvieran de la guerra.;propuesto
mi-diario-de-vacaciones;Mi diario de vacaciones;animado;16x9,9x16;E5 de HISTORIAS_KIA.md. Diario de viaje, día por día: el auto (y el vidrio que 'se bajó solo'), revisar la casa nueva, la playa llena de arena, el mar que la quiere mojar, dormir, y volver al…;propuesto
piedra-arena-y-nada-de-agua;Piedra, arena y nada de agua;animado;9x16;F1 de HISTORIAS_KIA.md. El juego de la piedra en la playa: el hermano la tira, Kia corre, la trae, otra y otra.;propuesto
hasta-la-orilla-nomas;Hasta la orilla nomás;animado;9x16;F2 de HISTORIAS_KIA.md. La piedra cae al agua: Kia corre, corre… y frena en la orilla.;propuesto
arena-en-todos-lados;Arena en todos lados;animado;9x16;F3 de HISTORIAS_KIA.md. Una semana después de la playa sigue apareciendo arena: en el auto, en el almohadón, en la cama de mamá.;propuesto
califico-piedras;Califico piedras de playa;animado;9x16;F4 de HISTORIAS_KIA.md. Kia, experta, califica lo que encuentra en la playa como jurado: piedra redonda 10, piedra chata 6 (rebota en el agua: traición), caracol 0 (se mueve solo), alga −5.;propuesto
mi-primera-vez-en-la-playa;Mi primera vez en la playa;animado;9x16;F5 de HISTORIAS_KIA.md. El descubrimiento de la playa: un piso blandito que se mete entre los dedos, un 'charco gigante' que se mueve solo, pájaros que se ríen desde arriba… y lo mejor: hacer…;propuesto
el-dia-que-salte-del-puente;El día que salté del puente;animado;9x16;G1 de HISTORIAS_KIA.md. Kia cuenta cómo vio a su hermano en el río desde el puente, saltó sin mirar, se hundía con sus patitas cortas… y él la sacó.;propuesto
mi-hermano-mi-heroe;Mi hermano, mi héroe;animado;16x9,9x16;G2 de HISTORIAS_KIA.md. Homenaje al hermano (el que hace el canal): ranking de sus 'hazañas', de la más chica a la más grande.;propuesto
mi-chaleco-salvavidas;Mi chaleco salvavidas;animado;9x16;G3 de HISTORIAS_KIA.md. Después del río le regalan un chaleco: al principio cree que es un disfraz, la manija sirve para levantarla como una valija (poco digno)… pero en el agua ¡flota como un…;propuesto
primero-se-mira;Primero se mira, después se salta;animado;9x16;G4 de HISTORIAS_KIA.md. Kia tiene una regla nueva y cuenta las dos veces que la aprendió a la fuerza: el sillón y el puente.;propuesto
sabe-o-no-sabe;¿Sabe o no sabe? El misterio del botón;animado;9x16;H1 de HISTORIAS_KIA.md. El gran misterio familiar: Kia se para en la puerta, apoya la pata justo en el botón y el vidrio baja.;propuesto
kia-la-copiloto;Kia, la copiloto;animado;9x16;H2 de HISTORIAS_KIA.md. Kia hace de GPS: 'en cien metros, doblá…', 'recalculando: olor a pollito'.;propuesto
orejas-al-viento;Orejas al viento;animado;9x16;H3 de HISTORIAS_KIA.md. El momento favorito de Kia, en cámara lenta: el vidrio baja, despegan las orejas, flamean los cachetes, la lengua afuera… 'soy un comercial de shampoo'.;propuesto
ya-llegamos;¿Ya llegamos?;animado;9x16;H4 de HISTORIAS_KIA.md. Viaje largo: Kia pregunta '¿ya llegamos?' cada cinco minutos, como un chico.;propuesto
sone-que-manejaba;Soñé que manejaba;animado;9x16;H5 de HISTORIAS_KIA.md. Sueño: Kia maneja con anteojos de sol, va a la plaza dos veces, pasa por la veterinaria y acelera, baja todos los vidrios.;propuesto
operativo-escape-veterinaria;Operativo escape;animado;9x16;I1 de HISTORIAS_KIA.md. Van caminando tranquilos hasta que Kia ve LA puerta.;propuesto
la-sala-de-espera;La sala de espera;animado;9x16;I2 de HISTORIAS_KIA.md. La sala de espera, 'el lugar más largo del mundo': un perro enorme que tiembla más que ella, un gato que la mira raro, un cachorro que quiere jugar.;propuesto
detective-kia;Detective Kia;animado;9x16;I3 de HISTORIAS_KIA.md. Kia junta pistas como detective para saber si la llevan a la veterinaria: papá agarra el carnet, el auto no dobla para la plaza, el olor a limpio y otros perros…;propuesto
la-balanza;La balanza;animado;9x16;I4 de HISTORIAS_KIA.md. La balanza de la veterinaria 'no le cae bien'.;propuesto
kia-vs-la-veterinaria;Kia vs. la veterinaria (relatado como un partido);animado;9x16;I5 de HISTORIAS_KIA.md. La visita relatada como un clásico de fútbol, con marcador: «KIA 0 – VETE 0».;propuesto
ni-ahi-con-los-perros;Ni ahí;animado;9x16;J1 de HISTORIAS_KIA.md. Kia en la calle: pasa un perrito que quiere jugar, uno grandote que le ladra desde la reja, uno que la quiere oler… y ella mira para adelante y sigue.;propuesto
pasillo-si-perros-no;¿Por qué al pasillo sí y a los perros no?;animado;9x16;J2 de HISTORIAS_KIA.md. Cruce con «Soy rottweiler»: ¿por qué le ladra a cualquiera en el pasillo pero ignora a los perros de la calle?;propuesto
modo-ignorar;Modo ignorar: activado;animado;9x16;J3 de HISTORIAS_KIA.md. Estilo videojuego (guiño al hermano gamer): el 'sistema' de Kia escanea cada perro.;propuesto
el-perro-que-queria-ser-mi-amigo;El perro que quería ser mi amigo;animado;9x16;J4 de HISTORIAS_KIA.md. Un perrito de la cuadra intenta ser su amigo toda la semana: le mueve la cola, le trae un palito, se pone panza arriba.;propuesto
caminar-como-una-reina;Cómo caminar como una reina;animado;9x16;J5 de HISTORIAS_KIA.md. Tutorial de Kia para caminar por la vereda 'como una reina': mirada al frente, orejas paradas, mover lo poco que tiene de cola, no mirar al que ladra… y el paso cinco…;propuesto
mis-dos-personalidades;Mis dos personalidades;animado;9x16;K1 de HISTORIAS_KIA.md. Cruce de D y J: Kia adentro (ve la correa, corre, se esconde, festeja a los gritos) contra Kia en la vereda (tranquila, elegante, ignora a todos los perros).;propuesto
mis-miedos-de-rottweiler;Mis miedos (siendo rottweiler);animado;16x9,9x16;K2 de HISTORIAS_KIA.md. Kia 'es rottweiler', pero tiene algunas… precauciones: la ola, la puerta de la veterinaria, el collar, el sillón y, el número uno, las valijas (porque pueden significar…;propuesto
mi-anio-en-un-minuto;Mi año en un minuto;animado;9x16;K3 de HISTORIAS_KIA.md. Resumen del año (para publicar a fin de diciembre): la playa, el río, la vacuna, el sillón, la veterinaria, los perros ignorados y, sobre todo, dormir.;propuesto
preguntas-rapidas;Preguntas rápidas;animado;9x16;K4 de HISTORIAS_KIA.md. Ronda de preguntas con respuestas cortitas y secas, una por escena (ritmo de Short).;propuesto
diez-cosas-que-aprendi;Diez cosas que aprendí;animado;16x9,9x16;K5 de HISTORIAS_KIA.md. El video que resume todo el banco de historias en diez lecciones, del puente al botón del vidrio.;propuesto
```


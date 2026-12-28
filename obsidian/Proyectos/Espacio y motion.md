---
estado: terminado
actualizado: 2026-12-28
tags: [video]
---
# Espacio y motion

- Espacio (`universos`): Llévame lejos, Quince mundos, El ojo, Caída y otros.
- Película (`opus`).
- Motion (`motion`): rojo, ámbar, ritmo, día, zoom y cristal.

## Los 15 vídeos (`motion/v15`)

Mezclan el estilo de «ritmo» con el de un TikTok de referencia: luz líquida, paneles de cristal y cámara rápida. Verticales, 1080×1920 a 60 fps, cada uno con versión con música y solo con efectos.

| N.º | Tema |
| --- | --- |
| 01 | Una web desde una frase |
| 02 | Claude Code |
| 03 | Jarvis |
| 04 | Gymshark (no es un anuncio oficial) |
| 05 | Opus 5.6 piensa |
| 06 | Agentes |
| 07 | Artifacts: pides un juego y lo juegas |
| 08 | Conectores |
| 09 | Claude en Chrome |
| 10 | Datos |
| 11 | Mientras duermes |
| 12 | [[Web de Medusa|Medusa]] |
| 13 | Todo esto salió de una conversación |
| 14 | El agujero negro |
| 15 | Skills |
| 22 | Un millón, mil millones y un billón, en segundos |
| 23 | Tu móvil contra el ordenador del Apolo 11 |
| 24 | Mirar al cielo es ver el pasado |
| 25 | Una IA sabe cómo acaba la rima antes de escribirla |
| 26 | Claude diseña en 3D: lo describes y lo imprimes |
| 27 | Deja de pagarle a una agencia de viajes: Claude organiza, tú reservas. Final con EXORION |
| 28 | Gymshark épico (no es un anuncio oficial) |

Los 22 están terminados y entregados (28 de diciembre de 2026). El 28 sustituye al 04.

### Cómo se hace uno

1. La película se escribe en `pel/NN.js`: escenas, tiempos y transiciones.
2. `node rinde.js NN hoja "1,4,8" 3 300` saca una hoja de muestra.
3. `bash monte3.sh "NN"` crea el sonido a partir de los golpes y letras de la imagen, renderiza y une. Para rehacer solo un trozo: `bash monte3.sh "15:0,1"`.

Las escenas 3D de los vídeos 27 y 28 (gimnasio, barra, roca, logo y Japón) salen de `epico.py`. El trazado del logo de Gymshark y el mapa del mundo no están en el repositorio.

Los objetos 3D (mancuerna, cursor, cartucho, reactor y destello) salen de `h3d.py` con Blender.

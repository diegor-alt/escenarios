---
estado: en curso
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
| 01 | Una web desde una frase (sin terminar: cambio de rumbo) |
| 02 | Claude Code (sin terminar: cambio de rumbo) |
| 03 | Jarvis |
| 04 | Gymshark (no es un anuncio oficial) |
| 05 | Opus 5.6 piensa |
| 06 | Agentes (sin terminar: cambio de rumbo) |
| 07 | Artifacts: pides un juego y lo juegas |
| 08 | Conectores (sin terminar: cambio de rumbo) |
| 09 | Claude en Chrome (sin terminar: cambio de rumbo) |
| 10 | Datos |
| 11 | Mientras duermes |
| 12 | [[Web de Medusa|Medusa]] |
| 13 | Todo esto salió de una conversación |
| 14 | El agujero negro |
| 15 | Skills (sin terminar: cambio de rumbo) |

### Cómo se hace uno

1. La película se escribe en `pel/NN.js`: escenas, tiempos y transiciones.
2. `node rinde.js NN hoja "1,4,8" 3 300` saca una hoja de muestra.
3. `bash monte.sh "NN"` crea el sonido a partir de los golpes y letras de la imagen, renderiza y une.

Los objetos 3D (mancuerna, cursor, cartucho, reactor y destello) salen de `h3d.py` con Blender.

# Una ciudad en 3D con IA, en diez peticiones

<img src="img/p10.jpg" alt="Coche rojo en una avenida de noche, con lluvia, neones y el suelo mojado" width="100%">

Parte 2 del coche en 3D. Qué escribirle a la IA, en qué orden, qué se tiene que ver y qué decirle cuando algo sale mal.

**¿Te falta el coche?** Está en la [parte 1](https://github.com/diegor-alt/escenarios/blob/guia-coche/README.md).

## El prompt entero

Cópialo con el botón de la esquina, pégalo en Claude y ve paso a paso.

```text
Quiero que hagamos una escena
3D por pasos, en este orden.
Después de cada paso, abre la
escena, enséñame una captura
y no sigas hasta que se vea
bien. Usa siempre la misma
cámara para poder comparar.
Si tengo un modelo de coche,
te lo paso en GLB. Si no,
dime dónde bajar uno con
licencia libre.

0. BASE. Hazme una escena 3D
con three.js, en vertical
(1080×1920), para el
navegador. Un coche avanza
por una avenida recta con
edificios a los dos lados y
la cámara va detrás. De
momento, los edificios son
cajas grises.

1. GENERACIÓN PROCEDURAL.
Genera los edificios por
código: altura, anchura,
material, ventanas, cornisas
y tejado distintos en cada
uno, a partir de una semilla.
Que ninguno se repita. Añade
aceras, farolas, semáforos y
árboles. Se tiene que ver
esto: miras la calle entera y
no encuentras dos edificios
iguales.

2. DECALS. Pon decals en el
asfalto: líneas pintadas y
gastadas, pasos de cebra,
grietas, parches,
alcantarillas y marcas de
rueda. Que se vea que esa
calle tiene años. Se tiene
que ver esto: la calle parece
usada y las líneas siguen el
carril.

3. SPLINES. Crea un spline
por cada carril y haz que el
tráfico lo siga, cada coche a
su velocidad y sin chocar.
Que los faros y los pilotos
funcionen. Se tiene que ver
esto: los coches van por su
carril y guardan la
distancia.

4. HDRI. Quita el cielo falso
y usa un HDRI de un atardecer
real. Que ilumine la escena
entera y se refleje en la
pintura y en los cristales.
Se tiene que ver esto: la luz
de la calle tiene el mismo
color que el cielo.

5. INTERIOR MAPPING. Usa
interior mapping en las
ventanas: que detrás del
cristal se vea una habitación
con fondo, paredes y muebles,
sin añadir geometría. Unas
encendidas y otras apagadas.
Se tiene que ver esto: al
avanzar, la habitación se
mueve distinto que la
fachada.

6. MATERIALES EMISIVOS. Añade
rótulos de neón y pantallas
con materiales emisivos. Que
la luz que dan se note en la
fachada que tienen al lado.
Se tiene que ver esto: cada
rótulo tiñe de su color la
pared que lo rodea.

7. CLUSTERED LIGHTING. Haz
que sea de noche y que
llueva. Usa clustered
lighting para que cada
farola, cada neón y cada faro
ilumine de verdad el suelo y
los coches, aunque haya
cientos de luces. Se tiene
que ver esto: cada farola
deja su charco de luz en el
suelo mojado.

8. LUZ VOLUMÉTRICA. Añade luz
volumétrica: que se vea el
haz de cada farola en el aire
húmedo, más denso cuanto más
lejos. Se tiene que ver esto:
el aire brilla alrededor de
las luces y el fondo se
pierde.

9. MOTION BLUR. Añade motion
blur según la velocidad de
cada píxel. Lo que pasa cerca
se estira y mi coche, que va
con la cámara, se queda
nítido. Se tiene que ver
esto: los lados se estiran y
tu coche sigue nítido.

10. COLOR GRADING. Termina
con color grading de cine:
sombras frías, luces cálidas,
contraste suave, un poco de
grano y viñeta. Que los
colores no se quemen. Se
tiene que ver esto: parece un
fotograma de película y las
luces conservan su color.

AL TERMINAR. Repasa la imagen
entera y dime las tres cosas
que más delatan que es falso.
Corrígelas.
```

## Lo que necesitas

- **Claude.** Lo más cómodo es Claude Code en el ordenador: crea los archivos, abre la escena y hace capturas para revisarse.
- **Un coche en 3D.** El de la parte 1, o uno de Sketchfab con el filtro de descargables. Nombra al autor si la licencia lo pide.
- **Un cielo HDRI.** En Poly Haven son gratis y se pueden usar en lo que quieras.

## Cómo trabajar

1. Una petición cada vez, en este orden.
2. Pide una captura después de cada paso.
3. No sigas hasta que se vea bien.
4. Si falla, di qué ves, no «está mal».

## Primero, la base

<img src="img/p0.jpg" alt="La base: el coche en una avenida de cajas grises" width="100%">

Que sea fea da igual. Aquí solo importa que el coche avance y que la cámara lo siga.

```text
Hazme una escena 3D con
three.js, en vertical
(1080×1920), para el
navegador. Un coche avanza
por una avenida recta con
edificios a los dos lados y
la cámara va detrás. De
momento, los edificios son
cajas grises.
```

# Las diez peticiones

## 1. Generación procedural

<img src="img/p1.jpg" alt="La ciudad después del paso 1, generación procedural" width="100%">

```text
Genera los edificios por
código: altura, anchura,
material, ventanas, cornisas
y tejado distintos en cada
uno, a partir de una semilla.
Que ninguno se repita. Añade
aceras, farolas, semáforos y
árboles.
```

**Se tiene que ver:** Miras la calle entera y no encuentras dos edificios iguales.

**Si falla, dile:** «Se nota el patrón. Cambia también las cornisas, el ritmo de las ventanas y el tejado, no solo la altura.»

## 2. Decals

<img src="img/p2.jpg" alt="La ciudad después del paso 2, decals" width="100%">

```text
Pon decals en el asfalto:
líneas pintadas y gastadas,
pasos de cebra, grietas,
parches, alcantarillas y
marcas de rueda. Que se vea
que esa calle tiene años.
```

**Se tiene que ver:** La calle parece usada y las líneas siguen el carril.

**Si falla, dile:** «Las pegatinas parpadean. Sepáralas un poco del suelo con polygonOffset.»

## 3. Splines

<img src="img/p3.jpg" alt="La ciudad después del paso 3, splines" width="100%">

```text
Crea un spline por cada
carril y haz que el tráfico
lo siga, cada coche a su
velocidad y sin chocar. Que
los faros y los pilotos
funcionen.
```

**Se tiene que ver:** Los coches van por su carril y guardan la distancia.

**Si falla, dile:** «Los coches se atraviesan. Haz que cada uno frene según la distancia al de delante.»

## 4. HDRI

<img src="img/p4.jpg" alt="La ciudad después del paso 4, hdri" width="100%">

```text
Quita el cielo falso y usa un
HDRI de un atardecer real.
Que ilumine la escena entera
y se refleje en la pintura y
en los cristales.
```

**Se tiene que ver:** La luz de la calle tiene el mismo color que el cielo.

**Si falla, dile:** «El cielo se ve bien, pero no ilumina. Úsalo también como environment de la escena y ajusta la exposición.»

## 5. Interior mapping

<img src="img/p5.jpg" alt="La ciudad después del paso 5, interior mapping" width="100%">

```text
Usa interior mapping en las
ventanas: que detrás del
cristal se vea una habitación
con fondo, paredes y muebles,
sin añadir geometría. Unas
encendidas y otras apagadas.
```

**Se tiene que ver:** Al avanzar, la habitación se mueve distinto que la fachada.

**Si falla, dile:** «Parecen fotos pegadas. Calcula dónde choca la mirada con las paredes de la habitación, en el shader.»

## 6. Materiales emisivos

<img src="img/p6.jpg" alt="La ciudad después del paso 6, materiales emisivos" width="100%">

```text
Añade rótulos de neón y
pantallas con materiales
emisivos. Que la luz que dan
se note en la fachada que
tienen al lado.
```

**Se tiene que ver:** Cada rótulo tiñe de su color la pared que lo rodea.

**Si falla, dile:** «Los neones se ven blancos. Baja la intensidad y deja el blanco solo en el centro del tubo.»

## 7. Clustered lighting

<img src="img/p7.jpg" alt="La ciudad después del paso 7, clustered lighting" width="100%">

```text
Haz que sea de noche y que
llueva. Usa clustered
lighting para que cada
farola, cada neón y cada faro
ilumine de verdad el suelo y
los coches, aunque haya
cientos de luces.
```

**Se tiene que ver:** Cada farola deja su charco de luz en el suelo mojado.

**Si falla, dile:** «Va a tirones. Reparte las luces en una rejilla y que cada píxel calcule solo las de su celda.»

## 8. Luz volumétrica

<img src="img/p8.jpg" alt="La ciudad después del paso 8, luz volumétrica" width="100%">

```text
Añade luz volumétrica: que se
vea el haz de cada farola en
el aire húmedo, más denso
cuanto más lejos.
```

**Se tiene que ver:** El aire brilla alrededor de las luces y el fondo se pierde.

**Si falla, dile:** «La niebla lo tapa todo. Baja la densidad cerca de la cámara y súbela solo a lo lejos.»

## 9. Motion blur

<img src="img/p9.jpg" alt="La ciudad después del paso 9, motion blur" width="100%">

```text
Añade motion blur según la
velocidad de cada píxel. Lo
que pasa cerca se estira y mi
coche, que va con la cámara,
se queda nítido.
```

**Se tiene que ver:** Los lados se estiran y tu coche sigue nítido.

**Si falla, dile:** «Mi coche sale borroso. Resta el movimiento de la cámara y déjalo fuera del desenfoque.»

## 10. Color grading

<img src="img/p10.jpg" alt="La ciudad después del paso 10, color grading" width="100%">

```text
Termina con color grading de
cine: sombras frías, luces
cálidas, contraste suave, un
poco de grano y viñeta. Que
los colores no se quemen.
```

**Se tiene que ver:** Parece un fotograma de película y las luces conservan su color.

**Si falla, dile:** «Las luces se ven blancas. Aplica el tone mapping antes del color y baja la exposición.»

## El último repaso

Repítelo dos o tres veces. Es donde más mejora.

```text
Repasa la imagen entera y
dime las tres cosas que más
delatan que es falso.
Corrígelas.
```

## Para sacarlo en vídeo

```text
Graba la escena a 1080×1920 y
60 imágenes por segundo,
calculando cada fotograma por
separado para que no haya
tirones, y júntalo todo en un
MP4 con ffmpeg.
```

---

Coche adaptado de «2018 Ferrari 488 GT3», de Ddiaz Design (Sketchfab, CC BY 4.0). Cielo, árboles y texturas de Poly Haven. Trabajo de fan, sin relación con Ferrari.

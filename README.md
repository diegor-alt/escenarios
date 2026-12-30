# De un muñeco a un héroe, con ocho peticiones

<img src="img/p8.jpg" alt="ÓNIX, un héroe felino con armadura negra y oro, encendido bajo la lluvia" width="100%">

Qué escribirle a la IA, en qué orden, qué se tiene que ver y qué decirle cuando algo sale mal.

**[Descargar la guía en PDF](https://github.com/diegor-alt/escenarios/raw/guia-heroe/guia-heroe-3d.pdf)**

## El prompt entero

Cópialo con el botón de la esquina, pégalo en Claude y ve paso a paso.

```text
Quiero que hagamos un
personaje 3D por pasos, en
este orden. Después de cada
paso, abre la escena,
enséñame una captura y no
sigas hasta que se vea bien.
Usa siempre la misma cámara
para poder comparar.

0. BASE. Hazme una escena 3D
con three.js, en vertical
(1080×1920), para el
navegador. En el centro, un
personaje de pie visto de
frente, de cuerpo entero. De
momento, un muñeco hecho con
cápsulas sobre un suelo liso
con cuadrícula.

1. MODELADO EN BLENDER.
Modela el personaje en
Blender, con Python. Parte de
un cuerpo humano con
proporciones reales y ponle
encima una armadura por
placas separadas, cada una
con grosor y borde. El casco,
de [felino con orejas
redondas y colmillos], y una
cola articulada. Se tiene que
ver esto: un cuerpo creíble
en arcilla gris y placas que
se distinguen una a una.

2. ESQUELETO Y CAPTURA DE
MOVIMIENTO. Ponle un
esqueleto y anímalo con una
captura de movimiento real de
alguien caminando, de la
biblioteca de Carnegie
Mellon. Que las placas sigan
a su hueso y que los pies no
patinen. Se tiene que ver
esto: camina con peso: mueve
cadera, hombros y brazos, y
el pie se queda quieto al
pisar.

3. NORMAL MAP. Añade el
detalle pequeño con normal
maps, sin sumar polígonos:
escamas en el traje y
grabados en las placas. Se
tiene que ver esto: de cerca
se ven las escamas y la luz
las recorre al moverse.

4. PBR. Usa materiales PBR:
obsidiana negra pulida en las
placas, con manchas de jaguar
grabadas, oro en los bordes,
traje negro de escamas y una
piedra de jade en el pecho.
Ilumínalo con luces de
estudio para que el metal
tenga algo que reflejar. Se
tiene que ver esto: el metal
refleja luces alargadas y
cada material se comporta
distinto.

5. NIEBLA VOLUMÉTRICA. Mételo
en una nave de arcos de
noche, con el techo roto y la
luna detrás. Añade niebla
volumétrica para que los
rayos de luz se vean en el
aire y los arcos los corten.
Se tiene que ver esto: rayos
entrando por el techo y
columnas que se pierden al
fondo.

6. PARTÍCULAS. Añade
partículas: lluvia fina que
se estire al caer y chispas
que floten a su alrededor.
Moja el suelo para que
refleje y haz ondas donde
caen las gotas. Se tiene que
ver esto: la lluvia tiene
profundidad y el personaje se
refleja en el suelo.

7. LUZ DE CONTORNO. Ponle luz
de contorno: una luz azul por
detrás a la izquierda y otra
naranja por detrás a la
derecha. Que solo toquen el
borde de la figura. Se tiene
que ver esto: la silueta se
separa del fondo aunque la
escena sea oscura.

8. EMISIÓN CON BLOOM. Que se
encienda: ojos, piedra del
pecho y canales de la
armadura con material emisivo
verde jade, de los pies a la
cabeza. Añade bloom solo a lo
que emite luz. Que cruce los
antebrazos mientras se carga
y los abra de un zarpazo, con
una onda de luz por el suelo.
Se tiene que ver esto:
primero se encienden los
ojos, luego las líneas y, al
abrir los brazos, la luz
recorre la sala.

AL TERMINAR. Repasa la imagen
entera y dime las tres cosas
que más delatan que es falso.
Corrígelas.
```

## Por qué «hazlo épico» no funciona

Épico no es una instrucción. La IA no sabe si hablas de la armadura, de la luz o de cómo camina. Si pides cada cosa por su nombre, sabe qué hacer.

## Lo que necesitas

- **Claude.** Lo más cómodo es Claude Code en el ordenador: crea los archivos, abre la escena y hace capturas para revisarse.
- **Blender.** Es gratis. Claude lo maneja con Python; tú solo tienes que tenerlo instalado.
- **Un cuerpo y una captura.** MakeHuman da cuerpos humanos libres y la biblioteca de Carnegie Mellon, capturas de movimiento. Comprueba la licencia antes de usar cualquier otra cosa.
- **Un personaje tuyo.** Invéntate el diseño. Con un personaje de cine o de cómic puedes tener problemas al publicarlo.

## Cómo trabajar

1. Una petición cada vez, en este orden.
2. Pide una captura después de cada paso.
3. No sigas hasta que se vea bien.
4. Si falla, di qué ves, no «está mal».

## Primero, la base

<img src="img/p0.jpg" alt="La primera versión: un muñeco de cápsulas" width="100%">

Que sea fea da igual. Aquí solo importa el encuadre.

```text
Hazme una escena 3D con
three.js, en vertical
(1080×1920), para el
navegador. En el centro, un
personaje de pie visto de
frente, de cuerpo entero. De
momento, un muñeco hecho con
cápsulas sobre un suelo liso
con cuadrícula.
```

# Las ocho peticiones

## 1. Modelado en Blender

<img src="img/p1.jpg" alt="La escena después del paso 1, Modelado en Blender" width="100%">

```text
Modela el personaje en
Blender, con Python. Parte de
un cuerpo humano con
proporciones reales y ponle
encima una armadura por
placas separadas, cada una
con grosor y borde. El casco,
de [felino con orejas
redondas y colmillos], y una
cola articulada.
```

**Se tiene que ver:** Un cuerpo creíble en arcilla gris y placas que se distinguen una a una.

**Si falla, dile:** «Las placas parecen pintadas sobre la piel. Sepáralas del cuerpo y dales grosor.»

## 2. Esqueleto y captura de movimiento

<img src="img/p2.jpg" alt="La escena después del paso 2, Esqueleto y captura de movimiento" width="100%">

```text
Ponle un esqueleto y anímalo
con una captura de movimiento
real de alguien caminando, de
la biblioteca de Carnegie
Mellon. Que las placas sigan
a su hueso y que los pies no
patinen.
```

**Se tiene que ver:** Camina con peso: mueve cadera, hombros y brazos, y el pie se queda quieto al pisar.

**Si falla, dile:** «Los pies resbalan. Haz que avance justo lo que mide cada paso.»

## 3. Normal map

<img src="img/p3.jpg" alt="La escena después del paso 3, Normal map" width="100%">

```text
Añade el detalle pequeño con
normal maps, sin sumar
polígonos: escamas en el
traje y grabados en las
placas.
```

**Se tiene que ver:** De cerca se ven las escamas y la luz las recorre al moverse.

**Si falla, dile:** «Las escamas salen estiradas o al revés. Revisa las UV y el sentido del verde del normal map.»

## 4. PBR

<img src="img/p4.jpg" alt="La escena después del paso 4, PBR" width="100%">

```text
Usa materiales PBR: obsidiana
negra pulida en las placas,
con manchas de jaguar
grabadas, oro en los bordes,
traje negro de escamas y una
piedra de jade en el pecho.
Ilumínalo con luces de
estudio para que el metal
tenga algo que reflejar.
```

**Se tiene que ver:** El metal refleja luces alargadas y cada material se comporta distinto.

**Si falla, dile:** «El metal se ve negro o de plástico. Pon metalness a 1, baja la rugosidad y dale un entorno que reflejar.»

## 5. Niebla volumétrica

<img src="img/p5.jpg" alt="La escena después del paso 5, Niebla volumétrica" width="100%">

```text
Mételo en una nave de arcos
de noche, con el techo roto y
la luna detrás. Añade niebla
volumétrica para que los
rayos de luz se vean en el
aire y los arcos los corten.
```

**Se tiene que ver:** Rayos entrando por el techo y columnas que se pierden al fondo.

**Si falla, dile:** «La niebla lo tapa todo. Ponla detrás del personaje y quítala de delante.»

## 6. Partículas

<img src="img/p6.jpg" alt="La escena después del paso 6, Partículas" width="100%">

```text
Añade partículas: lluvia fina
que se estire al caer y
chispas que floten a su
alrededor. Moja el suelo para
que refleje y haz ondas donde
caen las gotas.
```

**Se tiene que ver:** La lluvia tiene profundidad y el personaje se refleja en el suelo.

**Si falla, dile:** «La lluvia parece rayas pegadas a la pantalla. Reparte las gotas en 3D, cerca y lejos.»

## 7. Luz de contorno

<img src="img/p7.jpg" alt="La escena después del paso 7, Luz de contorno" width="100%">

```text
Ponle luz de contorno: una
luz azul por detrás a la
izquierda y otra naranja por
detrás a la derecha. Que solo
toquen el borde de la figura.
```

**Se tiene que ver:** La silueta se separa del fondo aunque la escena sea oscura.

**Si falla, dile:** «Ilumina también el pecho. Lleva las luces más atrás.»

## 8. Emisión con bloom

<img src="img/p8.jpg" alt="La escena después del paso 8, Emisión con bloom" width="100%">

```text
Que se encienda: ojos, piedra
del pecho y canales de la
armadura con material emisivo
verde jade, de los pies a la
cabeza. Añade bloom solo a lo
que emite luz. Que cruce los
antebrazos mientras se carga
y los abra de un zarpazo, con
una onda de luz por el suelo.
```

**Se tiene que ver:** Primero se encienden los ojos, luego las líneas y, al abrir los brazos, la luz recorre la sala.

**Si falla, dile:** «Las líneas se ven blancas. Baja la intensidad y satura el verde.»

## El último repaso

Repítelo dos o tres veces. Es donde más mejora.

```text
Repasa la imagen entera y
dime las tres cosas que más
delatan que es falso.
Corrígelas.
```

## Para hacer otra cosa

```text
Haz lo mismo con [un samurái,
una guerrera romana, un
robot]. Que el diseño sea
original, mantén el orden de
los ocho pasos y cambia lo
que no tenga sentido.
```

---

ÓNIX es un personaje original. Cuerpo base: MakeHuman (CC0). La captura de movimiento usada en este proyecto se obtuvo de mocap.cs.cmu.edu. La base de datos se creó con financiación de NSF EIA-0196217.

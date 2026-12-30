# De un palo gris a Dubái, con ocho peticiones

<img src="img/p8.jpg" alt="La torre y la ciudad de noche, encendidas y reflejadas en el agua" width="100%">

Qué escribirle a la IA, en qué orden, qué se tiene que ver y qué decirle cuando algo sale mal.

**[Descargar la guía en PDF](https://github.com/diegor-alt/escenarios/raw/guia-torre/guia-torre-3d.pdf)**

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

0. BASE. Hazme una escena 3D
con three.js, en vertical
(1080×1920), para el
navegador. En el centro, una
torre muy alta. De momento,
un bloque gris sobre un suelo
liso. La cámara, lejos y
baja, con la torre entera en
el encuadre.

1. PLANTA EN Y. Dale a la
torre su planta de verdad:
tres alas a 120 grados
alrededor de un núcleo, con
forma de Y y las puntas
redondeadas. Enséñamela
primero desde arriba. Se
tiene que ver esto: tres alas
iguales vistas desde arriba,
con el centro bien unido.

2. ESCALONES EN ESPIRAL.
Ponle los escalones: cada ala
se va recortando a distinta
altura, girando en espiral,
hasta que solo queda el
núcleo y la aguja. Altura
total, 828 metros. Se tiene
que ver esto: la torre se
estrecha poco a poco y ningún
lado es igual a otro.

3. INSTANCING. Levanta la
ciudad alrededor usando
instancing: miles de
edificios en muy pocas
órdenes de dibujo. Más altos
cerca de la avenida y más
bajos a lo lejos. Varía el
ancho, la altura y el remate.
Se tiene que ver esto: la
ciudad llega hasta el
horizonte y la escena sigue
yendo fluida.

4. ANIMACIÓN CON EASING. Haz
que todo crezca desde el
suelo: arranca rápido y frena
suave al llegar arriba.
Empieza por el centro y
extiende la ola hacia fuera,
con un pequeño retraso en
cada edificio. Se tiene que
ver esto: la ola sale de la
torre y recorre toda la
ciudad.

5. PBR. Usa materiales PBR:
cristal que refleje el cielo,
acero en los perfiles y
hormigón mate en los
edificios. Añade cielo de
atardecer, nubes y algo de
bruma a lo lejos. Se tiene
que ver esto: el cristal
refleja el cielo y lo lejano
se pierde en la bruma.

6. VENTANAS EMISIVAS. Hazlo
de noche y enciende las
ventanas con material
emisivo, piso a piso, de
abajo arriba. Que no estén
todas encendidas ni sean del
mismo color. Enciende también
las calles. Se tiene que ver
esto: las luces suben por la
torre y cada edificio tiene
un dibujo distinto.

7. REFLEJOS EN EL AGUA. Pon
un lago delante y que refleje
la ciudad entera, con ondas
pequeñas que deformen las
luces. El reflejo tiene que
moverse con la cámara. Se
tiene que ver esto: la torre
se ve dos veces y las luces
tiemblan en el agua.

8. BLOOM. Añade bloom solo a
las luces: ventanas, aguja y
fuegos artificiales. Un halo
suave, sin quemar la imagen.
Se tiene que ver esto:
brillan las luces y el cielo
sigue negro.

AL TERMINAR. Repasa la imagen
entera y dime las tres cosas
que más delatan que es falso.
Corrígelas.
```

## Por qué «hazme una ciudad» no funciona

Eso puede ser cualquier cosa, y la IA elige lo más simple. Si dices qué forma tiene, cuánto mide y qué se tiene que ver, sabe qué hacer.

## Lo que necesitas

- **Claude.** Lo más cómodo es Claude Code en el ordenador: crea los archivos, abre la escena y hace capturas para revisarse.
- **Medidas reales.** Dale la altura y la forma del edificio que quieras. Con datos de verdad, se parece mucho más.
- **Un navegador.** La escena funciona con three.js. Aquí no hace falta bajar ningún modelo: todo se construye con código.

## Cómo trabajar

1. Una petición cada vez, en este orden.
2. Pide una captura después de cada paso.
3. No sigas hasta que se vea bien.
4. Si falla, di qué ves, no «está mal».

## Primero, la base

<img src="img/p0.jpg" alt="La primera versión: un bloque gris" width="100%">

Que sea fea da igual. Aquí solo importa el encuadre.

```text
Hazme una escena 3D con
three.js, en vertical
(1080×1920), para el
navegador. En el centro, una
torre muy alta. De momento,
un bloque gris sobre un suelo
liso. La cámara, lejos y
baja, con la torre entera en
el encuadre.
```

# Las ocho peticiones

## 1. Planta en Y

<img src="img/p1.jpg" alt="La escena después del paso 1, Planta en Y" width="100%">

```text
Dale a la torre su planta de
verdad: tres alas a 120
grados alrededor de un
núcleo, con forma de Y y las
puntas redondeadas.
Enséñamela primero desde
arriba.
```

**Se tiene que ver:** Tres alas iguales vistas desde arriba, con el centro bien unido.

**Si falla, dile:** «Parece una estrella rígida. Redondea las puntas y ensancha cada ala hacia el núcleo.»

## 2. Escalones en espiral

<img src="img/p2.jpg" alt="La escena después del paso 2, Escalones en espiral" width="100%">

```text
Ponle los escalones: cada ala
se va recortando a distinta
altura, girando en espiral,
hasta que solo queda el
núcleo y la aguja. Altura
total, 828 metros.
```

**Se tiene que ver:** La torre se estrecha poco a poco y ningún lado es igual a otro.

**Si falla, dile:** «Los tres lados se recortan a la vez. Haz que se turnen: primero un ala, luego otra, luego la tercera.»

## 3. Instancing

<img src="img/p3.jpg" alt="La escena después del paso 3, Instancing" width="100%">

```text
Levanta la ciudad alrededor
usando instancing: miles de
edificios en muy pocas
órdenes de dibujo. Más altos
cerca de la avenida y más
bajos a lo lejos. Varía el
ancho, la altura y el remate.
```

**Se tiene que ver:** La ciudad llega hasta el horizonte y la escena sigue yendo fluida.

**Si falla, dile:** «Parecen cajas repetidas. Usa cuatro o cinco formas distintas y gira cada edificio un poco.»

## 4. Animación con easing

<img src="img/p4.jpg" alt="La escena después del paso 4, Animación con easing" width="100%">

```text
Haz que todo crezca desde el
suelo: arranca rápido y frena
suave al llegar arriba.
Empieza por el centro y
extiende la ola hacia fuera,
con un pequeño retraso en
cada edificio.
```

**Se tiene que ver:** La ola sale de la torre y recorre toda la ciudad.

**Si falla, dile:** «Crecen todos a la vez. Suma un retraso según la distancia a la torre.»

## 5. PBR

<img src="img/p5.jpg" alt="La escena después del paso 5, PBR" width="100%">

```text
Usa materiales PBR: cristal
que refleje el cielo, acero
en los perfiles y hormigón
mate en los edificios. Añade
cielo de atardecer, nubes y
algo de bruma a lo lejos.
```

**Se tiene que ver:** El cristal refleja el cielo y lo lejano se pierde en la bruma.

**Si falla, dile:** «El cristal se ve de plástico. Bájale la rugosidad y dale un cielo que reflejar.»

## 6. Ventanas emisivas

<img src="img/p6.jpg" alt="La escena después del paso 6, Ventanas emisivas" width="100%">

```text
Hazlo de noche y enciende las
ventanas con material
emisivo, piso a piso, de
abajo arriba. Que no estén
todas encendidas ni sean del
mismo color. Enciende también
las calles.
```

**Se tiene que ver:** Las luces suben por la torre y cada edificio tiene un dibujo distinto.

**Si falla, dile:** «Parece un tablero de cuadros. Apaga un tercio al azar y mezcla luz cálida y fría.»

## 7. Reflejos en el agua

<img src="img/p7.jpg" alt="La escena después del paso 7, Reflejos en el agua" width="100%">

```text
Pon un lago delante y que
refleje la ciudad entera, con
ondas pequeñas que deformen
las luces. El reflejo tiene
que moverse con la cámara.
```

**Se tiene que ver:** La torre se ve dos veces y las luces tiemblan en el agua.

**Si falla, dile:** «Parece un espejo. Añade ondas con un normal map y oscurece el agua.»

## 8. Bloom

<img src="img/p8.jpg" alt="La escena después del paso 8, Bloom" width="100%">

```text
Añade bloom solo a las luces:
ventanas, aguja y fuegos
artificiales. Un halo suave,
sin quemar la imagen.
```

**Se tiene que ver:** Brillan las luces y el cielo sigue negro.

**Si falla, dile:** «Se ve todo lavado. Sube el umbral del bloom.»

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
Haz lo mismo con [la Torre
Eiffel, un estadio, mi
pueblo]. Busca sus medidas
reales, mantén el orden de
los ocho pasos y cambia lo
que no tenga sentido.
```

---

Recreación hecha con código, inspirada en el Burj Khalifa y en Dubái. Los edificios de alrededor no son una copia exacta. Trabajo sin relación con Emaar.

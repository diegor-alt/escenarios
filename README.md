# Un coche en 3D con IA, en diez peticiones

<img src="img/p10.jpg" alt="Coche rojo en 3D bajo la lluvia, con los pilotos encendidos" width="100%">

Qué escribirle a la IA, en qué orden, qué se tiene que ver y qué decirle cuando algo sale mal.

**[Descargar la guía en PDF](https://github.com/diegor-alt/escenarios/raw/guia-coche/guia-coche-3d.pdf)**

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

0. BASE. Hazme una carrera en
3D con three.js, en vertical
(1080×1920), para el
navegador. La cámara va
detrás del coche. De momento,
todo con cajas de colores.

1. BLENDER. Cambia las cajas
por un coche modelado de
verdad en Blender: carrocería
curva, luces, escapes,
difusor y ruedas separadas
para que giren. Expórtalo en
GLB y cárgalo en la escena.
Se tiene que ver esto: curvas
limpias y cuatro ruedas que
giran sobre su propio centro.

2. PBR. Usa materiales PBR.
La pintura, metálica y con
capa de barniz. El carbono,
con su trama. La goma, negra
y mate. Que cada material
refleje la luz a su manera.
Se tiene que ver esto: la
pintura refleja nítido y la
goma no refleja casi nada.

3. NORMAL MAP. Ponle al
asfalto una textura con
normal map, para que se vea
el grano sin añadir
polígonos. Añade marcas de
neumático y juntas. Se tiene
que ver esto: el suelo tiene
grano cuando la luz le da de
lado.

4. INSTANCING. Llena los
lados de árboles y hierba
usando instancing: miles de
copias en una sola orden de
dibujo. Varía el tamaño, el
giro y el tono para que no se
repitan. Se tiene que ver
esto: hay miles de árboles y
la escena sigue yendo fluida.

5. NUBES VOLUMÉTRICAS. Quita
el fondo azul liso. Haz nubes
volumétricas con ruido 3D,
con la luz del sol
atravesándolas, y que se
reflejen en la pintura. Se
tiene que ver esto: las nubes
tienen zonas claras y
oscuras, y se ven en el capó.

6. SHADOW MAP. Añade un
shadow map desde el sol, con
los bordes suaves. El coche
tiene que tocar el suelo:
sombra más oscura justo
debajo. Se tiene que ver
esto: el coche pisa la pista.
Ya no parece que flote.

7. ILUMINACIÓN GLOBAL. Haz
que la luz rebote: el cielo
ilumina de azul las partes en
sombra, y el asfalto devuelve
luz cálida a los bajos del
coche. Oscurece los huecos y
las juntas. Se tiene que ver
esto: las sombras tienen
color y las juntas se marcan.

8. SCREEN SPACE REFLECTIONS.
Haz que llueva y moja la
pista. Usa screen space
reflections para que el
asfalto refleje el coche, los
árboles y las luces. Que haya
charcos y zonas menos
mojadas. Se tiene que ver
esto: los pilotos y los
árboles se ven en el suelo.

9. PARTÍCULAS. Añade
partículas: el agua que
levantan las ruedas de cada
coche, la lluvia y las gotas.
Que el coche de delante me
tape la vista cuando voy
pegado a él. Se tiene que ver
esto: cada coche deja una
nube de agua detrás.

10. BLOOM. Añade bloom solo a
lo que brilla de verdad: los
pilotos y la luz de lluvia.
Que se note un halo suave,
sin quemar la imagen. Se
tiene que ver esto: solo
brillan las luces.

AL TERMINAR. Repasa la imagen
entera y dime las tres cosas
que más delatan que es falso.
Corrígelas.
```

## Lo que necesitas

- **Claude.** Lo más cómodo es Claude Code en el ordenador: crea los archivos, abre la escena y hace capturas para revisarse.
- **Un coche en 3D.** Búscalo en Sketchfab con el filtro de descargables. Mira la licencia y nombra al autor si la licencia lo pide.
- **Blender.** Es gratis. Claude puede manejarlo por ti para preparar el modelo y exportarlo.

## Cómo trabajar

1. Una petición cada vez, en este orden.
2. Pide una captura después de cada paso.
3. No sigas hasta que se vea bien.
4. Si falla, di qué ves, no «está mal».

## Primero, la base

<img src="img/p0.jpg" alt="La primera versión: un coche hecho con cajas" width="100%">

Que sea fea da igual. Aquí solo importa que el coche avance y que la cámara lo siga.

```text
Hazme una carrera en 3D con
three.js, en vertical
(1080×1920), para el
navegador. La cámara va
detrás del coche. De momento,
todo con cajas de colores.
```

# Las diez peticiones

## 1. Blender

<img src="img/p1.jpg" alt="El coche después del paso 1, Blender" width="100%">

```text
Cambia las cajas por un coche
modelado de verdad en
Blender: carrocería curva,
luces, escapes, difusor y
ruedas separadas para que
giren. Expórtalo en GLB y
cárgalo en la escena.
```

**Se tiene que ver:** Curvas limpias y cuatro ruedas que giran sobre su propio centro.

**Si falla, dile:** «Las ruedas giran torcidas. Pon el eje de giro de cada rueda en su centro.»

## 2. PBR

<img src="img/p2.jpg" alt="El coche después del paso 2, PBR" width="100%">

```text
Usa materiales PBR. La
pintura, metálica y con capa
de barniz. El carbono, con su
trama. La goma, negra y mate.
Que cada material refleje la
luz a su manera.
```

**Se tiene que ver:** La pintura refleja nítido y la goma no refleja casi nada.

**Si falla, dile:** «El metal se ve negro. Ponle un mapa de entorno para que tenga algo que reflejar.»

## 3. Normal map

<img src="img/p3.jpg" alt="El coche después del paso 3, Normal map" width="100%">

```text
Ponle al asfalto una textura
con normal map, para que se
vea el grano sin añadir
polígonos. Añade marcas de
neumático y juntas.
```

**Se tiene que ver:** El suelo tiene grano cuando la luz le da de lado.

**Si falla, dile:** «El grano se repite como un azulejo. Mezcla dos tamaños distintos y gira uno.»

## 4. Instancing

<img src="img/p4.jpg" alt="El coche después del paso 4, Instancing" width="100%">

```text
Llena los lados de árboles y
hierba usando instancing:
miles de copias en una sola
orden de dibujo. Varía el
tamaño, el giro y el tono
para que no se repitan.
```

**Se tiene que ver:** Hay miles de árboles y la escena sigue yendo fluida.

**Si falla, dile:** «Va a tirones. Usa InstancedMesh y pon árboles más simples a lo lejos.»

## 5. Nubes volumétricas

<img src="img/p5.jpg" alt="El coche después del paso 5, Nubes volumétricas" width="100%">

```text
Quita el fondo azul liso. Haz
nubes volumétricas con ruido
3D, con la luz del sol
atravesándolas, y que se
reflejen en la pintura.
```

**Se tiene que ver:** Las nubes tienen zonas claras y oscuras, y se ven en el capó.

**Si falla, dile:** «Va muy lento. Calcula las nubes a la mitad de resolución y luego amplíalas.»

## 6. Shadow map

<img src="img/p6.jpg" alt="El coche después del paso 6, Shadow map" width="100%">

```text
Añade un shadow map desde el
sol, con los bordes suaves.
El coche tiene que tocar el
suelo: sombra más oscura
justo debajo.
```

**Se tiene que ver:** El coche pisa la pista. Ya no parece que flote.

**Si falla, dile:** «La sombra tiene rayas. Ajusta el bias y ciñe la cámara de sombra al coche.»

## 7. Iluminación global

<img src="img/p7.jpg" alt="El coche después del paso 7, Iluminación global" width="100%">

```text
Haz que la luz rebote: el
cielo ilumina de azul las
partes en sombra, y el
asfalto devuelve luz cálida a
los bajos del coche. Oscurece
los huecos y las juntas.
```

**Se tiene que ver:** Las sombras tienen color y las juntas se marcan.

**Si falla, dile:** «Ha quedado todo gris. Baja la luz ambiente y sube la diferencia entre sol y sombra.»

## 8. Screen space reflections

<img src="img/p8.jpg" alt="El coche después del paso 8, Screen space reflections" width="100%">

```text
Haz que llueva y moja la
pista. Usa screen space
reflections para que el
asfalto refleje el coche, los
árboles y las luces. Que haya
charcos y zonas menos
mojadas.
```

**Se tiene que ver:** Los pilotos y los árboles se ven en el suelo.

**Si falla, dile:** «El reflejo se corta al borde de la pantalla. Mézclalo ahí con el reflejo del cielo.»

## 9. Partículas

<img src="img/p9.jpg" alt="El coche después del paso 9, Partículas" width="100%">

```text
Añade partículas: el agua que
levantan las ruedas de cada
coche, la lluvia y las gotas.
Que el coche de delante me
tape la vista cuando voy
pegado a él.
```

**Se tiene que ver:** Cada coche deja una nube de agua detrás.

**Si falla, dile:** «Parecen bolas. Hazlas más transparentes, con textura de humo y estiradas hacia atrás.»

## 10. Bloom

<img src="img/p10.jpg" alt="El coche después del paso 10, Bloom" width="100%">

```text
Añade bloom solo a lo que
brilla de verdad: los pilotos
y la luz de lluvia. Que se
note un halo suave, sin
quemar la imagen.
```

**Se tiene que ver:** Solo brillan las luces.

**Si falla, dile:** «Brilla todo el coche. Sube el umbral del bloom.»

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

Coche adaptado de «2018 Ferrari 488 GT3», de Ddiaz Design (Sketchfab, CC BY 4.0). Árboles y suelo de Poly Haven. Trabajo de fan, sin relación con Ferrari.

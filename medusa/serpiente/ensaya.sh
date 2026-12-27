#!/bin/bash
# monta una copia con exactamente lo que tendrá la web en línea y la recorre: si faltara un archivo, saldría un 404
W=/home/user/medusa/web; P=/tmp/claude-0/s/805329790446/scratchpad/pub; mkdir -p $P/img $P/tipos
cd $W || exit 1
cp index.html estilo.css app.js viaje.js heroe.js serpiente.js caminos.js revelado.js medida.js tienda.js pieza.js three.module.min.js $P/
cp img/m_{alicante,macael,marfil,marquina,serpentina}.jpg img/{viva,piedra,mapa,flujo,taller-1,taller-2,taller-3,taller-4}.webp $P/img/
for o in esteno euriale egida perseo; do for k in alicante macael marfil marquina serpentina; do cp img/$o-$k.webp $P/img/; done; done
cp img/{bano-v,bano-h,nogal,caja,serp-cn,serp-bn,serp-cd,serp-bd}.jpg img/serp.json $P/img/
cp tipos/{Cinzel,Marcellus,HankenGrotesk}.woff2 $P/tipos/
sed 's#__dirname#"'$P'"#' $W/pag.js > /home/user/medusa/serpiente/pag_ensayo.js
du -sh $P; find $P -type f | wc -l

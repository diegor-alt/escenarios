# reúne los vídeos finales numerados con su portada y los textos en un zip sin recomprimir
E=/home/user/entrega; V=/home/user/coches/videos; mkdir -p $E
ln -f $V/coche-pulido.mp4 $E/1-coche-pulido.mp4; ln -f $V/con-voz/que-es-esto.mp4 $E/2-que-es-esto.mp4; ln -f $V/con-voz/la-gota.mp4 $E/3-la-gota.mp4; ln -f $V/con-voz/pisa-y-no-sueltes.mp4 $E/4-pisa-y-no-sueltes.mp4; ln -f $V/pelicula-coches.mp4 $E/5-pelicula-de-coches.mp4
[ -f "$1" ] && ln -f "$1" $E/6-la-pasion.mp4
i=1; for n in 1-coche 2-que-es-esto 3-la-gota 4-pisa-y-no-sueltes 5-la-pelicula 6-la-pasion; do [ -f $V/portadas/$n.jpg ] && cp $V/portadas/$n.jpg $E/$i-portada.jpg; i=$((i+1)); done
cp $V/textos-tiktok.txt $E/textos-para-publicar.txt
ls -la $E; du -sm $E

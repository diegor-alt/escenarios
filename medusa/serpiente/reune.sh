#!/bin/bash
# copia el código y la web de Medusa al repositorio; sin vídeos, fotos ajenas, paquetes ni cachés
O=/home/user; R=$O/escenarios; cd $O || exit 1
find calma coches gimnasio jesus medusa montes motion opus universos \
  \( -name node_modules -o -name __pycache__ -o -name '.git' \) -prune -o -type f \
  \( -name '*.py' -o -name '*.js' -o -name '*.cjs' -o -name '*.html' -o -name '*.css' -o -name '*.sh' -o -name '*.glsl' -o -name '*.cpp' -o -name '*.md' -o -name '*.json' -o -name '*.woff2' -o -name '*.ttf' -o -name '*.txt' \) -print0 \
  | xargs -0 cp --parents -t $R
cp --parents $(find medusa/web/img medusa/panel -type f \( -name '*.jpg' -o -name '*.webp' -o -name '*.png' \)) $R
cp --parents entrega/textos-para-publicar.txt $R
du -sh --exclude=.git $R; find $R -type f -not -path '*/.git/*' | wc -l
find $R -type f -size +1M -not -path '*/.git/*' -printf '%k KB %p\n'

#!/bin/bash
# revisa que los módulos se puedan leer
cd /home/user/medusa/web; for f in "$@"; do node --input-type=module --check < $f.js 2>&1 | sed -n 2,6p | cut -c1-300; done

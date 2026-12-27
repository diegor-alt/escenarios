# cambios de texto exactos en la web: barrido, madera, pared apaisada, producto y pago a dos mitades
W = '/home/user/medusa/web/'


def edit(p, L):
    s = open(W + p).read()
    for a, b in L:
        assert s.count(a) == 1, (p, s.count(a), a[:90])
        s = s.replace(a, b)
    open(W + p, 'w').write(s)
    print(p, 'ok')


edit('viaje.js', [
    ("uBar*1.92-.31-(p.x*uSan", "uBar*(uSan+1.52)-.31-(p.x*uSan"),
    ("return c*(1.-f*.35)+uGlo*(f*f*f*.17+f*.035);}", "return c*(1.-f*.42)+uGlo*vec3(.62,.86,.80)*(f*f*f*f*.13+f*.022);}"),
    ("ma=mix(vec3(dot(ma,vec3(.3,.55,.15))),ma,.72)*vec3(.62,.78,.88);", "ma=mix(vec3(dot(ma,vec3(.3,.55,.15))),ma,.92)*.86;"),
    # la pared apaisada: el sol a la izquierda y el olivo detrás del grifo; más allá, sombra
    ("const al=ver?1.12*1216/772:2.9*768/1344,an=ver?1.12:2.9;", "const an=ver?1.12:2.42,al=an*(ver?1216/772:690/1344);"),
    ("muro.position.set(ver?.27:.35,-RB+al/2-al*.085,-.66);", "muro.position.set(ver?.27:-.25,-RB+al/2-(ver?al*.085:.004),-.66);F.uPaK.value.set(ver?1:.80,ver?-9:-1.42);"),
    ("uLod:{value:0},uNog:", "uLod:{value:0},uPaK:{value:new THREE.Vector2(1,-9)},uNog:"),
    ("const DEC='uniform vec3 uTin,uAmb,uSolC,uPila;", "const DEC='uniform vec2 uPaK;uniform vec3 uTin,uAmb,uSolC,uPila;"),
    ("b=pa*uTin*mix(.40,1.,ao)*mix(.62,1.,so);", "b=pa*uTin*mix(.40,1.,ao)*mix(.62,1.,so)*uPaK.x*mix(.10,1.,smoothstep(uPaK.y-.10,uPaK.y+.30,vWp.x));"),
    ("[9.55,c2.x,.125,c2.z,-.40,.36,1.66,25,.35],[FIN,c2.x,.125,c2.z,-.40,.36,1.66,25,.35]]", "[9.55,c2.x+.015,.192,c2.z,-.40,.36,1.92,25,.35],[FIN,c2.x+.015,.192,c2.z,-.40,.36,1.92,25,.35]]"),
])
edit('app.js', [("S.lat = S.W < S.H ? 0 : .15;", "S.lat = S.W < S.H ? 0 : .16;")])
edit('index.html', [
    ("  <div class=\"velo\" data-cierra></div>\n", "  <div class=\"velo\" data-cierra></div>\n  <div class=\"lamina\" aria-hidden=\"true\"><img src=\"img/caja.jpg\" alt=\"\" width=\"896\" height=\"1216\" loading=\"lazy\" decoding=\"async\"></div>\n"),
])
edit('tienda.js', [
    ("paso = p; $$('[data-paso]', cajon)", "paso = p; cajon.classList.toggle('compra', p !== 'bolsa'); $$('[data-paso]', cajon)"),
])
edit('estilo.css', [
    (".abre .hoja{transform:none}\n", """.abre .hoja{transform:none}
/* al pagar, la mitad de la pantalla es la caja en la que viaja */
.lamina{position:absolute;inset:0 0 auto 0;height:40%;overflow:hidden;background:#0d2119;clip-path:inset(100% 0 0 0);visibility:hidden;transition:clip-path .7s cubic-bezier(.2,.8,.2,1),visibility 0s .7s}
.lamina img{width:100%;height:100%;object-fit:cover;object-position:50% 27%;display:block;transform:scale(1.08);transition:transform 1.4s cubic-bezier(.2,.8,.2,1)}
.abre.compra .lamina{clip-path:inset(0);visibility:visible;transition-delay:0s}.abre.compra .lamina img{transform:none}
.compra .hoja{max-height:68%;height:68%}
"""),
    (".titulo h2{font-size:58px}.hoja{inset:0 0 0 auto;width:460px;max-height:none;border-radius:0;transform:translateX(102%)}}", ".titulo h2{font-size:58px}.hoja,.compra .hoja{inset:0 0 0 auto;width:460px;height:auto;max-height:none;border-radius:0;transform:translateX(102%)}.hoja{transition:transform .5s cubic-bezier(.2,.85,.2,1),width .6s cubic-bezier(.2,.8,.2,1)}.compra .hoja{width:max(460px,44vw);padding:7vh max(44px,6vw) 40px}.abre .hoja{transform:none}.lamina{inset:0 max(460px,44vw) 0 0;height:auto;clip-path:inset(0 0 0 100%)}.lamina img{object-position:50% 30%}}"),
])

# monta.py: une los fotogramas y el sonido.  uso: monta.py salida.mp4 [crf]
import sys,subprocess as sp; sys.path.insert(0,'/home/user/gimnasio/m')
from rodar import ORD,cuadros,CU
o=sys.argv[1]; crf=sys.argv[2] if len(sys.argv)>2 else '16'
L=['%s/%s/%04d.jpg'%(CU,s,i) for m,s in ORD for i in range(cuadros(m,s))]; print(len(L),'cuadros',len(L)/30,'s',flush=True)
p=sp.Popen(['ffmpeg','-y','-hide_banner','-loglevel','error','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-i',CU+'/son.wav','-vf','scale=in_color_matrix=bt601:in_range=full:out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p','-c:v','libx264','-preset','slow','-crf',crf,'-profile:v','high','-maxrate','30M','-bufsize','45M','-x264-params','aq-mode=3:keyint=60','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv','-c:a','aac','-b:a','256k','-movflags','+faststart','-shortest',o],stdin=sp.PIPE)
for f in L: p.stdin.write(open(f,'rb').read())
p.stdin.close(); p.wait(); print('fin',p.returncode)

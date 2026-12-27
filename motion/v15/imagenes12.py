import cv2,numpy as np
W='/home/user/medusa/web/img/';D='/home/user/motion/v15/img/'; m=cv2.imread(W+'mapa.webp',-1)[...,2]
for n in('viva','piedra'):
    im=cv2.imread(W+n+'.webp'); a=cv2.resize(m,(im.shape[1],im.shape[0]),interpolation=cv2.INTER_CUBIC); cv2.imwrite(D+n+'-a.webp',np.dstack([im,a]),[cv2.IMWRITE_WEBP_QUALITY,92])

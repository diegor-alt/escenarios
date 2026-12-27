import cv2,numpy as np,sys
R=[]
for o in sys.argv[1].split(','):
    L=[]
    for i in(0,8,16):
        im=cv2.imread(f'/home/user/motion/v15/seq/{o}/p{i:03d}.png',-1)
        if im is None: im=np.zeros((420,420,4),np.uint8)
        a=im[...,3:]/255.; L.append((im[...,:3]*a+np.array([20,16,14])*(1-a)).astype(np.uint8))
    R.append(np.vstack(L))
cv2.imwrite('/tmp/claude-0/s/805329790446/scratchpad/v15/h3d.jpg',np.hstack(R))

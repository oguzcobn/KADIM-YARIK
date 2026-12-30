import cv2,numpy as np,subprocess as sp,os,sys
from multiprocessing import Pool
from PIL import Image
D='/home/claude/kadim-yarik/public/assets/char-videos/';O='/tmp/y/o/'
A7='attila barut baskin boru deagle demonlord firtina frostpriestess golem katran nuve oguzhan shinobi tabutkemal tulga wallace yunus'.split();A10='alaz carmina human valkyrie zemheri'.split()
def roi(W):s=W/1920;return [int(round(v*s)) for v in(1680,840,1800,960)]
def ornek(f,W):
    x0,y0,x1,y1=roi(W);r=sp.run(['ffmpeg','-v','error','-i',D+f+'.mp4','-vf',f'fps=3,crop={x1-x0}:{y1-y0}:{x0}:{y0}','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout;return np.frombuffer(r,'u1').reshape(-1,y1-y0,x1-x0,3)
def alfa(L,W):
    P=np.concatenate([ornek(f,W) for f in L]);n=P.shape[1];yy,xx=np.mgrid[0:n,0:n];c=(n-1)/2;R=n*40/120
    m=((np.abs(xx-c)/R)**.62+(np.abs(yy-c)/R)**.62<1.12).astype('u1');m=cv2.dilate(m,np.ones((3,3)));num=0;den=0
    for a in P:
        k=a[m==0].std()
        if k>45:continue
        b=cv2.GaussianBlur(cv2.inpaint(a,m*255,5,cv2.INPAINT_TELEA),(0,0),2).astype('f4');w=1/(1+k);num=num+w*((a.astype('f4')-b)*(255-b)).mean(2);den=den+w*((255-b)**2).mean(2)
    a=np.clip(num/den,0,1);a=(a+a[:,::-1]+a[::-1]+a[::-1,::-1])/4 if W==1920 or 1 else a;a[m==0]=0;return a
def coz(R,a):
    r=R.astype('f4');o=(r-255*a[...,None])/(1-a[...,None]);return o.clip(0,255)
def is_(t):
    f,W,a=t;H=W*9//16;x0,y0,x1,y1=roi(W);d=sp.Popen(['ffmpeg','-v','error','-i',D+f+'.mp4','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=sp.PIPE)
    e=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','24','-i','-','-i',D+f+'.mp4','-map','0:v','-map','1:a?','-c:v','libx264','-preset','veryfast','-crf','17' if W==1920 else '16','-maxrate','12M' if W==1920 else '8M','-bufsize','24M','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',O+f+'.mp4'],stdin=sp.PIPE,stderr=sp.DEVNULL)
    n=0;kn=cv2.morphologyEx((a>.04).astype('u1'),cv2.MORPH_GRADIENT,np.ones((3,3)))*255
    while True:
        b=d.stdout.read(W*H*3)
        if len(b)<W*H*3:break
        F=np.frombuffer(b,'u1').reshape(H,W,3).copy();q=coz(F[y0:y1,x0:x1],a).astype('u1');F[y0:y1,x0:x1]=cv2.inpaint(q,kn,2,cv2.INPAINT_TELEA);e.stdin.write(F.tobytes());n+=1
    e.stdin.close();e.wait();return f,n,os.path.getsize(D+f+'.mp4')//1024,os.path.getsize(O+f+'.mp4')//1024
if __name__=='__main__':
    a7,a10=alfa(A7,1280),alfa(A10,1920);print(a7.max(),a10.max());np.save(O+'a7',a7);np.save(O+'a10',a10)
    with Pool(2) as p:
        for r in p.imap_unordered(is_,[(f,1280,a7) for f in A7]+[(f,1920,a10) for f in A10]):print(r,flush=True)

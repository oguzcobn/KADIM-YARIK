# Videonun sağ altındaki Gemini yıldızını siler.  python3 kaynak/araclar/yildiz_sil.py <video.mp4> <kahraman id> [poster saniyesi]
import sys,subprocess as sp,numpy as np,cv2,json
from PIL import Image
from ortak import PUBLIC,CIKTI
V,ID=sys.argv[1:3];SN=sys.argv[3] if len(sys.argv)>3 else '7.9';O=f'{PUBLIC}/assets/char-videos/{ID}.mp4'
q=json.loads(sp.run(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=width,height,r_frame_rate','-of','json',V],capture_output=True).stdout)['streams'][0];W,H=q['width'],q['height'];assert W*9==H*16,'16:9 video bekleniyor'
k=W/1920;x0,y0,x1,y1=[int(round(v*k)) for v in(1680,840,1800,960)];n=y1-y0
T=np.frombuffer(sp.run(['ffmpeg','-v','error','-i',V,'-vf',f'crop={n}:{n}:{x0}:{y0}','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout,'u1').reshape(-1,n,n,3)
yy,xx=np.mgrid[0:n,0:n];c=(n-1)/2;R=n/3;m=cv2.dilate(((np.abs(xx-c)/R)**.62+(np.abs(yy-c)/R)**.62<1.12).astype('u1'),np.ones((3,3)));nu=de=0
for a in T:
    if a[m==0].std()>45:continue
    b=cv2.GaussianBlur(cv2.inpaint(a,m*255,5,cv2.INPAINT_TELEA),(0,0),2).astype('f4');w=1/(1+a[m==0].std());nu=nu+w*((a.astype('f4')-b)*(255-b)).mean(2);de=de+w*((255-b)**2).mean(2)
A=np.clip(nu/de,0,1);A=(A+A[:,::-1]+A[::-1]+A[::-1,::-1])/4;A[m==0]=0;print('yıldız saydamlığı',round(float(A.max()),3),'(0.2-0.5 arası beklenir; 0.1 altıysa yıldız başka yerde)')
kn=cv2.morphologyEx((A>.04).astype('u1'),cv2.MORPH_GRADIENT,np.ones((3,3)))*255
d=sp.Popen(['ffmpeg','-v','error','-i',V,'-f','rawvideo','-pix_fmt','bgr24','-'],stdout=sp.PIPE);e=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',q['r_frame_rate'],'-i','-','-i',V,'-map','0:v','-map','1:a?','-c:v','libx264','-preset','veryfast','-crf','17','-maxrate','10M','-bufsize','20M','-pix_fmt','yuv420p','-c:a','copy','-movflags','+faststart',O],stdin=sp.PIPE)
while len(b:=d.stdout.read(W*H*3))==W*H*3:
    F=np.frombuffer(b,'u1').reshape(H,W,3).copy();r=F[y0:y1,x0:x1].astype('f4');F[y0:y1,x0:x1]=cv2.inpaint(((r-255*A[...,None])/(1-A[...,None])).clip(0,255).astype('u1'),kn,2,cv2.INPAINT_TELEA);e.stdin.write(F.tobytes())
e.stdin.close();e.wait();P=f'{CIKTI}/poster.png';sp.run(['ffmpeg','-y','-v','error','-ss',SN,'-i',O,'-frames:v','1',P]);Image.open(P).convert('RGB').resize((1920,1080),Image.LANCZOS).save(O[:-3]+'webp',quality=84,method=6)
sp.run(['ffmpeg','-y','-v','error','-i',O,'-vf','crop=iw*0.16:ih*0.24:iw*0.84:ih*0.76,fps=1.2,scale=400:-1,tile=4x3','-frames:v','1',f'{CIKTI}/yildiz_{ID}.jpg']);print('Yazıldı',O,'ve posteri. Bak:',f'{CIKTI}/yildiz_{ID}.jpg')

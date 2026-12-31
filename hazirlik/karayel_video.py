import sys;sys.path.insert(0,'/home/claude/kadim-yarik/hazirlik')
import yildiz_sil as Y,numpy as np,cv2,subprocess as sp,os,shutil
V='/mnt/user-data/uploads/1029eeb5-gemini_generated_video_b2336a6d.mp4';Y.D='/tmp/y/i/';Y.O='/tmp/y/o/';os.makedirs(Y.D,exist_ok=True);shutil.copy(V,Y.D+'karayel.mp4')
x0,y0,x1,y1=Y.roi(1280);r=sp.run(['ffmpeg','-v','error','-i',V,'-vf',f'crop={x1-x0}:{y1-y0}:{x0}:{y0}','-f','rawvideo','-pix_fmt','bgr24','-'],capture_output=True).stdout
T=np.frombuffer(r,'u1').reshape(-1,y1-y0,x1-x0,3);Y.ornek=lambda f,W:T;a=Y.alfa(['karayel'],1280);print('alfa',a.max(),a.shape);np.save('/tmp/y/o/a_kar',a);print(Y.is_(('karayel',1280,a)))

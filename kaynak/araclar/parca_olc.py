# Yeşil zeminli levhalardaki parçaları bulur, numaralar, kutularını yazar.  python3 kaynak/araclar/parca_olc.py <zip klasörü>
import sys,glob,os,numpy as np,cv2
from ortak import CIKTI
for f in sorted(glob.glob(sys.argv[1]+'/**/*',recursive=True)):
    if not f.lower().endswith(('.jpg','.jpeg','.png','.webp')):continue
    a=cv2.imread(f);b,g,r=[a[...,i].astype(int) for i in range(3)];yes=(g-np.maximum(r,b))>60;ad=os.path.basename(f)
    if yes.mean()<.15:print(ad,a.shape[1::-1],'yeşil zemin yok (tam boy resim)');cv2.imwrite(f'{CIKTI}/olc_{ad}.jpg',cv2.resize(a,None,fx=.4,fy=.4));continue
    m=cv2.dilate((~yes).astype('u1'),np.ones((25,25)));n,lab,st,_=cv2.connectedComponentsWithStats(m);L=sorted([tuple(int(v) for v in s[:4]) for s in st[1:] if s[4]>9000],key=lambda q:(q[1]//500,q[0]))
    print(ad,a.shape[1::-1])
    for i,(x,y,w,h) in enumerate(L):print(f'   {i+1}: kutu=({x+12},{y+12},{w-24},{h-24})');cv2.rectangle(a,(x,y),(x+w,y+h),(255,0,255),5);cv2.putText(a,str(i+1),(x+8,y+70),0,2.4,(0,0,255),7)
    for x in range(0,a.shape[1],200):cv2.putText(a,str(x),(x,22),0,.8,(0,0,0),2);cv2.line(a,(x,0),(x,12),(0,0,0),2)
    for y in range(200,a.shape[0],200):cv2.putText(a,str(y),(2,y),0,.8,(0,0,0),2)
    cv2.imwrite(f'{CIKTI}/olc_{ad}.jpg',cv2.resize(a,None,fx=.6,fy=.6))
print('Numaralı resimler:',CIKTI)

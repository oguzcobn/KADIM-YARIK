# KARAYEL kesicisi: yeni kahraman için bunu örnek al. Çalıştır: python3 kaynak/kahramanlar/<id>/kes.py <açılmış zip klasörü>
import sys,os;B=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,B+'/../../araclar')
import kes as _K
from kes import *
ZIP=sys.argv[1]
D=ZIP+'/0%d_%s.jpg';GV=yesil(D%(2,'govde_parcalari'));KB=yesil(D%(3,'uzuvlar'));F4=yesil(D%(4,'saldiri_efektleri'));I5=yesil(D%(5,'ikinci_faz_parcalari'));F6=yesil(D%(6,'kiyamet_efektleri'));P={}
ku=kutu
P['nupper']=kes(KB,ku((112,176,392,712)),(426,258),(222,796),14.5,18.5);P['f_nupper']=koyu(P['nupper'])
P['nfore']=kes(KB,ku((532,448,320,808)),(663,532),(730,1140),14.2,16.5);P['acik']=kes(KB,ku((916,440,348,948)),(1049,526),(1125,1155),14.2,17.1)
P['thigh']=kes(KB,ku((1320,152,388,964)),(1544,289),(1465,1018),13.8,17);P['shin']=kes(KB,ku((1780,452,320,860)),(1970,553),(1921,1231),13.4,16.2);P['foot']=kes(KB,ku((2176,984,440,388)),(2289,1049),None,14.6)
P['chest']=kes(GV,ku((1404,120,576,552)),(1708,470),None,11.2,10.6);P['abdomen']=koyu(kes(GV,[(1560,480),(1880,480),(1880,680),(1560,680)],(1708,600),None,11.6),.8)
P['kalca']=kes(GV,ku((2128,220,496,408)),(2353,300),None,11);P['core']=koyu(kes(GV,ku((2160,220,430,250)),(2353,320),None,12),.6)
P['etek']=kes(GV,ku((180,920,320,476)),(334,945),None,12,11);P['on']=P['etek'].copy()
P['weapon']=kes(I5,[(1488,330),(1500,220),(1740,220),(1800,380),(2640,340),(2644,540),(1488,540)],(2067,441),(2600,441),5.7,5.7,yon='sag')
def kafa(x,y):return [(x-200,y-500),(x+230,y-500),(x+230,y-60),(x+80,y-40),(x+66,y+10),(x-62,y+14),(x-74,y-50),(x-200,y-80)]
P['head']=kes(GV,kafa(334,578),(334,560),None,11.4);P['h_kiz']=kes(GV,kafa(1006,578),(1006,560),None,11.4);P['h_aci']=kes(GV,kafa(2374,1330),(2374,1312),None,11.4)
P['h_guc']=kes(I5,ku((112,108,556,680)),(400,640),None,13.6)
P['atki']=kes(I5,[(1190,960),(1290,850),(1900,846),(1900,1500),(1500,1440),(1190,1230)],(1200,1090),(1700,1130),8.6,8.2,yon='sag')
P['kusak']=kes(GV,[(1400,980),(1760,980),(1760,1120),(1560,1332),(1400,1332)],(1736,1062),(1420,1180),9.4,8.6,yon='sag')
for k in('nfore','acik','thigh','shin','foot'):P['f_'+k]=koyu(P[k])
paketle(P,B,'karayel')
_K.buyuk_tuval()
k=lambda T,b,j,s,e=None,**w:kes(T,ku(b),j,e,s/2,None,**w)
F={'kes':k(F4,(100,100,772,616),(455,405),6),'girdap':k(F4,(960,128,796,568),(1368,395),6),'mizrak':k(F4,(1836,196,816,416),(2300,410),6.4),'halka':k(F4,(52,908,852,532),(480,1216),5.6),'patla':k(F4,(984,820,772,648),(1362,1149),6),'sutun':k(F4,(1896,792,676,692),(2250,1444),5.2),
'dalga':k(F6,(76,100,784,624),(471,684),5),'hortum':k(F6,(1020,80,688,656),(1359,700),5),'x':k(F6,(1904,80,700,648),(2265,410),6),'daire':k(F6,(96,824,740,652),(462,1262),5),'infilak':k(F6,(948,820,808,664),(1362,1155),5.4),'amblem':k(I5,(1992,844,596,576),(2290,1130),6)}
for o in F.values():o[...,1]=np.minimum(o[...,1],np.maximum(o[...,0],o[...,2])*.99)
paketle(F,B,'karayel_fx','atlas_fx.json',88)
# portre (kart, 420x420) ve mini (seçim listesi, 330x222): kutu = (x0,y0,x1,y1)
webp_yaz(ZIP+'/01_tam_boy.jpg',B+'/portre.webp',(215,95,655,535))
if not os.path.exists(B+'/mini.webp'):webp_yaz(ZIP+'/01_tam_boy.jpg',B+'/mini.webp',(190,110,680,440),(330,222),84)

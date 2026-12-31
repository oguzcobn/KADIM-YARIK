# Derlenmiş oyunu BABA. sitesi deposuna taşır, sürüm numaralarını artırır. YAYINLAMAZ.  python3 kaynak/araclar/babaya_kopyala.py <baba deposu> <kahraman/boss id> ...
import sys,re,os,shutil
from ortak import PUBLIC
B=sys.argv[1].rstrip('/');G=B+'/games/kadim-yarik'
s=open(PUBLIC+'/kadim-yarik.html',encoding='utf8').read().replace('src="/_lib/','src="../_lib/');open(G+'/index.html','w',encoding='utf8').write(s)
for i in sys.argv[2:]:
    for f in(f'hd/{i}.webp',f'hd/{i}_fx.webp',f'char-videos/{i}.mp4',f'char-videos/{i}.webp'):
        if os.path.exists(f'{PUBLIC}/assets/{f}'):shutil.copy(f'{PUBLIC}/assets/{f}',f'{G}/assets/{f}');print('kopyalandı',f)
def art(f,k):
    t=open(f,encoding='utf8').read();n=re.subn(k,lambda m:m[1]+str(int(m[2])+1),t);assert n[1],(f,k);open(f,'w',encoding='utf8').write(n[0]);print(f[len(B)+1:],re.search(k,n[0])[0])
art(B+'/js/games.js',r'(kadim-yarik/index\.html\?v=)(\d+)');art(B+'/index.html',r'(js/games\.js\?v=)(\d+)');art(B+'/sw.js',r'(baba-v)(\d+)')
n=len(re.findall(r"scene: '",s));print('Kahraman sayısı değiştiyse js/games.js ve js/oyunlar.js içindeki "NN kahraman / NN heroes" yazılarını da güncelle.')

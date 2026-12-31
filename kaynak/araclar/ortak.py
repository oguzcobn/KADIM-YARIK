# Araçların ortak ayarları: yollar, yerel sunucu, tarayıcı
import os,threading,http.server,functools
KAYNAK=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));DEPO=os.path.dirname(KAYNAK);PUBLIC=DEPO+'/public';CIKTI=DEPO+'/build/kontrol';os.makedirs(CIKTI,exist_ok=True)
class _S(http.server.SimpleHTTPRequestHandler):
    def log_message(self,*a):pass
    def handle(self):
        try:super().handle()
        except ConnectionError:pass
def sunucu(kok=PUBLIC):
    s=http.server.ThreadingHTTPServer(('127.0.0.1',0),functools.partial(_S,directory=kok));threading.Thread(target=s.serve_forever,daemon=True).start();return f'http://127.0.0.1:{s.server_port}'
def ac(p,w=1280,h=720,yol='/kadim-yarik.html',**k):
    b=p.chromium.launch();er=[];g=b.new_page(viewport={'width':w,'height':h},**k);g.on('pageerror',lambda e:er.append(str(e)[:300]+' | '+str(getattr(e,'stack',''))[:300]));g.goto(sunucu()+yol);g.wait_for_timeout(2000);return b,g,er

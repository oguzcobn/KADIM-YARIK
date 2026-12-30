import numpy as np,gzip,json,re,os
D='mpfb2/src/mpfb/data/'
def yukle():
    V=[];UV=[];G={};g=None
    for l in open(D+'3dobjs/base.obj'):
        if l[:2]=='v ':V.append([float(x) for x in l.split()[1:4]])
        elif l[:3]=='vt ':UV.append([float(x) for x in l.split()[1:3]])
        elif l[:2]=='g ':g=l[2:].strip();G.setdefault(g,[])
        elif l[:2]=='f ':G[g].append([tuple(int(q) for q in t.split('/')[:2]) for t in l.split()[1:]])
    return np.array(V),np.array(UV),G
def hedef(V,ad,w):
    p=D+'targets/'+ad+'.target.gz'
    if not os.path.exists(p):print('YOK',ad);return
    for l in gzip.open(p,'rt'):
        t=l.split()
        if len(t)==4 and t[0][0]!='#':V[int(t[0])]+=w*np.array([float(x) for x in t[1:]])
def rot(P,o,ax,a):
    ax=np.array(ax,float);ax/=np.linalg.norm(ax);q=P-o;c,s=np.cos(a),np.sin(a)
    return o+q*c+np.cross(ax,q)*s+np.outer(q@ax,ax)*(1-c)
def kur(kol=0.62,dirsek=0.12):
    V,UV,G=yukle()
    y,o=.62,.38
    hedef(V,'macrodetails/caucasian-male-young',y);hedef(V,'macrodetails/caucasian-male-old',o)
    for k,m in(('maxmuscle',.45),('averagemuscle',.55)):
        hedef(V,f'macrodetails/universal-male-young-{k}-averageweight',m*y);hedef(V,f'macrodetails/universal-male-old-{k}-averageweight',m*o)
        hedef(V,f'macrodetails/height/male-young-{k}-averageweight-maxheight',m*y*.45);hedef(V,f'macrodetails/height/male-old-{k}-averageweight-maxheight',m*o*.45)
        hedef(V,f'macrodetails/proportions/male-young-{k}-averageweight-idealproportions',m*y*.8);hedef(V,f'macrodetails/proportions/male-old-{k}-averageweight-idealproportions',m*o*.8)
    for a,w in(('head/head-rectangular',.5),('nose/nose-hump-incr',.45),('nose/nose-scale-vert-incr',.25),('chin/chin-prominent-incr',.3),('chin/chin-width-incr',.3),('cheek/l-cheek-bones-incr',.6),('cheek/r-cheek-bones-incr',.6),('cheek/l-cheek-volume-decr',.6),('cheek/r-cheek-volume-decr',.6),('eyebrows/eyebrows-trans-down',.12),('forehead/forehead-nubian-decr',.0)):hedef(V,a,w)
    W=json.load(open(D+'rigs/standard/weights.default.json'))['weights']
    def jo(n):
        i=sorted({a for f in G['joint-'+n] for a,_ in f});return V[[k-1 for k in i]].mean(0)
    for s,sg in(('l',1),('r',-1)):
        S='.L' if s=='l' else '.R'
        kolb=[b for b in W if b.endswith(S) and re.match(r'(upperarm|lowerarm|wrist|finger|metacarpal)',b)];alt=[b for b in kolb if not b.startswith('upperarm')]
        for bs,j,ac,ax in((kolb,s+'-shoulder',kol,(0,0,-sg)),(alt,s+'-elbow',dirsek,(-1,0,0))):
            w=np.zeros(len(V))
            for b in bs:
                for v,x in W[b]:w[v]+=x
            w=np.clip(w,0,1)[:,None];V=V*(1-w)+rot(V,jo(j),ax,ac)*w
    J={n[6:]:jo(n[6:]) for n in G if n.startswith('joint-')}
    c=lambda P:np.stack([P[...,0],-P[...,2],P[...,1]],-1)/10
    V=c(V);z0=V[[a-1 for f in G['body'] for a,_ in f],2].min();V[:,2]-=z0;J={k:c(v)-np.array([0,0,z0]) for k,v in J.items()}
    return V,UV,G,J

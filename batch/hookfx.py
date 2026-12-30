"""Picture side of the opening styles, used by bake.py."""
import numpy as np,cv2
G={}
def setup(g):
    G.update(g); H=G['S'].HOOK; E=G['E']; W,K=G['W'],G['K']; G['lay']=[]; G['HK']=H
    if H.get('style')=='behind':
        from PIL import Image,ImageDraw,ImageFont
        for txt,col,anc in H['words']:
            m=Image.new('L',(1080,400),0); f=ImageFont.truetype(G['WORK']+'/poppins800.ttf',200); d=ImageDraw.Draw(m); b=d.textbbox((0,0),txt,font=f); d.text((-b[0]+10,-b[1]+10),txt,font=f,fill=255)
            z=np.array(m)[8:b[3]-b[1]+12,8:b[2]-b[0]+12] if b[2]-b[0]<1060 else None
            if z is None: big=Image.new('L',(b[2]-b[0]+24,b[3]-b[1]+24),0); ImageDraw.Draw(big).text((-b[0]+12,-b[1]+12),txt,font=f,fill=255); z=np.array(big)
            z=cv2.resize(z,(int(1010*K),int(H['size']*K)),interpolation=cv2.INTER_AREA).astype(np.float32)/255
            a=np.zeros((G['H'],W),np.float32); y,x=int(H['y']*K),int(35*K); a[y:y+z.shape[0],x:x+z.shape[1]]=z
            G['lay'].append((hw(*anc) if anc else 0,a[...,None],np.array(col,np.float32)))
    if H.get('style')=='split':
        G['tops']=[(hw(*a) if a else 0,f,ss,ty) for f,a,ss,ty in H['tops']]; G['rd']={}
def hw(x,n=0): return [k for k in G['E']['hwords'] if G['norm'](k['w'])==x][n]['s']
def hook_cover():
    H=G['HK']
    if H.get('style')!='rush': return []
    return [(round((hw(*a) if a else 0)*30),round(hw(*b)*30),f,ss) for f,a,b,ss in H['cuts']]
def behind(f):
    t=f/30; o=G['wall']
    for i,(s,a,c) in enumerate(G['lay']):
        if t>=s and (i+1==len(G['lay']) or t<G['lay'][i+1][0]): k=min(1,(t-s)/.14+.25)*.94; o=o*(1-a*k)+c*a*k
    return o
def look(o,f):
    s=G['HK'].get('style'); W,H,K=G['W'],G['H'],G['K']
    if s=='monitor':
        if 'vig' not in G: y,x=np.mgrid[0:H,0:W]; G['vig']=np.clip(1.12-.62*(((x/W-.5)/.62)**2+((y/H-.42)/.72)**2),.5,1)[...,None]
        g=o@np.array([.3,.59,.11]); g=(np.clip((g-128)*1.12+118,0,255))[...,None]; o=np.repeat(g,3,2)*G['vig']
    if s=='split':
        t=f/30; i=max(j for j,x in enumerate(G['tops']) if t>=x[0]); st,lib,ss,ty=G['tops'][i]; h1=int(768*K)
        if G['rd'].get('i')!=i: G['rd']=dict(i=i,g=G['reader'](f"{G['LIB']}/{lib}.mp4",ss+t-st,300,G['crop']))
        top=next(G['rd']['g']); y0=int((H-h1)*ty); y1=int(G['HK'].get('py',330)*K)
        n=np.empty_like(o); n[:h1]=top[y0:y0+h1]; n[h1:]=o[y1:y1+H-h1]; n[h1-int(5*K):h1+int(5*K)]=255; o=n
    if s=='scan':      # lights out between "tapi" and "belah", one soft spotlight wandering over the body
        t=f/30; a,b=hw('tapi'),hw('belah'); p=min(1,max(0,(t-a)/.35)) if t<b else 0
        if p>0:
            if 'yx' not in G: G['yx']=np.mgrid[0:H,0:W].astype(np.float32)
            y,x=G['yx']; cx=W*(.5+.13*np.sin((t-a)*2.1)); cy=H*(.52+.1*np.cos((t-a)*1.7)); q=((x-cx)/(W*.36))**2+((y-cy)/(H*.2))**2; m=.2+.8*np.exp(-q*.9)
            o=o*(1-p+p*m[...,None]*np.array([.86,.97,1.08]))
    return np.clip(o,0,255).astype(np.uint8)

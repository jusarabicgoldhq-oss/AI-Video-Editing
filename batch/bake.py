#!/usr/bin/env python3
"""bake.py <slug> <part> <parts> [final] - base picture: hook footage, talent cut out onto the video's own clinical set, full-screen inserts.
Default is the quick 540x960 preview cut-out; 'final' is 1080x1920 with the better matting model."""
import json,subprocess as sp,sys,os,importlib,numpy as np,cv2,onnxruntime as ort
from common import *
slug,part,parts=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); FIN='final' in sys.argv; cv2.setNumThreads(1)
S=importlib.import_module('specs.'+slug); D=f'{WORK}/{slug}/'; E=json.load(open(D+'edl.json')); t=Time(E)
W,H=(1080,1920) if FIN else (540,960); K=W/1080; MW,MH=(720,1280) if FIN else (360,640); DS=.4 if FIN else .75
o=ort.SessionOptions(); o.intra_op_num_threads=1; o.inter_op_num_threads=1
net=ort.InferenceSession(os.environ['RVM50' if FIN and not os.environ.get('FAST') else 'RVM'],o,providers=['CPUExecutionProvider'])
VF=f"zscale=pin=bt2020:p=bt709:tin=bt709:t=bt709:min=2020_ncl:m=bt709:rin=tv:r=tv,scale={W}:{H},fps=30"
wall=cv2.GaussianBlur(cv2.resize(cv2.imread(f'{R}/{slug}/assets/set.jpg')[:,:,::-1],(W,H),interpolation=cv2.INTER_CUBIC),(0,0),2*K+.01).astype(np.float32)
# table: S.DESK = edge points (x,y) in 1080x1920; S.KEEP_TABLE keeps the real (already white) table
xs=np.arange(W); ey=np.interp(xs/K,[p[0] for p in S.DESK],[p[1] for p in S.DESK])*K; yy=np.arange(H)[:,None]
tm=np.clip((yy-ey[None])/(1.6*K)+.5,0,1).astype(np.float32); dep=np.clip((yy-ey[None])/(H-ey[None]),0,1)
tab=np.stack([246-16*dep,248-14*dep,249-12*dep],-1).astype(np.float32); tab[(yy-ey[None]>=0)&(yy-ey[None]<6*K)]=255
def reader(src,ss,n,vf):
    p=sp.Popen(['ffmpeg','-v','error','-threads','1','-ss',f'{ss:.4f}','-i',src,'-map','0:v:0','-vf',vf,'-frames:v',str(n),'-pix_fmt','rgb24','-f','rawvideo','-'],stdout=sp.PIPE); last=None
    for _ in range(n):
        b=p.stdout.read(W*H*3)
        if len(b)==W*H*3: last=np.frombuffer(b,np.uint8).reshape(H,W,3)
        yield last
    p.stdout.close(); p.wait()
def solid(a):
    # small see-through holes fully inside the body (lips, clip-on mic) are always closed; real gaps beside the arms lie outside this middle zone
    q=cv2.resize(a,(270,480),interpolation=cv2.INTER_AREA); n,lb,st,ce=cv2.connectedComponentsWithStats((q<.96).astype(np.uint8),connectivity=4); m=np.zeros_like(q)
    for i in range(1,n):
        if st[i,4]<1500 and 62<ce[i][0]<208 and 95<ce[i][1]<345 and st[i,0]>20 and st[i,0]+st[i,2]<250: m[lb==i]=1
    if not m.any(): return a
    return np.maximum(a,np.clip(cv2.resize(cv2.GaussianBlur(cv2.dilate(m,np.ones((5,5),np.uint8)),(0,0),.8),(W,H),interpolation=cv2.INTER_LINEAR)*1.3,0,1))
def talent(src,n,f0=None):
    k=-1
    r=[np.zeros((1,1,1,1),np.float32)]*4; first=True
    for im in reader(D+'in.mov',src,n,VF):
        lo=cv2.resize(im,(MW,MH),interpolation=cv2.INTER_AREA).astype(np.float32); x=lo.transpose(2,0,1)[None]/255
        for _ in range(8 if first else 1): fg,a,*r=net.run([],{'src':x,**{f'r{i+1}i':r[i] for i in range(4)},'downsample_ratio':np.array([DS],np.float32)})
        first=False; a=a[0,0]; k+=1; wl=wall if f0 is None else behind(f0+k)
        if FIN: a=np.clip(cv2.resize(a,(W,H),interpolation=cv2.INTER_CUBIC),0,1); f=np.clip(im+cv2.resize(fg[0].transpose(1,2,0)*255-lo,(W,H)),0,255)   # model's clean edge colour on full-resolution detail
        else: a=cv2.resize(a,(W,H),interpolation=cv2.INTER_LINEAR); f=im.astype(np.float32)
        a=np.clip((a-.1)/.82,0,1)
        if not getattr(S,'KEEP_TABLE',False): a=a*(1-tm)+np.clip((a-.5)/.35,0,1)*tm   # over the table only hands and sleeves count: faint patches (hand shadows, fresh cuts) would look like smoke
        # leftover red chair between arm and body. Only in videos whose room has one (S.RED_CHAIR), and only its deep red
        # (red > 2.5x the other channels): lips and shaded fingers reach about 2.3x and must stay solid.
        if getattr(S,'RED_CHAIR',True):
            z=int(.45*H); c=f[z:]; rd=np.clip((c[...,0]-c[...,1:].max(-1)*2.5-8)/18,0,1); rd=cv2.morphologyEx(rd,cv2.MORPH_OPEN,np.ones((int(9*K),)*2,np.uint8))
            a[z:]*=1-cv2.GaussianBlur(cv2.dilate(rd,np.ones((5,5),np.uint8)),(0,0),1.2*K)
        # blue chair and carpet showing past the sleeves at the far left and right (never the middle: the mic has a blue ring)
        z=int(.5*H); c=f[z:]; bl=np.clip((c[...,2]-c[...,0]*1.35-14)/14,0,1); bl[:,int(.2*W):int(.74*W)]=0
        if bl.any(): a[z:]*=1-cv2.GaussianBlur(cv2.dilate(cv2.morphologyEx(bl,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)),np.ones((int(9*K)|1,)*2,np.uint8)),(0,0),1.5*K)
        a=solid(a)
        if not FIN:   # quick despill: outline takes a little of the wall tone
            ed=(a*(1-a)*4)[...,None]; f=f*(1-.35*ed)+wall*.35*ed
        q=cv2.resize(a,(W//4,H//4)); sh=cv2.resize(cv2.GaussianBlur(q,(0,0),13*K),(W,H)); cs=cv2.resize(np.roll(cv2.GaussianBlur(q,(0,0),7*K),int(7*K),0),(W,H))
        bg=wl*(1-.13*sh[...,None])
        if getattr(S,'KEEP_TABLE',False): tb=np.clip(im.astype(np.float32)*1.04+4,0,255); al=np.maximum(a*(1-tm),0)[...,None]; o=f*al+bg*(1-al); o=o*(1-tm[...,None])+tb*tm[...,None]
        else: bg=bg*(1-tm[...,None])+(tab*(1-.32*cs[...,None]))*tm[...,None]; o=f*a[...,None]+bg*(1-a[...,None])
        yield np.clip(o,0,255).astype(np.uint8) if f0 is None else look(np.clip(o,0,255),f0+k)
crop=f'fps=30,scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H}'
def hook(n):
    for k,f in enumerate(reader(need(f"{LIB}/{S.HOOK['foot']}.mp4"),S.HOOK.get('ss',0),n,crop)):
        p=np.clip((k/30-.45)/.4,0,1); p=p*p*(3-2*p)
        if p>0:
            q=cv2.GaussianBlur(cv2.resize(f,(270,480),interpolation=cv2.INTER_AREA).astype(np.float32),(0,0),.3+9*p); g=cv2.resize(q,(W,H),interpolation=cv2.INTER_CUBIC); g=g+(255-g)*.45*p; m=min(1,p*4); f=np.clip(f*(1-m)+g*m,0,255).astype(np.uint8)
        yield f
def need(f):   # an insert may still be downloading
    import time
    for _ in range(900):
        if os.path.exists(f) and time.time()-os.path.getmtime(f)>4: return f
        time.sleep(2)
    raise SystemExit('missing '+f)
from hookfx import *
setup(globals())
# plan: segments of output frames
seg=([('htal',c['f'],c['n'],c['src']) for c in E['hcuts']] or [('hook',0,E['hook'],0)])+[('tal',c['f'],c['n'],c['src']) for c in E['cuts']]
cover=hook_cover()
for x in S.ITEMS:
    if x[0]=='foot': a,b=round(t(x[2])*30),round(t(x[3])*30); cover.append((a,b,x[1],x[4] if len(x)>4 else 0)); assert b>a,x
    if x[0] in ('list','stat','grid','vs'): a,b=round(t(x[1])*30)+5,round(t(x[2])*30)-1; cover.append((a,b,None,0)); assert b>a,x
cover.sort()
for a,b in zip(cover,cover[1:]): assert a[1]<=b[0]+6,('overlap',a,b)
out=[]
for k,f,n,src in seg:
    cur=f
    for a,b,_,_ in cover:
        a,b=max(a,cur),min(b,f+n)
        if b<=a: continue
        if a>cur: out.append((k,cur,a-cur,src+(cur-f)/30))
        cur=b
    if cur<f+n: out.append((k,cur,f+n-cur,src+(cur-f)/30))
out+=[('foot' if s else 'set',a,b-a,ss,s) for a,b,s,ss in cover]; out.sort(key=lambda x:x[1])
if 'hook' in sys.argv: out=[x for x in out if x[1]<E['hook']]   # only the opening, to reuse an earlier body
# split work evenly by talent frames
tot=sum(x[2] for x in out if x[0] in ('tal','htal')); acc=0; mine=[]
for x in out:
    p=min(parts-1,int(acc/tot*parts)); 
    if x[0] in ('tal','htal'): acc+=x[2]
    if p==part: mine.append(x)
enc=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','14' if FIN else '20','-g','15','-threads','1','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',f'{D}p{part}.mp4'],stdin=sp.PIPE)
n=0
for x in mine:
    g=hook(x[2]) if x[0]=='hook' else talent(x[3],x[2]) if x[0]=='tal' else talent(x[3],x[2],x[1]) if x[0]=='htal' else reader(need(f'{LIB}/{x[4]}.mp4'),x[3],x[2],crop) if x[0]=='foot' else (wall.astype(np.uint8) for _ in range(x[2]))
    for f in g: enc.stdin.write(f.tobytes()); n+=1
enc.stdin.close(); enc.wait(); print(slug,part,n,'frames',flush=True)

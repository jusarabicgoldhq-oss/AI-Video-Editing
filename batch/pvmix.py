#!/usr/bin/env python3
"""pvmix.py <slug> [final] - 720x1280 preview (or the 1080x1920 master): base video + captured graphics + voice and SFX -> renders/<slug>.mp4"""
import json,re,subprocess as sp,sys,numpy as np,cv2
from common import *
slug=sys.argv[1]; FIN='final' in sys.argv; D=f'{WORK}/{slug}/'; OV='ovf' if FIN else 'ov'; P=json.load(open(D+OV+'/plan.json')); N=P['N']; ch=P['ch']; W,H=(1080,1920) if FIN else (720,1280); cv2.setNumThreads(1)
rd=lambda f:np.frombuffer(sp.run(['ffmpeg','-v','error','-i',f,'-ac','2','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32).reshape(-1,2)
mix=np.zeros((N*1600,2),np.float32); v=rd(f'{R}/{slug}/assets/voice.m4a')[:len(mix)]; mix[:len(v)]=v; C={}
for f,s,d,vol in re.findall(r'src="assets/sfx/(\w+)\.mp3" data-start="([\d.]+)" data-duration="([\d.]+)" data-volume="([\d.]+)"',open(f'{R}/{slug}/index.html').read()):
    if f not in C: C[f]=rd(f'{R}/{slug}/assets/sfx/{f}.mp3')
    i=int(float(s)*48000); x=C[f][:int(float(d)*48000)][:len(mix)-i]; mix[i:i+len(x)]+=x*float(vol)
np.clip(mix,-.98,.98).tofile(D+'mix.f32')
# colour grade (grade.cube, made by grade.py) on the talent and set only; stock inserts and the black-and-white opening keep their own colours
import importlib; Sp=importlib.import_module('specs.'+slug); E=json.load(open(D+'edl.json')); t=Time(E); no=[(round(t(x[2])*30),round(t(x[3])*30)-1) for x in Sp.ITEMS if x[0]=='foot']
if Sp.HOOK.get('style')=='monitor': no.append((0,E['hook']-1))
GR=f",lut3d={R}/grade.cube:enable='not("+'+'.join(f'between(n,{a},{b})' for a,b in no+[(-2,-1)])+")'"
r=sp.Popen(['ffmpeg','-v','error','-i',f'{R}/{slug}/assets/base.mp4','-vf',f'scale={W}:{H},format=gbrp{GR}','-pix_fmt','bgr24','-f','rawvideo','-'],stdout=sp.PIPE)
o=sp.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-f','f32le','-ar','48000','-ac','2','-i',D+'mix.f32','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','faster' if FIN else 'veryfast','-crf','18' if FIN else '23','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','256k' if FIN else '128k','-movflags','+faststart','-shortest',f'{R}/renders/{"final/" if FIN else ""}{slug}.mp4'],stdin=sp.PIPE)
S=set(ch); last=None
for f in range(N):
    b=r.stdout.read(W*H*3)
    if len(b)==W*H*3: last=np.frombuffer(b,np.uint8).reshape(H,W,3)
    im=last; k=P['cam'][f]
    if k>1.0005: im=cv2.warpAffine(im,np.float32([[k,0,W*.5*(1-k)],[0,k,H*.4*(1-k)]]),(W,H))
    if f in S:
        g=cv2.imread(f'{D}{OV}/{f}.png',cv2.IMREAD_UNCHANGED); g=g if g.shape[2]==4 else np.dstack([g,np.full(g.shape[:2],255,np.uint8)]); a=g[...,3]; ys=np.where(a.any(1))[0]
        if len(ys): y0,y1=ys[0],ys[-1]+1; al=a[y0:y1,:,None].astype(np.uint16); pre=g[y0:y1,:,:3].astype(np.uint16)*al; box=(y0,y1,pre,255-al)
        else: box=None
    if box is not None: y0,y1,pre,ia=box; im=im.copy(); im[y0:y1]=((pre+im[y0:y1]*ia)//255).astype(np.uint8)
    o.stdin.write(im.tobytes())
o.stdin.close(); o.wait(); r.terminate(); print(slug,'preview',N)

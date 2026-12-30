#!/usr/bin/env python3
"""build.py <slug> - writes <slug>/index.html: title hook, pills, cards, captions and SFX over the baked base video."""
import json,re,html,sys,importlib,os
from common import *
slug=sys.argv[1]; PV='final' not in sys.argv; S=importlib.import_module('specs.'+slug); E=json.load(open(f'{WORK}/{slug}/edl.json')); W=E['words']; END=E['total']; t=Time(E)
body=[];js=[];sfx=[];A=body.append;J=js.append
DUR=dict(whoosh=.75,ting=.85,boom=1.4,click=.2,correct=.84,wrong=.76,camera=.25,metallic_riser=1.7,met_rising=1.07,fastcut=2.53)
def snd(f,s,v=.4): sfx.append((f,max(0,round(s,3)),v))
def clip(id,s,en,cls,inner,z,style=''):
    assert en-s>.25 or cls=='cap',('too short',id,s,en,inner[:80])
    A(f'<div id="{id}" class="clip {cls}" data-start="{s:.3f}" data-duration="{en-s:.3f}" style="z-index:{z};{style}">{inner}</div>')
def pop(sel,s,frm='scale:.4,opacity:0',to='scale:1,opacity:1',d=.38): J(f'tl.fromTo("{sel}",{{{frm}}},{{{to},duration:{d},ease:"back.out(1.6)"}},{s:.3f});')
def out(sel,en): J(f'tl.to("{sel}",{{opacity:0,duration:.18,ease:"power1.in"}},{en-.18:.3f});')
def scene(id,s,en,inner):
    clip(id,s,en,'full setbg',f'<div class="dim"></div>{inner}',12); J(f'tl.fromTo("#{id}",{{opacity:0}},{{opacity:1,duration:.15,ease:"none"}},{s:.3f});'); snd('whoosh',s-.12,.2)
# hook: big question lines, each on its spoken word
H=S.HOOK; h=E['hook']/FPS; ls=H['lines']  # (class, html, seconds into the voice-over)
clip('hook',H['at']+ls[0][2],h,'hook','<div class="htxt">'+''.join(f'<div class="{c}" id="h{i}">{x}</div>' for i,(c,x,_) in enumerate(ls))+'</div>',30)
for i,(c,x,k) in enumerate(ls): J(f'tl.fromTo("#h{i}",{{scale:1.35,opacity:0}},{{scale:1,opacity:1,duration:.28,ease:"power4.out"}},{H["at"]+k:.3f});')
k=H['at']+ls[-1][2]; snd('whoosh',.38,.4); snd('metallic_riser',max(0,k-1.7),.4); snd('boom',k,.36); snd('ting',h-.7,.28)
hold=[]   # full-screen moments (no camera push underneath)
SRC={}
for i,x in enumerate(S.ITEMS):
    id=f'i{i}'; k=x[0]
    if k=='foot':
        a,b=t(x[2]),t(x[3]); hold.append((a,b)); snd('whoosh',a-.12,.22); clip(id,a,b,'full','<div class="shade"></div>',10)
    elif k=='pill':      # ('pill',text,a,b[,num])
        a,b=t(x[2]),t(x[3]); n=f'<i>{x[4]}</i>' if len(x)>4 else ''
        clip(id,a,b,'pillrow',f'<span class="pill" id="{id}-p">{n}{x[1]}</span>',30); pop(f'#{id}-p',a,'y:-30,opacity:0','y:0,opacity:1'); out(f'#{id}-p',b); snd('click',a,.45)
    elif k=='name':      # ('name',a,b)
        a,b=t(x[1]),t(x[2]); clip(id,a,b,'lower','<div class="lt" id="%s-c"><b>Uncle Doni</b><span>Dietitian · Komuniti Sihat DICCI</span></div>'%id,30); pop(f'#{id}-c',a,'x:-80,opacity:0','x:0,opacity:1'); out(f'#{id}-c',b); snd('ting',a,.28)
    elif k=='side':      # ('side',small,strong,tone,a,b[,'l']) card beside the face
        a,b=t(x[4]),t(x[5]); clip(id,a,b,'side'+(' l' if len(x)>6 else ''),f'<div class="bp {x[3]}" id="{id}-c"><small>{x[1]}</small><strong style="font-size:{min(64,int(470/max(4,len(x[2]))))}px">{x[2]}</strong></div>',30); pop(f'#{id}-c',a); out(f'#{id}-c',b); snd(dict(ok='correct',bad='wrong').get(x[3],'ting'),a,.34)
    elif k=='list':      # ('list',a,b,title,[(tag,text,anchor,tone)])
        a,b=t(x[1]),t(x[2]); hold.append((a,b)); rows=x[4]
        scene(id,a,b,f'<div class="ptitle">{x[3]}</div><div class="rows">'+''.join(f'<div class="row {r[3] if len(r)>3 else ""}" id="{id}r{j}"><i>{r[0]}</i><span>{r[1]}</span></div>' for j,r in enumerate(rows))+'</div>')
        for j,r in enumerate(rows): s=max(a+.1,t(r[2])); pop(f'#{id}r{j}',s,'x:-90,opacity:0','x:0,opacity:1'); snd({'ok':'correct','bad':'wrong'}.get(r[3] if len(r)>3 else '','ting'),s,.3)
    elif k=='grid':      # ('grid',a,b,title,[(img,label,anchor)]) img in assets/img
        a,b=t(x[1]),t(x[2]); hold.append((a,b))
        scene(id,a,b,f'<div class="ptitle">{x[3]}</div><div class="grid">'+''.join(f'<div class="card" id="{id}k{j}"><img src="assets/img/{r[0]}.jpg"><span>{r[1]}</span></div>' for j,r in enumerate(x[4]))+'</div>')
        for j,r in enumerate(x[4]): s=max(a+.1,t(r[2])); pop(f'#{id}k{j}',s,'scale:.3,opacity:0'); snd('ting',s,.32)
    elif k=='stat':      # ('stat',a,b,title,big,tag,tone,anchor_big,anchor_tag)
        a,b=t(x[1]),t(x[2]); hold.append((a,b)); s1,s2=max(a+.1,t(x[7])),max(a+.2,t(x[8]))
        scene(id,a,b,f'<div class="panel" id="{id}-p"><div class="pt">{x[3]}</div><div class="big" id="{id}-b" style="font-size:{min(170,int(1500/max(6,len(re.sub("<.*?>","",x[4])))))}px">{x[4]}</div><div class="tag {x[6]}" id="{id}-t">{x[5]}</div></div>')
        pop(f'#{id}-p',a,'y:60,opacity:0','y:0,opacity:1'); pop(f'#{id}-b',s1); pop(f'#{id}-t',s2); snd('ting',s1,.32); snd({'ok':'correct','bad':'wrong'}.get(x[6],'click'),s2,.34)
    elif k=='vs':        # ('vs',a,b,title,(headL,toneL,[lines],anchor),(headR,...))
        a,b=t(x[1]),t(x[2]); hold.append((a,b))
        scene(id,a,b,f'<div class="ptitle">{x[3]}</div><div class="vs">'+''.join(f'<div class="col {c[1]}" id="{id}c{j}"><b>{c[0]}</b>'+''.join(f'<span>{l}</span>' for l in c[2])+'</div>' for j,c in enumerate(x[4:6]))+'</div>')
        for j,c in enumerate(x[4:6]): s=max(a+.1,t(c[3])); pop(f'#{id}c{j}',s,'y:80,opacity:0','y:0,opacity:1'); snd('ting',s,.32)
    elif k=='snd': snd(x[1],t(x[2]),x[3])
    else: raise SystemExit(x)
# gentle push-ins hide the jump cuts; still under full-screen moments
for i,c in enumerate(E['cuts']):
    a,b=(1.0,1.025) if i%2==0 else (1.06,1.085); s=c['f']/FPS; e=s+c['n']/FPS; cur=s; f=lambda x:a+(b-a)*(x-s)/(e-s)
    ev=[(max(s,p),min(e,q)) for p,q in sorted(hold) if q>s and p<e]
    for p,q in ev:
        if p-cur>.05: J(f'tl.fromTo("#cam",{{scale:{f(cur):.4f}}},{{scale:{f(p):.4f},duration:{p-cur-.002:.3f},ease:"none",immediateRender:false}},{cur:.3f});')
        J(f'tl.set("#cam",{{scale:1}},{p:.3f});'); cur=max(cur,q)
    if e-cur>.05: J(f'tl.fromTo("#cam",{{scale:{f(cur):.4f}}},{{scale:{b},duration:{e-cur-.002:.3f},ease:"none",immediateRender:false}},{cur:.3f});')
# captions
groups=[];cur=[]
for w in W:
    if cur and (w['sc']!=cur[0]['sc'] or len(' '.join(x['w'] for x in cur)+' '+w['w'])>19 or len(cur)>=3 or re.search(r'[.?!,]$',cur[-1]['w']) or w['s']-cur[-1]['s']>1.0): groups.append(cur);cur=[]
    cur.append(w)
groups.append(cur)
for i,g in enumerate(groups):
    s=g[0]['s']; nx=groups[i+1][0]['s'] if i+1<len(groups) else END; en=min(nx,g[-1]['e']+.45)
    if en-s<.04: continue
    clip(f'c{i}',s,en,'cap',' '.join(f'<span id="c{i}w{j}">{html.escape(w["w"])}</span>' for j,w in enumerate(g)),40)
    for j,w in enumerate(g):
        J(f'tl.set("#c{i}w{j}",{{color:"#FFE01B"}},{w["s"]:.3f});')
        if j+1<len(g): J(f'tl.set("#c{i}w{j}",{{color:"#FFFFFF"}},{g[j+1]["s"]:.3f});')
aud=''.join(f'<audio id="s{i}" src="assets/sfx/{f}.mp3" data-start="{s:.3f}" data-duration="{min(DUR[f],END-s):.3f}" data-volume="{v}" data-track-index="{20+i%6}"></audio>\n' for i,(f,s,v) in enumerate(sfx) if END-s>.05)
css=open(f'{R}/style.css').read()+getattr(S,'CSS','')
VW,VH=(1080,1920)
if PV:   # previews render at 720x1280
    VW,VH=720,1280; css+='\nhtml,body,#root{width:720px;height:1280px}#w{position:absolute;left:0;top:0;width:1080px;height:1920px;transform:scale(.66667);transform-origin:0 0}'
open(f'{R}/{slug}/index.html','w').write(f'''<!doctype html>
<html lang="ms" data-resolution="portrait"><head><meta charset="UTF-8"><meta name="viewport" content="width={VW}, height={VH}"><title>{S.TITLE}</title>
<script src="assets/gsap.min.js"></script><style>{css}</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-duration="{END:.3f}" data-width="{VW}" data-height="{VH}"><div id="w">
<div id="cam"><video id="talent" src="assets/base.mp4" muted playsinline data-start="0" data-duration="{END:.3f}" data-track-index="0"></video></div>
<audio id="voice" src="assets/voice.m4a" data-start="0" data-duration="{END:.3f}" data-volume="1" data-track-index="1"></audio>
{aud}{chr(10).join(body)}
</div></div><script>
window.__timelines=window.__timelines||{{}};
const tl=gsap.timeline({{paused:true}});
{chr(10).join(js)}
window.__timelines["main"]=tl;
</script></body></html>''')
print(slug,len(groups),'captions',len(sfx),'sfx',round(END,2),'s')

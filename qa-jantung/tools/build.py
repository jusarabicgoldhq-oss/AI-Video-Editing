#!/usr/bin/env python3
"""Builds index.html from tools/edl.json (cuts + word timings). Run: python3 tools/build.py"""
import json,os,re,html,sys
SHORT="pendek" in sys.argv  # python3 tools/build.py pendek -> pendek.html (63 s cut)
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E=json.load(open(f'{R}/tools/'+('edl-pendek.json' if SHORT else 'edl.json'))); W=E['words']; S=E['scenes']; END=E['total']
norm=lambda s:re.sub(r'[^\w/-]','',s.lower())
def at(word,sc,n=0,after=0): return [w for w in W if w['sc']==sc and norm(w['w'])==word and w['s']>=after][n]
def t(*a,**k): return round(at(*a,**k)['s'],3)
def e(*a,**k): return round(at(*a,**k)['e'],3)
body=[];js=[];sfx=[]
A=body.append; J=js.append
def snd(f,ts,v=.5,dur=None,off=0): sfx.append((f,max(0,round(ts,3)),v,dur,off))
DUR=dict(whoosh=.75,ting=.85,boom=1.4,click=.2,correct=.84,wrong=.76,camera=.25,metallic_riser=1.7,met_rising=1.07,fastcut=2.53)
def clip(id,s,en,cls,inner,z,style=''):
    A(f'<div id="{id}" class="clip {cls}" data-start="{s:.3f}" data-duration="{en-s:.3f}" style="z-index:{z};{style}">{inner}</div>')
def broll(id,img,s,en,z0=1.06,z1=1.18,pos='50% 50%',y=0):
    clip(id,s,en,'full',f'<img id="{id}-i" src="assets/img/{img}.jpg" style="object-position:{pos}"><div class="shade"></div>',10)
    J(f'tl.fromTo("#{id}-i",{{scale:{z0},y:0}},{{scale:{z1},y:{y},duration:{en-s:.3f},ease:"none"}},{s:.3f});')
    J(f'tl.fromTo("#{id}",{{opacity:0}},{{opacity:1,duration:.12,ease:"none"}},{s:.3f});')
    snd('whoosh',s-.12,.22)
def pop(sel,s,frm='scale:.4,opacity:0',to='scale:1,opacity:1',d=.38): J(f'tl.fromTo("{sel}",{{{frm}}},{{{to},duration:{d},ease:"back.out(1.7)"}},{s:.3f});')
def out(sel,en): J(f'tl.to("{sel}",{{opacity:0,duration:.18,ease:"power1.in"}},{en-.18:.3f});')
def pill(id,txt,s,en):
    clip(id,s,en,'pillrow',f'<span class="pill" id="{id}-p">{txt}</span>',30); pop(f'#{id}-p',s,'y:-30,opacity:0','y:0,opacity:1'); out(f'#{id}-p',en)
def setscene(id,s,en,inner):
    clip(id,s,en,'full setbg',f'<div class="dim"></div>{inner}',12)
    J(f'tl.fromTo("#{id}",{{opacity:0}},{{opacity:1,duration:.15,ease:"none"}},{s:.3f});'); snd('whoosh',s-.12,.22)

# ---------- HOOK (first 3 s) ----------
h=S['hook'][1]
clip('hook',0,h,'hook','<div class="hshade"></div><div class="htxt"><div class="h1" id="h1">SERANGAN JANTUNG</div><div class="h2" id="h2">BUKAN SEBAB</div><div class="h2" id="h3">LEMAK JE!</div></div>',30)
J('tl.fromTo("#h1",{y:0,scale:1.12},{y:0,scale:1,duration:.35,ease:"power3.out"},0);')
J('tl.fromTo("#h2",{scale:1.5,opacity:0},{scale:1,opacity:1,duration:.28,ease:"power4.out"},.45);')
J('tl.fromTo("#h3",{scale:1.7,opacity:0},{scale:1,opacity:1,duration:.28,ease:"power4.out"},1.2);')
clip('hb',.15,h,'bubble','<img src="assets/img/jantung.jpg" id="hb-i">',31); pop('#hb',.15)
for k in range(4): J(f'tl.to("#hb-i",{{scale:1.12,duration:.16,yoyo:true,repeat:1,ease:"sine.inOut"}},{.6+k*.55:.2f});')
snd('metallic_riser',0,.5); snd('boom',1.2,.32); snd('met_rising',h-1.05,.45)

# ---------- SALAM ----------
s,en=(S['soalan'][0]+.15,t('berkolesterol','soalan')) if SHORT else (t('uncle','salam')-.1,S['salam'][1])
clip('name',s,en,'lower','<div class="lt" id="name-c"><b>Uncle Doni</b><span>Dietitian · Komuniti Sihat DICCI</span></div>',30); pop('#name-c',s,'x:-80,opacity:0','x:0,opacity:1'); out('#name-c',en); snd('ting',s,.3)

# ---------- SOALAN ----------
s,en=S['soalan']; bs=t('berkolesterol','soalan'); be=t('ada','soalan')-.03 if SHORT else t('yang','soalan',1)
pill('q','Selain lemak, apa punca lain?',s,bs)
broll('b-art','arteri',bs,be,y=-20)
q=t('ada','soalan'); clip('qi',q,en,'ico left','<div class="circ" id="qi-c">?</div>',30); pop('#qi-c',q,'scale:0,rotation:-60','scale:1,rotation:0'); out('#qi-c',en); snd('ting',q,.38)

# ---------- 1 DARAH TINGGI ----------
s,en=S['s1']; bs=t('tekanan','s1'); be=t('blood','s1')-.1
pill('p1','<i>1</i>Tekanan darah tinggi',s,bs); snd('click',s,.5)
broll('b-bp','bp',bs,be,pos='40% 40%')
pill('p1b','<i>1</i>Tekanan darah tinggi',be,t('tekanan','s1',1))
def bpcard(id,cls,lab,val,s,en,f,v):
    clip(id,s,en,'side',f'<div class="bp {cls}" id="{id}-c"><small>{lab}</small><strong>{val}</strong></div>',30); pop(f'#{id}-c',s); out(f'#{id}-c',en); snd(f,s,v)
a1=t('120/80','s1'); a2=t('ada','s1') if SHORT else t('130/80','s1'); a3=t('200/100','s1'); a4=t('bila' if SHORT else 'lepas','s1')
bpcard('bp1','ok','Normal','120/80',a1,a2-.05,'correct',.35)
if not SHORT: bpcard('bp2','mid','Borderline','130/80',a2,a3-.05,'click',.6)
bpcard('bp3','bad','Bahaya!','200/100',a3,a4,'wrong',.4)
J(f'tl.to("#bp3-c",{{x:8,duration:.05,yoyo:true,repeat:7,ease:"none"}},{t("200/100","s1",1):.3f});')
bs=t('tekanan','s1',1); be=t('boleh','s1'); broll('b-art2','arteri',bs,be,1.3,1.5,pos='70% 50%')
bs,be=(t('boleh','s1'),S['s1'][1]) if SHORT else (t('kadar','s1'),t('dan','s1'))
ECG='M0 90 H120 l18 -26 l18 26 h34 l14 16 l22 -96 l26 138 l18 -58 h40 l22 -30 l22 30 H480 l18 -26 l18 26 h34 l14 16 l22 -96 l26 138 l18 -58 h40 l22 -30 l22 30 H1080'
setscene('hs1',bs,be,f'<img class="heart" id="hs1-h" src="assets/img/heart.png"><svg class="ecg" viewBox="0 0 1080 180"><path id="hs1-e" d="{ECG}"/></svg>')
J(f'tl.fromTo("#hs1-e",{{strokeDashoffset:2200}},{{strokeDashoffset:0,duration:{be-bs:.3f},ease:"none"}},{bs:.3f});')
for k in range(3): J(f'tl.to("#hs1-h",{{scale:1.09,duration:.14,yoyo:true,repeat:1,ease:"sine.inOut"}},{bs+.25+k*.55:.3f});')

# ---------- 2 MEROKOK ----------
s,en=S['s2']; bs=t('merokok','s2',1)-.05 if SHORT else t('merokok','s2')-.35; be=t('kepada','s2') if SHORT else t('beri','s2')
pill('p2','<i>2</i>Merokok',s,bs); snd('click',s,.5)
broll('b-rk','rokok',bs,be,y=-25); pill('p2b','<i>2</i>Merokok',be,en)
clip('hi',be,en,'side r','<div class="card sm" id="hi-c"><img src="assets/img/jantung.jpg"><span>Jantung</span></div>',30); pop('#hi-c',be); out('#hi-c',en); snd('ting',be,.3)

# ---------- 3 KENCING MANIS ----------
s,en=S['s3']; bs=t('kencing','s3')-.1; be=t('ni','s3')
pill('p3','<i>3</i>Kencing manis',s,bs); snd('click',s,.5)
broll('b-gl','gula',bs,be,y=-20)
g=t('mata','s3')-.35; ge=S['s3'][1] if SHORT else t('jadi','s3')
pill('p3b','<i>3</i>Kencing manis',be,g)
cards=[('mata','Mata',t('mata','s3')),('saraf','Saraf',t('saraf','s3')),('ginjal','Buah pinggang',t('buah','s3')),('jantung','Jantung',t('jantung','s3'))]
setscene('komp',g,ge,'<div class="ptitle">Komplikasi kencing manis</div><div class="grid">'+''.join(f'<div class="card" id="k-{a}"><img src="assets/img/{a}.jpg"><span>{b}</span></div>' for a,b,_ in cards)+'</div>')
for a,b,x in cards: pop(f'#k-{a}',x,'scale:.3,opacity:0','scale:1,opacity:1'); snd('ting',x,.34)

# ---------- 4 KEGEMUKAN ----------
s,en=S['s4']; bs=t('kegemukan','s4'); be=t('bila','s4')-.3 if SHORT else t('kita','s4')
pill('p4','<i>4</i>Kegemukan',s,bs); snd('click',s,.5)
broll('b-gm','gemuk',bs,be+.35)
o=t('di','s4'); oe=t('lemak','s4',1) if SHORT else t('yang','s4',3); pill('p4b','<i>4</i>Kegemukan',be+.35,o)
broll('b-or','organ',o,oe,1.3,1.5,pos='50% 40%')
oe2=t('menyebabkan','s4'); broll('b-ht','jantung',oe,oe2,1.0,1.14)
pill('p4c','<i>4</i>Kegemukan',oe2,en)

# ---------- BMI ----------
s,en=S['bmi']; g=t('body','bmi')-(.05 if SHORT else 0); be=g if SHORT else t('itu','bmi'); broll('b-sc','bmi',s,be)
ge=en if SHORT else t('okey','bmi')
if not SHORT: pill('p5','Kawal berat badan',be,g)
setscene('bmi',g,ge,'<div class="panel" id="bmi-p"><div class="pt">Body Mass Index</div><div class="big" id="bmi-n">20 – 25</div><div class="tagok" id="bmi-ok">Normal</div><div class="bar"><u style="flex:20;background:#5aa6d6"></u><u style="flex:25;background:#3fae6b"></u><u style="flex:25;background:#f5c518"></u><u style="flex:30;background:#d92d2d"></u><b id="bmi-m"></b></div><div class="ticks"><em style="left:20%">20</em><em style="left:45%">25</em><em style="left:70%">30</em></div><div class="tagbad" id="bmi-bad">Jangan sampai 30!</div></div>')
n=t('20','bmi'); pop('#bmi-p',g,'y:60,opacity:0','y:0,opacity:1'); pop('#bmi-n',n); pop('#bmi-ok',n+.45); snd('correct',n,.35)
x=t('30','bmi'); pop('#bmi-bad',x-.1); snd('wrong',x-.1,.4)
J(f'tl.fromTo("#bmi-m",{{x:32}},{{x:256,duration:.8,ease:"power2.out"}},{n:.3f});'); J(f'tl.to("#bmi-m",{{x:576,duration:.5,ease:"power2.in"}},{x-.5:.3f});')
if not SHORT:
  f=t('body','bmi',1); fe=t('itu','bmi',1)
  clip('fm',f,fe,'pillrow','<div class="formula" id="fm-c"><b>BMI</b> = berat (kg) ÷ tinggi² (m)</div>',30); pop('#fm-c',f,'y:-30,opacity:0','y:0,opacity:1'); out('#fm-c',fe); snd('ting',f,.34)

# ---------- AKHIR ----------
s,en=S['akhir']; bs=t('kerosakan','akhir')-.1; st=t('jantung' if SHORT else 'berhenti','akhir'); ke=en if SHORT else t('jadi','akhir')
FL='M0 90 H70 l18 -26 l18 26 h34 l14 16 l22 -96 l26 138 l18 -58 h40 l22 -30 l22 30 H1080'
setscene('fin',bs,ke,f'<img class="heart" id="fin-h" src="assets/img/heart.png"><img class="heart grey" id="fin-g" src="assets/img/heart.png"><svg class="ecg" viewBox="0 0 1080 180"><path id="fin-e" d="{FL}"/></svg>')
for q in range(1 if SHORT else 4): J(f'tl.to("#fin-h",{{scale:1.08,duration:.14,yoyo:true,repeat:1,ease:"sine.inOut"}},{bs+.3+q*.62:.3f});')
J(f'tl.fromTo("#fin-e",{{strokeDashoffset:2200}},{{strokeDashoffset:0,duration:{ke-bs-(.3 if SHORT else .6):.3f},ease:"none"}},{bs:.3f});')
J(f'tl.fromTo("#fin-g",{{opacity:0}},{{opacity:1,duration:.5,ease:"none"}},{st:.3f});'); snd('boom',st,.26)

# ---------- OUTRO ----------
s,en=S['outro']; s2=t('daripada','outro')
clip('end',s2,en,'lower','<div class="lt" id="end-c"><b>Uncle Doni</b><span>Dietitian · Komuniti Sihat DICCI</span></div>',30); pop('#end-c',s2,'x:-80,opacity:0','x:0,opacity:1'); snd('ting',s2,.3)
pill('pe','Jaga jantung, jaga kesihatan',s,en)

# ---------- CAMERA PUNCH-INS (hide jump cuts) ----------
prev=None
for i,c in enumerate(E['cuts']):
    a,b=(1.0,1.025) if i%2==0 else (1.07,1.095)
    if c['sc']=='hook': a,b=1.0,1.05
    if c['sc']=='outro': a,b=1.0,1.025
    J(f'tl.fromTo("#cam",{{scale:{a}}},{{scale:{b},duration:{c["n"]/30-.002:.3f},ease:"none",immediateRender:false}},{c["t"]:.3f});')

# ---------- CAPTIONS ----------
groups=[];cur=[]
for w in W:
    if cur and (w['sc']!=cur[0]['sc'] or len(' '.join(x['w'] for x in cur)+' '+w['w'])>19 or len(cur)>=3 or re.search(r'[.?!,]$',cur[-1]['w']) or w['s']-cur[-1]['s']>1.0): groups.append(cur);cur=[]
    cur.append(w)
groups.append(cur)
for i,g in enumerate(groups):
    s=g[0]['s']; nx=groups[i+1][0]['s'] if i+1<len(groups) else END; en=min(nx,g[-1]['e']+.45)
    if g[0]['sc']=='hook': pass
    clip(f'c{i}',s,en,'cap',' '.join(f'<span id="c{i}w{j}">{html.escape(w["w"])}</span>' for j,w in enumerate(g)),40,'top:1232px' if g[0]['sc']=='outro' else '')
    for j,w in enumerate(g):
        J(f'tl.set("#c{i}w{j}",{{color:"#FFE01B"}},{w["s"]:.3f});')
        if j+1<len(g): J(f'tl.set("#c{i}w{j}",{{color:"#FFFFFF"}},{g[j+1]["s"]:.3f});')

aud=''.join(f'<audio id="s{i}" src="assets/sfx/{f}.mp3" data-start="{s:.3f}" data-duration="{min(d or DUR[f],END-s):.3f}" data-media-start="{o}" data-volume="{v}" data-track-index="{20+i%6}"></audio>\n' for i,(f,s,v,d,o) in enumerate(sfx))
css=open(f'{R}/tools/style.css').read()
open(f'{R}/'+('pendek.html' if SHORT else 'index.html'),'w').write(f'''<!doctype html>
<html lang="ms" data-resolution="portrait">
<head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920"><title>Q&amp;A Jantung</title>
<script src="assets/gsap.min.js"></script><style>{css}</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-duration="{END:.3f}" data-width="1080" data-height="1920">
<div id="cam"><video id="talent" src="assets/talent{'-pendek' if SHORT else ''}.mp4" muted playsinline data-start="0" data-duration="{END:.3f}" data-track-index="0"></video></div>
<audio id="voice" src="assets/voice{'-pendek' if SHORT else ''}.m4a" data-start="0" data-duration="{END:.3f}" data-volume="1" data-track-index="1"></audio>
{aud}{chr(10).join(body)}
</div><script>
window.__timelines=window.__timelines||{{}};
const tl=gsap.timeline({{paused:true}});
{chr(10).join(js)}
window.__timelines["main"]=tl;
</script></body></html>''')
print(len(groups),'captions',len(sfx),'sfx',round(END,2),'s')

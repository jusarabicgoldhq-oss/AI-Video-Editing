#!/usr/bin/env python3
"""edl.py <slug> - turns specs/<slug>.py (hand-picked cuts in source seconds) into work/<slug>/edl.json (cuts + word timings)."""
import json,difflib,re,sys,importlib,os,numpy as np
from common import *
slug=sys.argv[1]; S=importlib.import_module('specs.'+slug); D=f'{WORK}/{slug}/'
db=np.load(D+'db.npy'); C=json.load(open(D+'ctc.json')); th=C['th']
chars=[(a[0],b) for x in C['seg'] for a,b in zip(x['tok'],x['ts']) if re.match(r'[a-z]',a)]
nrm=lambda w:re.sub('[^a-z]','',getattr(S,'SPOKEN',{}).get(w,w).lower())
def split(s,e):
    q=getattr(S,'SONG',(9e9,0)); sing=q[0]<=s<q[1]   # sung lines keep a longer breath between phrases
    out=[];cur=s;i=int(s*100)+8;end=int(e*100)-8
    while i<end:
        if db[min(i,len(db)-1)]<th:
            j=i
            while j<end and db[min(j,len(db)-1)]<th: j+=1
            if j-i>(60 if sing else 30): out.append((cur,i/100+(.2 if sing else .09))); cur=j/100-(.2 if sing else .07)
            i=j
        else: i+=1
    return out+[(cur,e)]
def lay(Es,T):   # cut list and word timings for a run of picked sentences, starting at output frame T
    cuts=[];words=[]
    for sc,(s,e,txt) in enumerate(Es):
        ws=txt.split(); seq=''.join(nrm(w) for w in ws)
        ch=[c for c in chars if s-.05<=c[1]<=e+.05]; ref=''.join(c[0] for c in ch); an={}
        for m in difflib.SequenceMatcher(None,seq,ref,autojunk=False).get_matching_blocks():
            if m.size>=2 or (m.size==1 and len(seq)<8):
                for k in range(m.size): an[m.a+k]=ch[m.b+k][1]
        ks=[k for k in sorted(an) if 0<k<len(seq)]; xs=[0]+ks+[len(seq)]; ys=np.maximum.accumulate([s+.06]+[an[k] for k in ks]+[e-.08])
        pos=0;tm=[]
        for w in ws: n=len(nrm(w)); tm.append((w,float(np.interp(pos,xs,ys)),float(np.interp(pos+n,xs,ys)))); pos+=n
        mp=[]
        for a,b in split(s,e):
            a=round(a*FPS)/FPS; n=round((b-a)*FPS)
            if n<3: continue
            cuts.append(dict(src=round(a,4),n=n,f=T)); mp.append((a,a+n/FPS,T/FPS)); T+=n
        def m(t):
            for a,b,o in mp:
                if t<a: return o
                if t<=b: return o+t-a
            return mp[-1][2]+mp[-1][1]-mp[-1][0]
        for w,a,b in tm: words.append(dict(w=w,src=round(a,3),s=round(m(a),3),e=round(m(b),3),sc=sc))

    for a,b in zip(words,words[1:]): a['e']=b['s'] if b['s']-a['s']<.9 and a['sc']==b['sc'] else max(a['e'],a['s']+.15)
    return cuts,words,T
H=S.HOOK
if 'E' in H: hcuts,hwords,hl=lay(H['E'],0)      # hook built from the talent's own lines
else: hcuts,hwords,hl=[],[],round((H['at']+H['len']+H.get('tail',.75))*FPS)
cuts,words,T=lay(S.E,hl)
json.dump(dict(hook=hl,hcuts=hcuts,hwords=hwords,cuts=cuts,words=words,frames=T,total=T/FPS),open(D+'edl.json','w'),ensure_ascii=False)
print(slug,len(cuts),'cuts',round(T/FPS,1),'s')

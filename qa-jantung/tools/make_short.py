#!/usr/bin/env python3
"""Cuts the short version out of the long one. Args: long voice wav, output dir for the wav."""
import json,os,sys,numpy as np,soundfile as sf,subprocess
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)));E=json.load(open(f'{R}/tools/edl.json'));C=E['cuts']
# (cut index in edl.json, from, to) in seconds inside that cut; None = cut edge
K=[(0,None,None),(4,None,None),(5,None,1.87),(7,None,1.19),(8,.71,None),(9,None,None),(10,None,None),(12,2.67,None),(13,None,1.88),(14,None,None),(15,.59,None),(18,.54,None),
(19,None,None),(20,1.74,None),(21,None,None),(22,None,None),(23,None,None),(27,.62,None),(28,None,None),(30,None,None),(33,None,None),(34,2.04,None),(35,1.08,None),(36,1.59,None),(37,None,None),(38,None,None),
(39,None,1.35),(39,2.51,None),(40,None,None),(45,.73,None),(46,1.58,None),(48,None,None)]
a,sr=sf.read(sys.argv[1]);h=sr//30
def snap(t): # quietest frame edge just before the wanted word
    f=round(t*30);best=min(range(f-3,f+2),key=lambda k:float((a[k*h-480:k*h+480]**2).mean())+abs(k-(f-1))*1e-7);return best
out=dict(cuts=[],words=[],scenes={});n=0;seg=[]
for i,x,y in K:
    c=C[i];b=round(c['t']*30);e=b+c['n'];f0=b if x is None else snap(c['t']+x);f1=e if y is None else snap(c['t']+y)
    s=a[f0*h:f1*h].copy();r=np.linspace(0,1,480);s[:480]*=r;s[-480:]*=r[::-1];seg.append(s)
    for w in E['words']:
        m=(w['s']+min(w['e'],w['s']+.12))/2*30
        if f0<=m<f1: out['words'].append(dict(w,s=round(max(0,w['s']-f0/30)+n/30,3),e=round(min(w['e'],f1/30)-f0/30+n/30,3)))
    out['cuts'].append(dict(src=f0/30,n=f1-f0,t=n/30,sc=c['sc']));sc=out['scenes'].setdefault(c['sc'],[n/30,0]);n+=f1-f0;sc[1]=n/30
ws=out['words']
for i,w in enumerate(ws):  # punctuation for the joins
    if w['w']=='lain': w['w']='lain?'
    if w['w']=='ni.' and ws[i-1]['w']=='dalaman': w['w']='ni,'
    if w['w']=='kulit': w['w']='kulit,'
    if w['w']=='Di': w['w']='di'
    if i and ws[i-1]['w'][-1] in '.?' : w['w']=w['w'][0].upper()+w['w'][1:]
    if w['w']=='Ada' and w['sc']=='akhir': w['w']='ada'
out['total']=n/30;out['frames']=n;json.dump(out,open(f'{R}/tools/edl-pendek.json','w'),ensure_ascii=False,indent=1)
sf.write(sys.argv[2]+'/voice-s.wav',np.concatenate(seg),sr)
subprocess.run(['ffmpeg','-v','error','-y','-i',sys.argv[2]+'/voice-s.wav','-af','highpass=f=75,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120,loudnorm=I=-15:TP=-1.5:LRA=8','-ar','48000','-ac','2','-c:a','aac','-b:a','192k',f'{R}/assets/voice-pendek.m4a'],check=True)
flt=''.join(f"[0:v]trim=start_frame={round(c['src']*30)}:end_frame={round(c['src']*30)+c['n']},setpts=PTS-STARTPTS[v{i}];" for i,c in enumerate(out['cuts']))
open(sys.argv[2]+'/s.flt','w').write(flt+''.join(f'[v{i}]' for i in range(len(K)))+f'concat=n={len(K)}:v=1[o]')
print(round(n/30,2),' '.join(w['w'] for w in out['words']))

#!/usr/bin/env python3
"""audio.py <slug> - cut voice track + AI-read hook line, levelled."""
import json,subprocess,sys,importlib,numpy as np
from common import *
slug=sys.argv[1]; S=importlib.import_module('specs.'+slug); D=f'{WORK}/{slug}/'; E=json.load(open(D+'edl.json')); sr=48000
rd=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-map','0:a:0','-ac','1','-ar','48000','-f','f32le','-'],capture_output=True).stdout,np.float32)
a=rd(D+'in.mov')
rm=lambda z:np.sqrt(np.mean(z[np.abs(z)>.02*np.abs(z).max()]**2)); body=np.concatenate([a[int(c['src']*sr):int(c['src']*sr)+c['n']*1600] for c in E['cuts']])
o=[]
if not E['hcuts']: v=rd(D+'vo.mp3'); x=np.zeros(E['hook']*1600,np.float32); i=int(S.HOOK['at']*sr); m=min(len(v),len(x)-i); x[i:i+m]=v[:m]*rm(body)/rm(v); o=[x]
r=np.linspace(0,1,480)
for c in E['hcuts']+E['cuts']:
    s=int(round(c['src']*sr)); y=np.zeros(c['n']*1600,np.float32); z=a[s:s+len(y)]; y[:len(z)]=z; y[:480]*=r; y[-480:]*=r[::-1]; o.append(y)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar','48000','-ac','1','-i','-','-af','highpass=f=75,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120,loudnorm=I=-15:TP=-1.5:LRA=8','-ar','48000','-ac','2','-c:a','aac','-b:a','192k',f'{R}/{slug}/assets/voice.m4a'],input=np.concatenate(o).tobytes(),check=True)

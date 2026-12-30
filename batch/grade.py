#!/usr/bin/env python3
"""grade.py <out.cube> [gamma contrast saturation warmth skin] - colour LUT: deeper mid-tones, richer skin, whites stay white."""
import sys,numpy as np
def grade(x,gam=1.3,con=.35,sat=1.15,warm=.02,skin=.2):   # x: rgb 0..1
    L=np.array([.2126,.7152,.0722]); y=x**(1+(gam-1)*(1-x**3)); y=y+con*(y-.5)*y*(1-y)*2
    mx,mn=x.max(-1),x.min(-1); d=mx-mn+1e-6; s=d/(mx+1e-6); r,g,b=x[...,0],x[...,1],x[...,2]
    h=np.where(mx==r,60*(g-b)/d,np.where(mx==g,120+60*(b-r)/d,240+60*(r-g)/d)); m=(np.exp(-((h-20)/16)**2)*np.clip((s-.12)/.2,0,1))[...,None]
    y=y*(1-.1*m); mid=(4*y*(1-y)).mean(-1,keepdims=True); y=y*(1+mid*np.array([warm,0,-warm*1.5]))
    l=(y@L)[...,None]; return np.clip(l+(y-l)*(sat+skin*m),0,1)
if __name__=='__main__':
    a=[float(v) for v in sys.argv[2:]]; n=33; q=np.linspace(0,1,n); b,g,r=np.meshgrid(q,q,q,indexing='ij')
    o=grade(np.stack([r,g,b],-1),*a).reshape(-1,3); open(sys.argv[1],'w').write(f'LUT_3D_SIZE {n}\n'+'\n'.join('%.5f %.5f %.5f'%tuple(v) for v in o)+'\n')

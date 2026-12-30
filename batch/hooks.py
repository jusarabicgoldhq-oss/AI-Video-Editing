"""Opening styles. Each video gets its own look and sounds; draw(ctx) runs inside build.py."""
def draw(g):
    H,E,h,clip,J,snd,pop,out,FPS=[g[k] for k in ('H','E','h','clip','J','snd','pop','out','FPS')]
    def w(x,n=0,end=False):
        c=[k for k in E['hwords'] if g['norm'](k['w'])==x]; assert len(c)>n,(x,n); return c[n]['e' if end else 's']
    def big(id,html,a,b,top,cls='',frm='scale:1.6,opacity:0',to='scale:1,opacity:1',d=.22):
        clip(id,a,b,'hb',f'<div id="{id}-t" class="hbt {cls}">{html}</div>',35,f'top:{top}px'); J(f'tl.fromTo("#{id}-t",{{{frm}}},{{{to},duration:{d},ease:"power4.out"}},{a:.3f});')
    def flash(at,col='#fff',d=.28): clip(f'fl{int(at*100)}',at,at+d,'full',f'<div id="fl{int(at*100)}-f" style="position:absolute;inset:0;background:{col}"></div>',45); J(f'tl.fromTo("#fl{int(at*100)}-f",{{opacity:.9}},{{opacity:0,duration:{d-.02:.2f},ease:"power2.out"}},{at:.3f});')
    s=H.get('style','title')
    if s in ('title','drop'):      # AI-read question over blurred footage (promos)
        ls=H['lines']; a0=H['at']
        clip('hook',a0+ls[0][2],h,'hook','<div class="htxt">'+''.join(f'<div class="{c}" id="h{i}">{x}</div>' for i,(c,x,_) in enumerate(ls))+'</div>',30)
        for i,(c,x,k) in enumerate(ls):
            f,t_,d=('scale:1.35,opacity:0','scale:1,opacity:1',.28) if s=='title' else ((f'x:{-160 if i%2 else 160},opacity:0'),'x:0,opacity:1',.34)
            J(f'tl.fromTo("#h{i}",{{{f}}},{{{t_},duration:{d},ease:"power4.out"}},{a0+k:.3f});')
        k=a0+ls[-1][2]
        if s=='title':
            b=.1
            while b<k-.45: snd('heartbeat',b,.6); b+=.82
            snd('boom',k,.4)
        else:
            for x in ls: snd('pop',a0+x[2],.6)
            snd('met_rising',max(0,k-1.07),.35); snd('ting',k,.35)
        snd('swell',h-.85,.18); return
    if s=='split':                 # footage above, talent below, headline on the seam
        for i,(txt,a,cls) in enumerate(H['seam']):
            a=w(*a); b=w(*H['seam'][i+1][1])-.02 if i+1<len(H['seam']) else h
            big(f'sm{i}',f'<span class="seam {cls}">{txt}</span>',a,b,692,frm='y:50,opacity:0',to='y:0,opacity:1'); snd('camera',a,.55)
        snd('met_rising',h-1.1,.3); flash(h,d=.24)
    elif s=='rush':                # one quick shot per drink, then a hard stop
        for i,(txt,a,b) in enumerate(H['shots']):
            a,b=(0 if i==0 else w(*a)),w(*b); big(f'rs{i}',f'<span class="stick">{txt}</span>',a+.03,b,300,frm=f'rotation:{(-9,8,-6)[i%3]},scale:1.7,opacity:0',to=f'rotation:{(-4,3,-3)[i%3]},scale:1,opacity:1'); snd('pop',a+.02,.7); snd('whoosh',max(0,a-.1),.18)
        a=w('hampir'); b=w('tapi'); big('rsd','<span class="seam">Hampir setiap hari</span>',a,b-.02,150); snd('click',a,.6)
        k=w('kencing'); snd('scratch',b-.12,.42); big('rsk','<span class="seam bad xl">KENCING MANIS!</span>',k,h,130,frm='scale:2,opacity:0'); snd('boom',k,.32); flash(h,d=.24)
        J(f'tl.set("#cam",{{scale:1}},{a:.3f});'); J(f'tl.fromTo("#cam",{{scale:1.02}},{{scale:1.14,duration:.16,ease:"power3.out",immediateRender:false}},{k:.3f});')
    elif s=='graph':               # food photos, then a blood-sugar line that shoots up
        a1=w('makan'); a2=w('makan',1); a3=w('tinggi'); a4=w('apa'); a5=w('gula')
        clip('gp',a1,a3+.1,'hb','<div class="tiles"><div class="tile" id="gp0"><img src="assets/img/nasi.jpg"><b>Nasi</b></div><div class="tile" id="gp1"><img src="assets/img/roti.jpg"><b>Roti putih</b></div></div>',35,'top:90px')
        pop('#gp0',a1,'y:-260,rotation:-14,opacity:0','y:0,rotation:-3,opacity:1',.4); pop('#gp1',a2,'y:-260,rotation:14,opacity:0','y:0,rotation:3,opacity:1',.4); snd('ting',a1+.1,.35); snd('ting',a2+.1,.35)
        clip('gg',a3+.1,h,'hb','''<div class="gcard" id="gg-c"><div class="gt">Gula dalam darah</div><svg viewBox="0 0 860 250" width="860" height="250"><path d="M0 235H860" stroke="#cfdbe0" stroke-width="4"/><path id="gg-l" d="M10 200C90 190 130 205 200 196S320 200 380 190" pathLength="1000" fill="none" stroke="#14805e" stroke-width="16" stroke-linecap="round" stroke-dasharray="1000 2000"/><path id="gg-r" d="M380 190C520 175 560 60 820 26" pathLength="1000" fill="none" stroke="#d3202a" stroke-width="18" stroke-linecap="round" stroke-dasharray="1000 2000"/><g id="gg-a"><circle cx="820" cy="26" r="24" fill="#d3202a"/></g></svg></div>''',35,'top:80px')
        pop('#gg-c',a3+.1,'y:-60,opacity:0','y:0,opacity:1',.3)
        J(f'tl.fromTo("#gg-l",{{strokeDashoffset:1020}},{{strokeDashoffset:0,duration:{a4-a3+.2:.3f},ease:"none"}},{a3+.15:.3f});')
        J(f'tl.set("#gg-r",{{opacity:0,strokeDashoffset:1020}},0);'); J('tl.set("#gg-a",{opacity:0},0);')
        J(f'tl.set("#gg-r",{{opacity:1}},{a5+.3:.3f});'); J(f'tl.to("#gg-r",{{strokeDashoffset:0,duration:.9,ease:"power2.in"}},{a5+.3:.3f});'); J(f'tl.set("#gg-a",{{opacity:1}},{a5+1.18:.3f});')
        snd('click',a3+.1,.4); snd('met_rising',a5+.2,.5); snd('wrong',a5+1.2,.35); flash(h,d=.24)
    elif s=='monitor':             # black and white, heartbeat line that goes flat
        tb=w('berhenti'); x=lambda t:1080*t/h; d='M0 110'; b=.25
        while b<tb-.25: d+=f'H{x(b):.0f}l14 -26l14 26h10l16 -92l20 160l16 -68h12l12 -18l12 18'; snd('heartbeat',b+.05,.8); b+=.72
        d+='H1080'
        clip('mn',0,h,'hb',f'<svg viewBox="0 0 1080 220" width="1080" height="220"><path id="mn-l" d="{d}" pathLength="1000" fill="none" stroke="#d3202a" stroke-width="9" stroke-linejoin="round" stroke-dasharray="1000 2000"/></svg>',34,'top:215px')
        J(f'tl.fromTo("#mn-l",{{strokeDashoffset:1000}},{{strokeDashoffset:0,duration:{h:.3f},ease:"none"}},0);')
        big('mn1','JANTUNG',w('jantung'),tb,70,'dk'); big('mn2','BERHENTI',tb,h,70,'rd'); snd('flatline',tb+.1,.13); flash(h,d=.4)
    elif s=='behind':              # giant word behind the head (baked); chips flip from cross to tick
        a=w('tak'); b=w('kolesterol',1); c=w('tinggi')
        big('bh0','<span class="seam bad">✕ Tak bagus?</span>',a,b,H['chip'],frm='rotation:-8,scale:1.5,opacity:0',to='rotation:-3,scale:1,opacity:1'); snd('wrong',a,.4)
        big('bh1','<span class="seam ok">✓ Bagus!</span>',w('bagus',1),w('yang')-.02,H['chip'],frm='rotation:8,scale:1.5,opacity:0',to='rotation:2,scale:1,opacity:1'); snd('correct',w('bagus',1),.4)
        big('bh2','<span class="seam bad">Bila terlalu tinggi</span>',c,h,H['chip'],frm='y:60,opacity:0',to='y:0,opacity:1'); snd('swell',c-.8,.3); snd('boom',c,.35); snd('click',0,.5); flash(h,d=.24)

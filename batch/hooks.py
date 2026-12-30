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
    elif s=='karaoke':             # he sings: words fill with colour as they are sung, notes float beside
        ws=E['hwords']; L=H['lines']; n0=[0]
        for i,(txt,a,b) in enumerate(L):
            g=ws[a:b]; st=max(0,g[0]['s']-.05); en=ws[L[i+1][1]]['s']-.08 if i==0 else h
            top=150 if i==0 else (70 if i==1 else 200)
            clip(f'kr{i}',st if i<2 else ws[L[1][1]]['s']-.05,en,'hb','<div class="kar">'+' '.join(f'<span class="kw">{k["w"]}<i id="kr{i}w{j}">{k["w"]}</i></span>' for j,k in enumerate(g))+'</div>',35,f'top:{top}px')
            for j,k in enumerate(g): J(f'tl.fromTo("#kr{i}w{j}",{{clipPath:"inset(0% 100% 0% 0%)"}},{{clipPath:"inset(0% 0% 0% 0%)",duration:{max(.2,k["e"]-k["s"]-.05):.3f},ease:"none"}},{k["s"]:.3f});'); snd('pop',k['s'],.35)
        for i,(x,y,r) in enumerate([(70,470,-12),(915,430,14),(130,700,10),(880,690,-10)]):
            a=.3+i*.55; clip(f'nt{i}',a,h,'hb',f'<div id="nt{i}-t" class="note" style="left:{x}px">{"♪♫"[i%2]}</div>',34,f'top:{y}px'); J(f'tl.fromTo("#nt{i}-t",{{scale:0,rotation:{r*3}}},{{scale:1,rotation:{r},duration:.4,ease:"back.out(2)"}},{a:.3f});')
            b=a+.4
            while b<h-.7: J(f'tl.to("#nt{i}-t",{{y:{-26 if int((b-a)/.6)%2==0 else 0},duration:.6,ease:"sine.inOut"}},{b:.3f});'); b+=.6
        snd('ting',ws[5]['s'],.4); snd('swell',h-.85,.2); flash(h,d=.24)
    elif s=='hilang':              # six food tiles: one vanishes, one runs away, all come back, then turn into question marks
        im=['nasi','protein','lemak','air','vitamin','mineral']; a=w('kita'); b=w('hilang'); c=w('lari'); d=w('enam'); e=w('apa'); V,Z=2,5
        big('hl0','<span class="seam">Nak sihat?</span>',0,a,80,frm='rotation:-7,scale:1.5,opacity:0',to='rotation:-2,scale:1,opacity:1'); snd('camera',.02,.45)
        big('hl1','<span class="seam bad">✕ Tak boleh hilang</span>',b,c-.02,2,frm='scale:1.5,opacity:0'); big('hl2','<span class="seam bad">✕ Tak boleh lari</span>',c,d-.02,2,frm='x:-220,opacity:0',to='x:0,opacity:1')
        big('hl3','<span class="seam ok">6 nutrien utama</span>',d,e-.02,2,frm='scale:1.5,opacity:0'); big('hl4','<span class="seam">Apa dia?</span>',e,h,2,frm='rotation:6,scale:1.6,opacity:0',to='rotation:0,scale:1,opacity:1')
        clip('hlr',a,h,'hb',''.join(f'<div class="hole" style="left:{40+i*170}px"></div>' for i in (V,Z))+''.join(f'<div class="til" id="hl-{i}" style="left:{40+i*170}px"><img src="assets/img/{x}.jpg"></div><div class="til q" id="hq-{i}" style="left:{40+i*170}px">?</div>' for i,x in enumerate(im)),34,'top:205px')
        for i in range(6): J(f'tl.fromTo("#hl-{i}",{{y:-420}},{{y:0,duration:.3,ease:"back.out(1.4)"}},{a+i*.07:.3f});'); snd('pop',a+i*.07+.1,.4); J(f'tl.set("#hq-{i}",{{scaleX:0}},0);'); J(f'tl.to("#hl-{i}",{{scaleX:0,duration:.1}},{e+i*.05:.3f});'); J(f'tl.to("#hq-{i}",{{scaleX:1,duration:.14}},{e+i*.05+.1:.3f});'); snd('click',e+i*.05+.08,.4)
        J(f'tl.to("#hl-{V}",{{scale:0,rotation:-90,duration:.26,ease:"back.in(1.6)"}},{b:.3f});'); snd('scratch',b,.4)
        J(f'tl.to("#hl-{Z}",{{x:420,rotation:60,duration:.4,ease:"power2.in"}},{c:.3f});'); snd('whoosh',c,.4)
        J(f'tl.to("#hl-{V}",{{scale:1,rotation:0,duration:.28,ease:"back.out(1.8)"}},{d:.3f});'); J(f'tl.to("#hl-{Z}",{{x:0,rotation:0,duration:.28,ease:"back.out(1.4)"}},{d+.05:.3f});'); snd('correct',d+.05,.4)
        snd('swell',e-.6,.25); snd('ting',e+.35,.35); flash(h,d=.24)
    elif s=='molekul':             # three sugar rings drop in and link up as he names them
        big('mk0','<span class="seam">Kenapa kena tahu?</span>',w('kenapa'),w('glukosa')-.05,130,frm='rotation:-6,scale:1.5,opacity:0',to='rotation:-2,scale:1,opacity:1'); snd('scratch',.02,.3)
        R=[('glukosa','Glukosa','#d3202a','130,8 238,70 238,190 130,252 22,190 22,70',175),('fruktosa','Fruktosa','#e08a00','130,8 244,92 200,232 60,232 16,92',540),('galaktosa','Galaktosa','#14805e','130,8 238,70 238,190 130,252 22,190 22,70',905)]
        for i,(k,t,col,pts,x) in enumerate(R):
            a=w(k); clip(f'mk{i+1}',a,h,'hb',f'<div id="mk{i+1}-t" style="position:absolute;left:{x-150}px;width:300px;top:0"><svg viewBox="0 0 260 260" width="300" height="300"><polygon points="{pts}" fill="#fff" stroke="{col}" stroke-width="13" stroke-linejoin="round"/></svg><div class="mol" style="color:{col}">{t}</div></div>',35,'top:16px')
            J(f'tl.fromTo("#mk{i+1}-t",{{y:-380,rotation:{(-50,40,-40)[i]}}},{{y:0,rotation:0,duration:.42,ease:"back.out(1.5)"}},{a:.3f});'); snd('pop',a+.12,.7); snd('ting',a+.16,.3)
            if i: clip(f'mb{i}',a+.35,h,'hb',f'<div id="mb{i}-t" style="position:absolute;left:{x-222}px;top:0;width:80px;height:14px;border-radius:7px;background:#0b3342"></div>',34,'top:160px'); J(f'tl.fromTo("#mb{i}-t",{{scaleX:0}},{{scaleX:1,duration:.2}},{a+.35:.3f});')
        snd('met_rising',w('glukosa')-1.05,.35); snd('camera',h-.05,.5); flash(h,d=.24)
    elif s=='slot':                # food names spin like a slot machine and always land on the six nutrients
        F=['Nasi ayam','Nasi lemak','Roti canai','Mi goreng','Laksa','Nasi kerabu','Satay','Capati','Bubur','Kuey teow','Nasi ayam','Nasi lemak','Roti canai','Laksa']; k=w('enam'); hh=200
        clip('sl',0.05,h,'hb',f'<div class="slot" id="sl-c"><div id="sl-r">'+''.join(f'<div>{x}</div>' for x in F)+'<div class="win">6 NUTRIEN!</div></div><b></b><b class="r"></b></div>',35,'top:70px')
        J(f'tl.fromTo("#sl-c",{{y:-300}},{{y:0,duration:.3,ease:"back.out(1.4)"}},.05);')
        n=len(F); J(f'tl.fromTo("#sl-r",{{y:0}},{{y:{-hh*(n-3)},duration:{k-.75:.3f},ease:"none"}},.35);'); J(f'tl.to("#sl-r",{{y:{-hh*n},duration:.42,ease:"back.out(1.2)"}},{k-.38:.3f});')
        b=.35; st=(k-.75)/(n-3)
        while b<k-.4: snd('click',b,.5); b+=st
        snd('correct',k,.4); snd('ting',k+.05,.4); J(f'tl.fromTo("#sl-c",{{scale:1}},{{scale:1.07,duration:.16,yoyo:true,repeat:1,ease:"power2.out"}},{k+.05:.3f});'); snd('whoosh',h-.15,.25); flash(h,d=.24)
    elif s=='scan':                # skin fat you can see; then the lights go out and a scan line looks for the hidden one
        a=w('boleh'); b=w('tapi'); c=w('tak'); d=w('belah')
        big('sc0','<span class="seam">Lemak bawah kulit</span>',.05,a,190,frm='y:-60,opacity:0',to='y:0,opacity:1'); snd('click',.05,.5)
        big('sc1','<span class="seam ok">✓ Boleh nampak</span>',a,b-.02,190,frm='scale:1.3,opacity:0'); snd('correct',a,.35)
        big('sc2','<span class="wh">Lemak ketiga…</span>',b,c,200,'wt'); big('sc3','TAK NAMPAK!',c,d,190,'wt xx',frm='scale:2,opacity:0'); snd('swell',b-.2,.35); snd('boom',c,.4)
        clip('sln',c,d,'hb','<div id="sln-l" class="scanl"></div>',33,'top:760px'); J(f'tl.fromTo("#sln-l",{{y:0}},{{y:760,duration:{(d-c)/2:.3f},ease:"sine.inOut"}},{c:.3f});'); J(f'tl.to("#sln-l",{{y:0,duration:{(d-c)/2-.02:.3f},ease:"sine.inOut"}},{c+(d-c)/2:.3f});')
        big('sc4','<span class="seam bad xl">Kena belah!</span>',d,h,170,frm='rotation:-8,scale:1.6,opacity:0',to='rotation:-3,scale:1,opacity:1'); snd('scratch',d-.05,.5); flash(d,d=.3); flash(h,d=.24)
    elif s=='chat':                # his patient's excuses arrive as chat bubbles, then the answer
        a=w('saya'); b=w('saya',2); c=w('berat'); d=w('macam')
        for i,(t0,t1,txt,y,cl) in enumerate([(a,c-.03,'Saya tak makan gula dah',60,''),(b,c-.03,'Saya pakai pemanis tiruan je!',190,'')]):
            clip(f'ch{i}',t0+.02,t1,'hb',f'<div class="bub" id="ch{i}-t">{txt}</div>',35,f'top:{y}px'); J(f'tl.fromTo("#ch{i}-t",{{scale:.3,opacity:0,transformOrigin:"10% 100%"}},{{scale:1,opacity:1,duration:.28,ease:"back.out(1.8)"}},{t0+.02:.3f});'); snd('pop',t0+.04,.8)
        clip('ch3',c,d-.02,'hb','<div class="bub me" id="ch3-t">Berat okey tak?</div>',35,'top:110px'); J(f'tl.fromTo("#ch3-t",{{scale:.3,opacity:0,transformOrigin:"90% 100%"}},{{scale:1,opacity:1,duration:.28,ease:"back.out(1.8)"}},{c:.3f});'); snd('pop',c+.02,.8); snd('ting',c+.06,.3)
        big('ch4','<span class="seam bad xl">SAMA JE!</span>',d,h,110,frm='scale:2.2,opacity:0'); snd('wrong',d+.05,.45); snd('boom',d,.25); flash(h,d=.24)
        J(f'tl.fromTo("#cam",{{scale:1}},{{scale:1.1,duration:.18,ease:"power3.out",immediateRender:false}},{d:.3f});')

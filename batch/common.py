import os,json,re
FPS=30
R=os.path.dirname(os.path.abspath(__file__))
WORK=os.environ.get('WORK',R+'/work')      # raw media, transcripts and intermediates (never committed)
LIB=os.environ.get('LIB',WORK+'/lib')      # licensed inserts, <name>.mp4
norm=lambda s:re.sub(r'[^\w/-]','',s.lower())
class Time:
    """Anchors: 'word@12.3' = that word nearest source second 12.3; a number = source second; '+0.4' offsets allowed: ('word@12.3',.4)."""
    def __init__(s,E): s.E=E; s.W=E['words']
    def __call__(s,a,end=False):
        off=0
        if isinstance(a,tuple): a,off=a
        if a=='end': return s.E['total']+off
        if isinstance(a,str):
            w,t=a.rsplit('@',1); t=float(t); c=[x for x in s.W if norm(x['w'])==norm(w)]
            assert c,('no word',a)
            x=min(c,key=lambda x:abs(x['src']-t)); assert abs(x['src']-t)<4,('far',a,x)
            return round(x['e' if end else 's']+off,3)
        best=None
        for c in s.E['cuts']:
            if a<c['src']: return round(c['f']/FPS+off,3) if best is None or True else 0
            if a<=c['src']+c['n']/FPS: return round(c['f']/FPS+a-c['src']+off,3)
        return s.E['total']+off

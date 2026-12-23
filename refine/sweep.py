import json,itertools,sys,math
from concurrent.futures import ProcessPoolExecutor
from model import *
base=dict(low=61,rise=3,run=10,n=4,W=55,C=3,toe=2,px=16,pz=15,anchor=1)
L=115
def one(a):
    land,kx,kh,th,(w,i)=a; top=73
    p=dict(base,back=[(40+land,top),(kx,kh),(L,th)],walls=w,infill=i)
    pts,_,_=profile(p); n=len(pts)
    A=abs(sum(pts[j-1][0]*pts[j][1]-pts[j][0]*pts[j-1][1] for j in range(n)))/2; P=sum(math.dist(pts[j-1],pts[j]) for j in range(n))
    wt=.42+.45*(w-1); core=A-P*wt; mass=1.24e-3*(P*wt*55+core*(1.6+53.4*i/100))+25*.183*1.24
    s=max(fea(p,g,walls=w,infill=i/100)['stress'] for g in(60,63.5,70))
    return mass,s,p
if __name__=='__main__':
    SET=((4,15),(5,15),(5,12),(6,12),(6,10),(7,10)); G=list(itertools.product((8,11,14),(60,66,72),(16,22,28),(8,12),SET))
    with ProcessPoolExecutor(8) as ex: R=list(ex.map(one,G,chunksize=4))
    print(len(R),'tried;',sum(r[1]<=21 for r in R),'within the cycle 2 stress of 21 MPa')
    ok=sorted((r for r in R if r[1]<=21),key=lambda r:r[0]); json.dump(ok[:20],open('sweep.json','w'))
    for m,s,p in ok[:8]: print(round(m,1),s,p['back'],p['walls'],p['infill'])
    for w,i in SET:
        q=[r for r in R if (r[2]['walls'],r[2]['infill'])==(w,i)]; print(w,i,'stress range',min(r[1] for r in q),max(r[1] for r in q),'mass',round(min(r[0] for r in q)),round(max(r[0] for r in q)))

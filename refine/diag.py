from concurrent.futures import ProcessPoolExecutor
from model import *
from run2 import *
b=dict(low=61,rise=3,run=10,n=4,W=55,C=3,toe=2,px=16,pz=15,anchor=1,back=[(45,73),(70,25),(115,12)])
c2=dict(low=59,rise=3,run=10,n=5,W=55,toe=3,px=16,pz=15,anchor=1,back=[(58,74),(84,30),(125,12)])
J=[(n,p,g,w,i) for n,p,w,i in (('cycle2',c2,4,15),('new',b,4,15),('new C6',dict(b,C=6),4,15),('new 5w10',b,5,10),('new 6w10',b,6,10)) for g in(60,63.5,70)]
def f(j): n,p,g,w,i=j; return n,g,fea(p,g,walls=w,infill=i/100)
if __name__=='__main__':
    with ProcessPoolExecutor(8) as ex:
        for r in ex.map(f,J): print(*r)

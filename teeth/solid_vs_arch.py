"""Is the arch weaker than a filled middle? And what does a sudden load do? Same carpet springs, same print, three load mixes, three gaps."""
from v6 import *; from edges import P as P5; from concurrent.futures import ProcessPoolExecutor
P,R=shape(A=-52,a1=-28,b0=64,B=104,fx=-20,bx=70,root=24,arch=28,sl=42,sr=28,fh=7)
Pf=[P[0]]+P[5:]; Rf={0:2,1:2,2:3,3:10,4:4,13:3,14:10,15:3}
V={'v7 arch':(P,R,80,[(-49,-31),(67,101)]),'v7 filled, rests all along':(Pf,Rf,80,[(-49,101)]),'v5':(P5,{0:3,1:1.5,2:3,3:10,4:4,13:4},55,[(4,111)])}
def run(a):
    n,N,h=a; p,r,W,sup=V[n]; o={}; warn=0
    for t,rx,ty in((0,10,61),(1,20,64),(3,40,70)):
        for nm,F in(('weight',0),('weight+push',.5),('pull back',-.3)):
            L=[dict(edge=[[max(rx-6,1),ty],[rx-1.5,ty]],force=[min(F,0)*N,-N])]
            if F>0: L.append(dict(edge=[[rx,ty+1.2],[rx,ty+2.6]],force=[F*N,0]))
            q,_=ss.solve(dict(outline=rnd(p,r),width=W,print=dict(walls=5,infill=.15),loads=L,supports=[dict(edge=[[x0,0],[x1,0]],type='contact',push=[0,1],k=.02,grip=.01) for x0,x1 in sup]),h); o[nm]=max(o.get(nm,(0,)),(round(q['peak_MPa'],1),[round(v) for v in q['at']]))
    return n,N,h,area(p,r)*W/1000,o
if __name__=='__main__':
    J=[(n,1000,1.) for n in V if n!='v5']+[('v7 arch',2000,1.),('v7 arch',3000,1.)]
    with ProcessPoolExecutor(5) as ex:
        for n,N,h,A,o in ex.map(run,J): print(f'{n:28}{N} N  volume {A:.0f} cm3',o)

"""How hard does a falling couch corner hit a v7 wedge? Energy balance; carpet and pad are the only cushions (couch frame and plastic flex left out, so this errs high)."""
import sys; from r7 import *
from scipy.optimize import brentq
F=dict(V6(80),x=[(-52,-28),(64,104)])
for nm,c in(('medium, pad','med10'),('low, pad','low6')):
    cv=padded('ribs p16 bedded',c,3); Ns=np.array([1,25,50,100,200,300,400,600,800,1000,1500,2000,3000,4000,6000,8000]); s=[]
    for N in Ns:
        q=solve(F,cv,float(N),0,15); s.append(q['edge'])
    s=s[0]-np.array(s); E=np.r_[0,np.cumsum((Ns[1:]+Ns[:-1])/2*np.diff(s))]/1000
    print(nm,'sink',dict(zip(Ns.tolist(),s.round(1).tolist())),'monotonic',bool((np.diff(s)>=0).all()))
    for kg in(20,40):
        o={}
        for h in(0,3,10,25):
            f=E-kg*9.81*(h+s)/1000; i=[k for k in range(1,len(Ns)) if f[k]>=0 and f[k-1]<0]
            o[f'{h} mm']=round(float(np.interp(0,[f[i[-1]-1],f[i[-1]]],[Ns[i[-1]-1],Ns[i[-1]]]))) if i else '>8000'
        print('  ',kg,'kg on one wedge, peak N:',o)

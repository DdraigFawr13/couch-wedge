"""Tilt of a rigid wedge on springy carpet that can only push (pressure = k * sink). Front-to-back. mm, N."""
import numpy as np
from scipy.optimize import least_squares
def tilt(x0,x1,W,xl,h,N,F,k):      # base x0..x1; couch edge presses N at xl and pushes F (+x) at height h
    x=np.linspace(x0,x1,801); dx=x[1]-x[0]; c=(x0+x1)/2
    def r(q): p=k*np.clip(q[0]+q[1]*(x-c)/50,0,None)*W*dx; return [p.sum()-N,((p*(x-c)).sum()-N*(xl-c)-F*h)/50]
    s=least_squares(r,[N/(k*W*(x1-x0)),0.],x_scale=[1,1]); a=s.x; sink=np.clip(a[0]+a[1]*(x-c)/50,0,None)
    return dict(ok=max(abs(np.array(s.fun)))<.01*N,deg=np.degrees(np.arctan(a[1]/50)),touch=(sink>0).mean(),maxsink=sink.max())
print('check, centred load, k=.01: sink should be',round(200/(.01*100*50),2),tilt(0,100,50,50,60,200,0,.01))
D={'first (140 long)':(6,134,70,40,63.5),'v5 (115 long)':(3,113,55,15,64),'idea: foot 50 mm under couch':(-50,100,70,15,64),'idea: 60 under, 90 behind, 80 wide':(-60,100,80,15,64)}
for k in(.004,.008,.016):
    print('\ncarpet stiffness',k,'N/mm3')
    for n,d in D.items():
        o=[]
        for push in(0,.25,.5): t=tilt(*d,200,200*push,k); o.append(f"push {push}: {t['deg']:+.1f} deg, {100*t['touch']:.0f}% touching, sink {t['maxsink']:.1f}{'' if t['ok'] else ' ?'}")
        print(f'{n:36}',' | '.join(o))

"""Rocking of a rigid wedge on simulated carpet. Free to sink, pitch (front to back) and roll (side to side). Units mm, N, MPa."""
import numpy as np,json,itertools
from scipy.optimize import least_squares
C=json.load(open('curve.json')); PK=np.array(sorted(map(float,C['ribs p16']['med10'])))/6325
def curve(base,c):
    y=np.minimum.accumulate(np.array([C[base][c][str(int(round(p*6325)))] for p in PK])-1e-3*np.arange(len(PK))); top=y[0]+.05
    return np.r_[0,PK,PK[-1]+3][::-1],np.r_[top,y,y[-1]-1.5][::-1],top     # past the last point the backing is hard
def solve(d,cv,N,F,xl,zl=0,Fz=0,h=64):
    P,Y,top=cv; g=d.get('g',4.); x=np.concatenate([np.arange(a+g/2,b,g) for a,b in d['x']]); z=np.arange(-d['W']/2+g/2,d['W']/2,g); X,Z=np.meshgrid(x,z,indexing='ij'); c=(d['x'][0][0]+d['x'][-1][1])/2; X=X-c; xc=xl-c; S=60.
    dY=np.diff(Y); m=np.diff(P)/dY; E0=np.r_[0,np.cumsum((P[1:]+P[:-1])/2*dY)]; ET=E0[-1]      # stored energy from the free height down
    def en(H):
        k=np.clip(np.searchsorted(Y,H)-1,0,len(Y)-2); t=np.clip(H,Y[0],Y[-1])-Y[k]; p=np.where(H<Y[-1],P[k]+m[k]*t,0); e=np.where(H<Y[-1],ET-(E0[k]+P[k]*t+m[k]*t*t/2),0); return e,p,np.where(H<Y[-1],m[k],0)
    def f(q):
        y,a,b=q; e,p,s=en(y-a*X-b*Z); A=g*g; M=N*xc+F*h; R=N*zl+Fz*h
        U=e.sum()*A+N*(y-a*xc-b*zl)-F*h*a-Fz*h*b-N*h*(a*a+b*b)/2
        G=np.array([N-p.sum()*A,(p*X).sum()*A-M-N*h*a,(p*Z).sum()*A-R-N*h*b]); w=-s*A
        K=np.array([[w.sum(),-(w*X).sum(),-(w*Z).sum()],[0,(w*X*X).sum()-N*h,(w*X*Z).sum()],[0,0,(w*Z*Z).sum()-N*h]]); return U,G,K+np.triu(K,1).T
    D=np.array([1,S,S]); ok=False; best=None
    for q0 in([top-1.,0,0],[top-7,0,0],[7.,0,0]):
        q=np.array(q0,float); lam=1e-3; U,G,K=f(q)
        for _ in range(400):
            if abs(G/D/N).max()<1e-5 or abs(q[1:]).max()>.5: break
            Ks=K/np.outer(D,D); w,V=np.linalg.eigh(Ks); st=-V@((V.T@(G/D))/(np.abs(w)+lam*max(1,abs(w).max())))/D
            st*=min(1,.8/max(1e-9,abs(st*D).max())); n=f(q+st)
            if n[0]<U+1e-9*abs(U): q=q+st; U,G,K=n; lam=max(lam/4,1e-12)
            else: lam=min(lam*6,1e6)
        good=abs(G/D/N).max()<2e-3 and abs(q[1:]).max()<.45
        if good: ok=True; best=q; break
        best=q
    q=np.array([best[0],best[1]*S,best[2]*S]); hgt=best[0]-best[1]*X-best[2]*Z
    if not ok: return dict(pitch=99.*np.sign(best[1] or 1) if abs(best[1])>.44 else np.nan,roll=0,touch=0,y=0,edge=0)
    return dict(pitch=np.degrees(np.arctan(q[1]/S)),roll=np.degrees(np.arctan(q[2]/S)),touch=float((np.interp(hgt,Y,P,right=0)>1e-5).mean()),y=q[0],edge=q[0]-q[1]/S*xc)
def seat(d,gap): k=max(i for i in range(d['n']) if d['low']+i*d['rise']<gap+d['rise']-1e-6); return k
def cycle(d,c,gap=63.5,loads=(100,200,400,800),push=(0,.2,.4)):
    cv=curve(d.get('base','ribs p16'),c); k=seat(d,gap); r0=d.get('s0',0)+k*d['run']; o=[]
    for N,f in itertools.product(loads,push):
        for xl in(r0,r0+d['run']): o.append((N,f,xl,solve(d,cv,N,f*N,xl,h=d['low']+k*d['rise'])))
    # a level couch rests on whichever end of the tread is higher: riser side when the nose sinks, nose side when the back sinks
    use=[q for q in o if (q[3]['pitch']<=0)==(q[2]>r0) or abs(q[3]['pitch'])<.15] or o
    p=[q[3]['pitch'] for q in use]; return dict(rock=max(p)-min(p),lo=min(p),hi=max(p),touch=min(q[3]['touch'] for q in use))
V1=dict(x=[(6,134)],W=70,low=57.5,rise=1.5,run=9,n=12,base='v4'); V5=dict(x=[(3,113)],W=55,low=61,rise=3,run=10,n=4)
if __name__=='__main__':
    # known answer: a centred load must not tilt
    s=solve(dict(x=[(0,100)],W=60),curve('ribs p16','med10'),300,0,50); print('centred load:',{k:round(float(v),2) for k,v in s.items()})
    for n,d in(('first design',V1),('v5',V5)):
        for c in('low6','med10','plush15'):
            r=cycle(d,c); print(f'{n:13}{c:8} rock {r["rock"]:5.1f} deg ({r["lo"]:+.1f} to {r["hi"]:+.1f}), least touching {100*r["touch"]:.0f}%')

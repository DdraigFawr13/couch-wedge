"""Stress maps for the infographic: tall arch (v7), low arch (v8), filled middle. Same loads, 0.5 mm mesh, one colour scale 0-20 MPa."""
from solid_vs_arch import *; import numpy as np
from PIL import Image
a=lambda **k: shape(A=-52,a1=-28,b0=64,B=104,**k)
P8,R8=a(fx=-24,bx=76,root=22,arch=18,sl=40,sr=26); Pg=[P8[0]]+P8[5:]
S={'tall':(P,R,[(-49,-31),(67,101)]),'low':(P8,R8,[(-49,-31),(67,101)]),'filled':(Pg,Rf,[(-49,101)])}
C=np.array([[255,243,205],[255,198,41],[240,120,40],[190,40,30],[90,10,20]],float)
def go(n):
    p,r,sup=S[n]; pk=0; mp=None
    for t,rx,ty in((0,10,61),(1,20,64),(3,40,70)):
        for F in(0,.5,-.3):
            L=[dict(edge=[[max(rx-6,1),ty],[rx-1.5,ty]],force=[min(F,0)*1000,-1000])]
            if F>0: L.append(dict(edge=[[rx,ty+1.2],[rx,ty+2.6]],force=[F*1000,0]))
            q,m=ss.solve(dict(outline=rnd(p,r),width=80,print=dict(walls=5,infill=.15),loads=L,supports=[dict(edge=[[x0,0],[x1,0]],type='contact',push=[0,1],k=.02,grip=.01) for x0,x1 in sup]),.5)
            pk=max(pk,q['peak_MPa'])
            if t==1 and F==-.3: mp=m; one=q['peak_MPa']
    sol,I,J,vm=mp; H=np.full(sol.shape,np.nan); H[I,J]=vm; return n,pk,one,H
if __name__=='__main__':
    with ProcessPoolExecutor(3) as ex:
        for n,pk,one,H in ex.map(go,S):
            print(n,'peak all cases',round(pk,1),'this picture',round(one,1),H.shape,flush=True)
            G=H if H.shape[1]>H.shape[0] else H.T; G=G[::-1]; t=np.clip(np.nan_to_num(G)/20,0,1)*4; k=np.minimum(t.astype(int),3); c=C[k]+(C[k+1]-C[k])*(t-k)[...,None]
            Image.fromarray(np.dstack([c,np.where(np.isnan(G),0,255)]).astype('uint8')).resize((G.shape[1]*2,G.shape[0]*2),Image.LANCZOS).save(f'map_{n}.png')

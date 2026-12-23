"""Scoring for the couch wedge: hold over a RANGE of conditions, stress, mass. Estimates, not tests."""
import math, numpy as np
def inside(pts,X,Y):
    r=np.zeros(X.shape,bool)
    for (x0,y0),(x1,y1) in zip(pts,pts[1:]+pts[:1]):
        if y0!=y1: r^=((y0>Y)!=(y1>Y))&(X<(x1-x0)*(Y-y0)/(y1-y0)+x0)
    return r
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import spsolve
TH,TB,TIP=7,8,1.2; GAPS=(60,62,63.5,65,67,69,70); RADII=(3,5,8); E=2600.; NU=.35
def profile(p):
    lo,ri,ru,n=p['low'],p['rise'],p['run'],p['n']; e=n*ru; top=lo+n*ri; C=p.get('C',6); T=p.get('toe',C)
    if 'back' in p: L=p['back'][-1][0]; back=[tuple(q) for q in reversed(p['back'])]
    elif 'foot' in p: a,L,h=p['foot']; back=[(L,h),(a,top)]
    else: L=e+p['tail']; back=[(L,top-C),(L-C,top)]
    base=[(C,0)]+[tuple(q) for q in p.get('arch',[])]+[(L-T,0),(L,T)]
    pts=base+back+[(e,top)]
    for k in reversed(range(n)): pts+=[((k+1)*ru,lo+k*ri),(k*ru if k else C,lo+k*ri)]
    return pts+[(0,lo-C),(0,C)],L,top
def cols(p,L):
    C=p.get('C',6);T=p.get('toe',C)
    if 'cols' in p: return p['cols']
    xs=[];x=7
    while x+TB<=L-T: xs.append(x); x+=p['px']
    if p.get('anchor'): d=int(L-T-TB-xs[-1]); xs=[q+d for q in xs]
    return xs
def seat(p,g):   # push in as far as it goes, lifting by less than one rise
    k=max((i for i in range(p['n']) if p['low']+i*p['rise']<g+p['rise']-1e-6),default=None)
    if k is None or p['low']+k*p['rise']<g-1e-6: return None
    return k
def hold(p):
    _,L,_=profile(p); o=cols(p,L)[-1]+TB; rows={}
    for g in GAPS:
        k=seat(p,g)
        if k is None: rows[g]=(0,0);continue
        rx=(k+1)*p['run']; tip=(o-rx)/(p['low']+(k+1)*p['rise'])
        rows[g]=(tip,rx)
    cl={r:(math.tan(math.acos(1-p['rise']/r)) if p['rise']<r else 9) for r in RADII}
    k=seat(p,63.5)
    return dict(nominal=round(min(rows[63.5][0],cl[5]),2),worst=round(min(min(v[0] for v in rows.values()),cl[8]),2),
      tip_worst=round(min(v[0] for v in rows.values()),2),climb_worst=round(cl[8],2),
      sticks_out=round(L-rows[63.5][1]),max_lift=p['rise'])
def fea(p,g=63.5,N=1000.,F=500.,walls=4,infill=.15,beam=None):
    W=p['W']; wt=.42+.45*(walls-1)
    if beam: nx,ny=beam; solid=np.ones((nx,ny),bool); t=np.full((nx,ny),float(W))
    else:
        pts,L,top=profile(p); nx,ny=int(math.ceil(L)),int(math.ceil(top))
        X,Y=np.meshgrid(np.arange(nx)+.5,np.arange(ny)+.5,indexing='ij')
        solid=inside(pts,X,Y)
        if p.get('hole'): solid&=(X-p['hole'][0])**2+(Y-p['hole'][1])**2>p['hole'][2]**2
        from scipy.ndimage import distance_transform_edt as edt
        d=edt(np.pad(solid,1))[1:-1,1:-1]; frac=np.clip(wt-(d-1),0,1)
        inner=1.6+(W-1.6)*.3*infill; t=frac*W+(1-frac)*inner
    id_=lambda i,j:i*(ny+1)+j
    a=1/math.sqrt(3); D=E/(1-NU**2)*np.array([[1,NU,0],[NU,1,0],[0,0,(1-NU)/2]])
    def B(s,u):
        dn=np.array([[-(1-u),(1-u),(1+u),-(1+u)],[-(1-s),-(1+s),(1+s),(1-s)]])/2; b=np.zeros((3,8));b[0,::2]=dn[0];b[1,1::2]=dn[1];b[2,::2]=dn[1];b[2,1::2]=dn[0];return b
    # incompatible-free bilinear quad, fine at 1 mm
    ke=sum(B(s,u).T@D@B(s,u) for s in(-a,a) for u in(-a,a))/4
    I,J=np.nonzero(solid); n=np.c_[id_(I,J),id_(I+1,J),id_(I+1,J+1),id_(I,J+1)]
    dof=np.empty((len(I),8),int);dof[:,::2]=2*n;dof[:,1::2]=2*n+1
    v=(ke.ravel()[None]*t[I,J][:,None]).ravel(); nd=2*(nx+1)*(ny+1)
    K=coo_matrix((v,(np.repeat(dof,8,1).ravel(),np.tile(dof,(1,8)).ravel())),shape=(nd,nd)).tocsr()
    f=np.zeros(nd); used=np.zeros(nd,bool);used[dof.ravel()]=1
    if beam:
        for j in range(ny+1): f[2*id_(nx,j)+1]=-N/(ny+1)
        fix=np.zeros(nd);fix[[2*id_(0,j)+c for j in range(ny+1) for c in(0,1)]]=1e12
        x=spsolve((K+diags(fix)).tocsc(),f); return -x[2*id_(nx,ny//2)+1]
    k=seat(p,g); ru=p['run']; rx=(k+1)*ru
    topj=lambda i:np.nonzero(solid[i])[0].max()+1
    xs=range(int(k*ru)+1,max(int(rx-5),int(k*ru)+2)+1)
    for i in xs: f[2*id_(i,topj(min(i,nx-1)))+1]-=N/len(xs)
    js=range(topj(int(rx)-1),topj(int(rx))+1)
    for j in js: f[2*id_(int(rx),j)]+=F/len(js)
    bn=[i for i in range(nx+1) if (i<nx and solid[i,0]) or (i>0 and solid[i-1,0])]; act=set(bn)
    for _ in range(25):
        s=np.zeros(nd); s[~used]=1.
        for i in act: s[2*id_(i,0)+1]=.1*W; s[2*id_(i,0)]=.05*W
        x=spsolve((K+diags(s)).tocsc(),f); new={i for i in bn if x[2*id_(i,0)+1]<0}
        if new==act: break
        act=new
    e=x[dof]@B(0,0).T; sg=e@D.T; vm=np.sqrt(sg[:,0]**2-sg[:,0]*sg[:,1]+sg[:,1]**2+3*sg[:,2]**2)
    far=np.abs(I+.5-rx)+np.abs(J+.5-(p['low']+k*p['rise']))>4
    return dict(stress=round(float(np.percentile(vm[far],99.8)),1),carpet_kpa=round(float(max(-x[2*id_(i,0)+1] for i in act))*100),grip_len=len(act),at=[(int(I[q]),int(J[q])) for q in np.nonzero(far)[0][np.argsort(-vm[far])[[5,15,30]]]])
if __name__=='__main__':
    b=fea(dict(W=10),N=100,beam=(100,10)); th=100*100**3/(3*E*10*10**3/12)+1.2*100*100/(E/(2*(1+NU))*100)
    print('beam check: model',round(b,3),'mm, textbook',round(th,3),'mm')
    from refine import V
    for n in('v1','c3-final'):
        p=V[n]; print(n,hold(p),{g:fea(p,g) for g in(60,63.5,70)})
        print({g:round((cols(p,profile(p)[1])[-1]+TB-(seat(p,g)+1)*p['run'])/(p['low']+(seat(p,g)+1)*p['rise']),2) for g in GAPS if seat(p,g) is not None})

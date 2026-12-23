"""Edge experiment. Stress runs are deterministic, so instead of repeats each option is solved on 3 meshes and at 3 gaps."""
import json,math,subprocess,sys,os
from concurrent.futures import ThreadPoolExecutor
TOOL=os.path.expanduser('~/.claude/skills/refine-design/scripts')
sys.path.insert(0,TOOL); import section_stress as ss
def rnd(pts,rad):   # rad: {index: radius}; returns outline with arcs as short chords
    out=[]
    for i,q in enumerate(pts):
        r=rad.get(i,0)
        if not r: out.append(q); continue
        a,b=pts[i-1],pts[(i+1)%len(pts)]; u=[(a[0]-q[0]),(a[1]-q[1])]; v=[(b[0]-q[0]),(b[1]-q[1])]; lu,lv=math.hypot(*u),math.hypot(*v); u=[c/lu for c in u]; v=[c/lv for c in v]
        th=math.acos(max(-1,min(1,u[0]*v[0]+u[1]*v[1]))); d=r/math.tan(th/2); assert d<=min(lu,lv)+1e-6,(i,r,d,lu,lv)
        bis=[u[0]+v[0],u[1]+v[1]]; lb=math.hypot(*bis); h=r/math.sin(th/2); c=[q[0]+bis[0]/lb*h,q[1]+bis[1]/lb*h]
        p0=[q[0]+u[0]*d,q[1]+u[1]*d]; p1=[q[0]+v[0]*d,q[1]+v[1]*d]; a0=math.atan2(p0[1]-c[1],p0[0]-c[0]); da=(math.atan2(p1[1]-c[1],p1[0]-c[0])-a0+math.pi)%(2*math.pi)-math.pi; n=max(3,int(abs(da)/.12))
        out+=[[c[0]+r*math.cos(a0+da*k/n),c[1]+r*math.sin(a0+da*k/n)] for k in range(n+1)]
    return out
# v4 outline without its small bevels, corners in order
P=[[0,0],[115,0],[115,8],[66,16],[48,73],[40,73]]+[q for k in (3,2,1,0) for q in ([(k+1)*10,61+3*k],[k*10,61+3*k])]
P=[p for i,p in enumerate(P) if i==0 or p!=P[i-1]]
P=[[0,0],[115,0],[115,8],[66,16],[48,73],[40,73],[40,70],[30,70],[30,67],[20,67],[20,64],[10,64],[10,61],[0,61]]
HEEL,TOPBACK,INNER,NOSE=3,4,[6,8,10,12],[5,7,9,11]
def case(o):
    name,rad,h=o; res=[]
    for tread,rx,ty in ((0,10,61),(1,20,64),(3,40,70)):
        s=dict(outline=rnd(P,rad),width=55,print=dict(walls=5,infill=.15),loads=[dict(edge=[[max(rx-6,1),ty],[rx-1.5,ty]],force=[0,-1000]),dict(edge=[[rx,ty+1.2],[rx,ty+2.6]],force=[500,0])],supports=[dict(edge=[[4,0],[111,0]],type='contact',push=[0,1],k=.1,grip=.05)])
        a,_=ss.solve(s,h); res.append((a['peak_MPa'],a['at']))
    return name,h,max(res)
O={'sharp':{},'heel R4':{HEEL:4},'heel R10':{HEEL:10},'heel R20':{HEEL:20},'steps R1':{i:1 for i in INNER[:3]},'heel R20 + outer':{HEEL:20,TOPBACK:4,2:3,1:3,0:3,13:4},'heel R20 + outer + steps R1':{HEEL:20,TOPBACK:4,2:3,1:3,0:3,13:4,**{i:1 for i in INNER[:3]}}}
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(6) as ex: R=list(ex.map(case,[(n,r,h) for h in(.35,.5,1.) for n,r in O.items()]))
    for n in O: print(n.ljust(30),{h:v for m,h,v in R if m==n})
    for q in(0,.5,1,2): print('nose radius',q,'hold at couch edge radius 3/5/8:',[round(math.tan(math.acos(1-3/(r+q))),2) if r+q>3 else 'catches' for r in(3,5,8)])

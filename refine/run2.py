import json,os,subprocess,sys,math
from concurrent.futures import ThreadPoolExecutor
from model import *
from refine import SC,BS,V
def zrows(W,z0,pz): return int((W-1-TB-z0)//pz)+1
def build(name,p):
    pts,L,top=profile(p); W=p['W']; cm=[]; c=lambda q,**k: cm.append(dict(command=q,params=k))
    c('sketch.create',plane='XY',name='Profile'); c('sketch.line',points=[list(map(float,q)) for q in pts],closed=True)
    A=abs(sum(pts[i-1][0]*pts[i][1]-pts[i][0]*pts[i-1][1] for i in range(len(pts))))/2
    if p.get('hole'):
        x,y,r=p['hole']; c('sketch.circle.center',center=[x,y],radius=r); A-=math.pi*r*r
    c('sketch.finish'); c('solid.extrude',distance=W,name='Wedge',body_name='CouchWedge',operation='new')
    nt=0
    for i,x in enumerate(cols(p,L)):
        z0=1 if i%2==0 else 1+p['pz']/2; cz=zrows(W,z0,p['pz']); nt+=cz; nm=f'Spike{i+1}'
        for s,y,q in (('a',0,[x,z0,x+TB,z0+TB]),('b',-TH,[x+TB-TIP,z0+TB-TIP,x+TB,z0+TB])):
            c('sketch.create',plane=dict(origin=[0,y,0],x_dir=[1,0,0],y_dir=[0,0,1]),name=nm+s)
            c('sketch.line',points=[[q[0],q[1]],[q[2],q[1]],[q[2],q[3]],[q[0],q[3]]],closed=True); c('sketch.finish')
        c('solid.loft',sections=[dict(sketch=nm+'a'),dict(sketch=nm+'b')],operation='join',name=nm)
        c('solid.pattern.rectangular',features=[nm],dir1=[0,0,1],count1=cz,spacing1=p['pz'],name=nm+' row')
    json.dump(dict(commands=cm),open(name+'.json','w'))
    return dict(L=L,vol=A*W+nt*TH/3*(TB*TB+TIP*TIP+TB*TIP),teeth=nt)
def run(name,p,copies=1):
    w,i,lh=p.get('walls',4),p.get('infill',15),p.get('lh',.2)
    m=build(name,p); os.makedirs(name,exist_ok=True)
    r=subprocess.run([SC,'run',name+'.json','--quiet','--save',name+'.sc','--out',name+'.step','--out',name+'.stl','--flat-faces','compact'],capture_output=True,text=True)
    if r.returncode: return name,dict(FAIL=r.stderr[-500:])
    b=json.loads(subprocess.run([SC,'eval',name+'.sc'],capture_output=True,text=True).stdout)['bodies']
    ok=len(b)==1 and b[0]['closed'] and abs(b[0]['volume_mm3']-m['vol'])<1 and abs(b[0]['bbox']['max'][0]-m['L'])<.01
    pr=json.load(open('../slicer/cubic15/process.json')); pr.update(wall_loops=str(w),sparse_infill_density=f'{i}%',layer_height=str(lh)); json.dump(pr,open(name+'/process.json','w'))
    subprocess.run([BS,'--load-settings',f'../slicer/machine.json;{name}/process.json','--load-filaments','../slicer/filament.json','--curr-bed-type','High Temp Plate','--arrange','1','--orient','0','--slice','0','--outputdir',os.path.abspath(name),'--export-3mf',name+'.3mf']+[name+'.stl']*copies,capture_output=True)
    q=json.load(open(name+'/result.json')); t=q['sliced_plates'][0]
    out=dict(ok=ok,slice=q['error_string'],warn=t.get('warning_message'),g=round(t['filaments'][0]['total_used_g'],1),h=round(t['main_predication']/3600,2),teeth=m['teeth'])
    out.update(hold(p)); out['stress']=max(fea(p,g,walls=w,infill=i/100)['stress'] for g in(60,63.5,70))
    subprocess.run([SC,'snapshot',name+'.sc','--out',name+'.png','--view','top','--no-axes','--no-grid','--width','600','--height','400'],capture_output=True)
    return name,out
def go(d,f):
    with ThreadPoolExecutor(3) as ex: res=dict(ex.map(lambda k:run(*k),d.items()))
    for k,v in res.items(): print(k,v)
    json.dump(dict(designs=d,results=res),open(f,'w'),indent=1); return res
if __name__=='__main__':
    S=dict(low=59,rise=3,run=10,n=5,W=55,toe=3,px=16,pz=15,anchor=1)
    go({'cycle1':V['c3-final'],
     'r2-steep-straight':dict(S,back=[(58,74),(125,12)],hole=(70,30,11)),
     'r2-steep-lowfoot':dict(S,back=[(58,74),(84,30),(125,12)]),
     'r2-lowfoot-arch':dict(S,back=[(58,74),(84,30),(125,12)],arch=[(34,0),(42,8),(78,8),(86,0)],cols=[8,24,88,101,114]),
     'r2-steep-narrow':dict(S,W=45,pz=16,back=[(58,74),(84,30),(125,12)])},'round2.json')

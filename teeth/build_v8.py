import json,subprocess,os,math
SC=os.environ['LOCALAPPDATA']+r'\ArtCraft Launcher\apps\solidcraft\solidcraft-cli.exe'; BS=r'C:\Program Files\Bambu Studio\bambu-studio.exe'
from edges import rnd
from v6 import shape
P,R=shape(A=-52,a1=-28,b0=64,B=104,fx=-24,bx=76,root=22,arch=18,sl=40,sr=26)   # round 8 shape 's'
W=80.; CH=.5; cm=[]; c=lambda q,**k: cm.append(dict(command=q,params=k))
# body and ribs are ONE outline, so the edge bevel runs unbroken round everything (ribs added after the bevel left hooks and ledges)
xs=[-52.,-36.,64.,80.,96.]; rib=lambda x:[[x,0.],[x+6.8,-7.],[x+8,-7.],[x+8,0.]]
B=[q for x in xs[:2] for q in rib(x)]+[P[2],P[3]]+[q for x in xs[2:] for q in rib(x)][:-1]; k0=len(B)
R={(k-6+k0 if k>=6 else {2:8,3:9}[k]):r for k,r in R.items() if k>=6 or k in(2,3)}; P=B+P[6:]
c('sketch.create',plane='XY',name='Profile'); c('sketch.line',points=[list(map(float,q)) for q in P],closed=True); c('sketch.finish')
c('solid.extrude',distance=W,name='Wedge',body_name='CouchWedge',operation='new')
for i,r in R.items(): c('solid.fillet',edges=[[*map(float,P[i]),W/2]],radius=r,name=f'Round {i}')
def mids():
    n=len(P); o=[]
    for i in range(n):
        a,b=P[i],P[(i+1)%n]; L=math.dist(a,b)
        def cut(k):
            if k not in R: return 0
            p,q,r=P[k-1],P[k],P[(k+1)%n]; u=[(p[t]-q[t])/math.dist(p,q) for t in(0,1)]; v=[(r[t]-q[t])/math.dist(r,q) for t in(0,1)]; return R[k]/math.tan(math.acos(u[0]*v[0]+u[1]*v[1])/2)
        m=(cut(i)+L-cut((i+1)%n))/2/L; o.append([a[0]+(b[0]-a[0])*m,a[1]+(b[1]-a[1])*m])
    return o
for z,n_ in((W,'Top edge'),(0.,'Bed edge')): c('solid.chamfer',edges=[[*m,z] for m in mids()],distance=CH,name=n_)
json.dump(dict(commands=cm),open('couch-wedge-v8.json','w'))
n='couch-wedge-v8'
r=subprocess.run([SC,'run',n+'.json','--quiet','--save',n+'.sc','--out',n+'.step','--out',n+'.stl','--flat-faces','compact'],capture_output=True,text=True)
if r.returncode: raise SystemExit(r.stderr[-1500:])
b=json.loads(subprocess.run([SC,'eval',n+'.sc'],capture_output=True,text=True).stdout)['bodies']
o=rnd([list(q) for q in P],R); A=abs(sum(o[i-1][0]*o[i][1]-o[i][0]*o[i-1][1] for i in range(len(o))))/2; per=sum(math.dist(o[i-1],o[i]) for i in range(len(o)))
print('bodies',len(b),'closed',b[0]['closed'],b[0]['bbox'],'vol',round(b[0]['volume_mm3']),'expected about',round(A*W-per*CH**2))
pr=json.load(open('../slicer/cubic15/process.json')); pr.update(wall_loops='5',sparse_infill_density='15%',layer_height='0.2'); json.dump(pr,open('process8.json','w'))
ps=[]
for k in(1,2):
    os.makedirs(f'slice8_{k}',exist_ok=True)
    ps.append((k,subprocess.Popen([BS,'--load-settings','../slicer/machine.json;process8.json','--load-filaments','../slicer/filament.json','--curr-bed-type','High Temp Plate','--arrange','1','--orient','0','--slice','0','--outputdir',os.path.abspath(f'slice8_{k}'),'--export-3mf',f'{n}-{"pair" if k==2 else "one"}.3mf']+[n+'.stl']*k,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)))
for k,p in ps:
    p.wait(); q=json.load(open(f'slice8_{k}/result.json')); t=q['sliced_plates'][0]; print(k,'part(s):',q['error_string'],t.get('warning_message'),round(t['filaments'][0]['total_used_g'],1),'g',round(t['main_predication']/3600,2),'h')

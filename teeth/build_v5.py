import json,subprocess,os,math
SC=os.environ['LOCALAPPDATA']+r'\ArtCraft Launcher\apps\solidcraft\solidcraft-cli.exe'; BS=r'C:\Program Files\Bambu Studio\bambu-studio.exe'
from edges import P,rnd
W=55.; cm=[]; c=lambda q,**k: cm.append(dict(command=q,params=k))
R={0:3,1:1.5,2:3,3:10,4:4,13:4}   # corner index: radius. Step noses and step corners stay sharp on purpose.
c('sketch.create',plane='XY',name='Profile'); c('sketch.line',points=[list(map(float,q)) for q in P],closed=True); c('sketch.finish')
c('solid.extrude',distance=W,name='Wedge',body_name='CouchWedge',operation='new')
for i,r in R.items(): c('solid.fillet',edges=[[*map(float,P[i]),W/2]],radius=r,name=f'Round {i}')
# hand edges: 1 mm chamfer round both side faces, over every smooth run of the outline
c('solid.chamfer',edges=[[90.,0.,W]],distance=1,name='Top edge'); c('solid.chamfer',edges=[[90.,0.,0.]],distance=1,name='Bed edge')
xs=[9.+16*i for i in range(7)]
c('sketch.create',plane='XY',name='Ribs')
for x in xs: c('sketch.line',points=[[x,0.],[x+6.8,-7.],[x+8,-7.],[x+8,1.],[x,1.]],closed=True)
c('sketch.finish'); c('solid.extrude',distance=W,name='Carpet ribs',operation='join')
json.dump(dict(commands=cm),open('couch-wedge-v5.json','w'))
n='couch-wedge-v5'
r=subprocess.run([SC,'run',n+'.json','--quiet','--save',n+'.sc','--out',n+'.step','--out',n+'.stl','--flat-faces','compact'],capture_output=True,text=True)
if r.returncode: raise SystemExit(r.stderr[-1500:])
b=json.loads(subprocess.run([SC,'eval',n+'.sc'],capture_output=True,text=True).stdout)['bodies']
o=rnd([list(q) for q in P],R); A=abs(sum(o[i-1][0]*o[i][1]-o[i][0]*o[i-1][1] for i in range(len(o))))/2; per=sum(math.dist(o[i-1],o[i]) for i in range(len(o)))
print('bodies',len(b),'closed',b[0]['closed'],b[0]['bbox'],'vol',round(b[0]['volume_mm3']),'expected about',round(A*W+7*W*28-per*1.0*.8))
pr=json.load(open('../slicer/cubic15/process.json')); pr.update(wall_loops='5',sparse_infill_density='15%',layer_height='0.2'); json.dump(pr,open('process.json','w'))
ps=[]
for k in(1,2):
    os.makedirs(f'slice{k}',exist_ok=True)
    ps.append((k,subprocess.Popen([BS,'--load-settings','../slicer/machine.json;process.json','--load-filaments','../slicer/filament.json','--curr-bed-type','High Temp Plate','--arrange','1','--orient','0','--slice','0','--outputdir',os.path.abspath(f'slice{k}'),'--export-3mf',f'{n}-{"pair" if k==2 else "one"}.3mf']+[n+'.stl']*k,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)))
for k,p in ps:
    p.wait(); q=json.load(open(f'slice{k}/result.json')); t=q['sliced_plates'][0]; print(k,'part(s):',q['error_string'],t.get('warning_message'),round(t['filaments'][0]['total_used_g'],1),'g',round(t['main_predication']/3600,2),'h')
V=[('side','top'),('a','iso')]

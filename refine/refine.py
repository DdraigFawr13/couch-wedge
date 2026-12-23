import json,math,os,subprocess,sys
from concurrent.futures import ThreadPoolExecutor
SC=os.environ['LOCALAPPDATA']+r'\ArtCraft Launcher\apps\solidcraft\solidcraft-cli.exe'
BS=r'C:\Program Files\Bambu Studio\bambu-studio.exe'
TH,TB,TIP,C,GAP,EDGE_R=7,8,1.2,6,63.5,5.0
V={ # low,rise,run,steps, width, tail or foot, px=x pitch of columns, pz=z pitch
'v1':dict(low=57.5,rise=1.5,run=9,n=12,W=70,tail=32,px=13,pz=10,hole=(122,38,12)),
'c1-windows':dict(low=57.5,rise=1.5,run=9,n=12,W=70,tail=32,px=13,pz=10,hole=(122,38,12),win=[(12,12,38,48),(46,12,72,54),(80,12,102,58)]),
'c1-trim':dict(low=59,rise=1.5,run=9,n=10,W=55,tail=28,px=13,pz=10,hole=(103,38,11)),
'c2-steps':dict(low=59,rise=2.5,run=12,n=6,W=55,tail=36,px=13,pz=10,hole=(90,38,11)),
'c2-steps-spikes':dict(low=59,rise=2.5,run=12,n=6,W=55,tail=36,px=16,pz=15,hole=(90,38,11)),
'c3-final':dict(low=59,rise=2.5,run=12,n=6,W=55,foot=(84,130,15),px=16,pz=15,hole=(98,28,11),anchor=1),
'c3-foot':dict(low=59,rise=2.5,run=12,n=6,W=55,foot=(84,130,15),px=16,pz=15,hole=(98,28,11)),
}
def build(name,p):
    lo,ri,ru,n,W=p['low'],p['rise'],p['run'],p['n'],p['W']; e=n*ru; top=lo+n*ri
    if 'foot' in p:
        a,L,h=p['foot']; pts=[[C,0],[L-C,0],[L,C],[L,h],[a,top],[e,top]]
    else:
        L=e+p['tail']; pts=[[C,0],[L-C,0],[L,C],[L,top-C],[L-C,top],[e,top]]
    for k in reversed(range(n)): pts+=[[(k+1)*ru,lo+k*ri],[k*ru if k else C,lo+k*ri]]
    pts+=[[0,lo-C],[0,C]]
    cm=[]; c=lambda q,**k: cm.append(dict(command=q,params=k))
    c('sketch.create',plane='XY',name='Profile'); c('sketch.line',points=pts,closed=True)
    hx,hy,r=p['hole']; c('sketch.circle.center',center=[hx,hy],radius=r)
    for x0,y0,x1,y1 in p.get('win',[]): c('sketch.line',points=[[x0,y0],[x1,y0],[x1,y1],[x0,y1]],closed=True)
    c('sketch.finish'); c('solid.extrude',distance=W,name='Wedge',body_name='CouchWedge',operation='new')
    cols=[]; x=7
    while x+TB<=L-C: cols.append(x); x+=p['px']
    if p.get('anchor'): d=int(L-C-TB-cols[-1]); cols=[q+d for q in cols]
    nt=0
    for g,(x,z0) in enumerate(((cols[0],1),(cols[1],1+p['pz']/2))):
        cx=len(cols[g::2]); cz=int((W-1-TB-z0)//p['pz'])+1; nt+=cx*cz; nm='Tooth'+'AB'[g]
        for s,y,q in (('a',0,[x,z0,x+TB,z0+TB]),('b',-TH,[x+TB-TIP,z0+TB-TIP,x+TB,z0+TB])):
            c('sketch.create',plane=dict(origin=[0,y,0],x_dir=[1,0,0],y_dir=[0,0,1]),name=nm+s)
            c('sketch.line',points=[[q[0],q[1]],[q[2],q[1]],[q[2],q[3]],[q[0],q[3]]],closed=True); c('sketch.finish')
        c('solid.loft',sections=[dict(sketch=nm+'a'),dict(sketch=nm+'b')],operation='join',name=nm)
        c('solid.pattern.rectangular',features=[nm],dir1=[1,0,0],count1=cx,spacing1=2*p['px'],dir2=[0,0,1],count2=cz,spacing2=p['pz'],name=nm+'s')
    json.dump(dict(commands=cm),open(name+'.json','w'))
    A=abs(sum(pts[i-1][0]*pts[i][1]-pts[i][0]*pts[i-1][1] for i in range(len(pts))))/2-math.pi*r*r-sum((d-a)*(f-b) for a,b,d,f in p.get('win',[]))
    vol=A*W+nt*TH/3*(TB*TB+TIP*TIP+TB*TIP)
    k=max(i for i in range(n) if lo+i*ri<=GAP+ri-1e-6)      # highest tread reached after lifting by < one rise
    rx=(k+1)*ru; outer=cols[-1]+TB
    climb=math.tan(math.acos(1-ri/EDGE_R)); tip=(outer-rx)/(lo+(k+1)*ri)
    return dict(L=L,W=W,top=top,vol=vol,teeth=nt,climb=round(climb,2),tip=round(tip,2),lift=lo+k*ri-GAP,mmsq=round(100/(nt*TIP*TIP),2))
def run(name):
    m=build(name,V[name]); os.makedirs(name,exist_ok=True)
    r=subprocess.run([SC,'run',name+'.json','--quiet','--save',name+'.sc','--out',name+'.step','--out',name+'.stl','--flat-faces','compact'],capture_output=True,text=True)
    if r.returncode: return name,'CAD FAIL '+r.stderr[-400:]
    b=json.loads(subprocess.run([SC,'eval',name+'.sc'],capture_output=True,text=True).stdout)['bodies']
    ok=len(b)==1 and b[0]['closed'] and abs(b[0]['volume_mm3']-m['vol'])<1 and abs(b[0]['bbox']['max'][0]-m['L'])<.01
    s=subprocess.run([BS,'--load-settings','../slicer/machine.json;../slicer/cubic15/process.json','--load-filaments','../slicer/filament.json','--curr-bed-type','High Temp Plate','--arrange','1','--orient','0','--slice','0','--outputdir',os.path.abspath(name),'--export-3mf',name+'.3mf',name+'.stl'],capture_output=True)
    q=json.load(open(name+'/result.json')); t=q['sliced_plates'][0]
    m.update(cad_ok=ok,slice=q['error_string'],warn=t.get('warning_message'),hours=round(t['main_predication']/3600,2),g=round(t['filaments'][0]['total_used_g'],1),vol=round(m['vol']))
    subprocess.run([SC,'snapshot',name+'.sc','--out',name+'.png','--view','top','--no-axes','--no-grid','--width','600','--height','400'],capture_output=True)
    return name,m
if __name__=='__main__':
    with ThreadPoolExecutor(3) as ex:
        res=dict(ex.map(run,sys.argv[1:] or V))
    for k,v in res.items(): print(k,v)
    json.dump(res,open('results.json','w'),indent=1)

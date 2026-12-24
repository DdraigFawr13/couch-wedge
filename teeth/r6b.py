from rock import *; from concurrent.futures import ProcessPoolExecutor
GAP=(60.5,63.5,66.5,69.5)
def one(a):
    n,d=a; o={}; b=d.get('base','ribs p16'); bd=dict(d,base=b+' bedded')
    for c in('low6','med10','plush15'): o[c]=cycle(bd,c)
    o['fresh']=cycle(d,'med10')['rock']; o['gaps']=max(cycle(bd,'med10',g)['rock'] for g in GAP); o['gt']=min(cycle(bd,'med10',g)['touch'] for g in GAP)
    k=seat(d,63.5); xl=(k+.5)*d['run']; o['roll']=max(abs(solve(bd,curve(bd['base'],'med10'),N,0,xl,10)['roll']) for N in(200,800)); return n,o
B=dict(low=61,rise=3,run=10,n=4); D={'first design':V1,'v5':V5}
for W in(55,70,85):
    for a in(-30,-40,-50,-60):
        for b in(80,90,100,110): D[f'{a}..{b} W{W}']=dict(B,x=[(a,b)],W=W)
for W in(55,70): 
    for q in([(-50,-10),(50,100)],[(-60,-20),(50,100)],[(-40,-5),(45,90)]): D[f'two pads {q} W{W}']=dict(B,x=q,W=W)
if __name__=='__main__':
    with ProcessPoolExecutor(10) as ex: R=list(ex.map(one,D.items()))
    json.dump({n:o for n,o in R},open('r6.json','w'),default=float)
    print(f"{'base':34}{'low':>6}{'med':>6}{'plush':>6}{'touch':>6}{'fresh':>6}{'allgap':>7}{'touch':>6}{'roll':>6}")
    for n,o in R[:2]+sorted(R[2:],key=lambda q:q[1]['gaps']): print(f"{n:34}{o['low6']['rock']:6.1f}{o['med10']['rock']:6.1f}{o['plush15']['rock']:6.1f}{100*o['med10']['touch']:5.0f}%{o['fresh']:6.1f}{o['gaps']:7.1f}{100*o['gt']:5.0f}%{o['roll']:6.1f}")

from rock import *; from concurrent.futures import ProcessPoolExecutor
def one(a):
    n,d=a; o={}
    for c in('low6','med10','plush15'): o[c]=cycle(d,c)
    o['gaps']=max(cycle(d,'med10',g)['rock'] for g in(60.5,66.5,69.5))
    k=seat(d,63.5); xl=(k+.5)*d['run']+d.get('s0',0); o['roll']=max(abs(solve(d,curve(d.get('base','ribs p16'),'med10'),N,0,xl,10)['roll']) for N in(200,800)); return n,o
D={'first design':V1,'v5':V5}
B=dict(low=61,rise=3,run=10,n=4)
for a,b,W in[(0,140,55),(-30,90,55),(-40,80,55),(-40,100,55),(-50,90,55),(-50,110,55),(-60,100,55),(-70,110,55),(-40,100,70),(-50,90,70),(-50,110,70),(-60,100,70),(-60,100,85),(-40,80,85),(-70,110,85)]: D[f'both ways {a}..{b} W{W}']=dict(B,x=[(a,b)],W=W)
for W in(70,85): D[f'two pads -60..-15 & 45..100 W{W}']=dict(B,x=[(-60,-15),(45,100)],W=W)
D['flat base -50..100 W70']=dict(B,x=[(-50,100)],W=70,base='flat'); D['points -50..100 W70']=dict(B,x=[(-50,100)],W=70,base='v4'); D['steeper steps run 7 -50..90 W70']=dict(B,run=7,x=[(-50,90)],W=70)
if __name__=='__main__':
    with ProcessPoolExecutor(10) as ex: R=list(ex.map(one,D.items()))
    print(f"{'base':36}{'low':>6}{'med':>6}{'plush':>7}{'touch':>7}{'gaps':>6}{'roll':>6}  med range")
    for n,o in R: print(f"{n:36}{o['low6']['rock']:6.1f}{o['med10']['rock']:6.1f}{o['plush15']['rock']:7.1f}{100*o['med10']['touch']:6.0f}%{o['gaps']:6.1f}{o['roll']:6.1f}  {o['med10']['lo']:+.1f}..{o['med10']['hi']:+.1f}")

from r7 import *
def rolls(d,off,pad=3):
    b=d.get('base','ribs p16')+' bedded'; k=seat(d,63.5); q=[solve(d,padded(b,'med10',pad),N,0,(k+.5)*d['run'],off) for N in(100,200,400,800)]; return max(99. if s['touch']==0 else abs(s['roll']) for s in q)
def tol(d,pad): return max([o for o in range(0,40,2) if all(rolls(d,q,pad)<8 for q in range(0,o+1,2))],default=0)
def go2(a):
    n,d=a; D[n]=d; w={t:cyc(d,**T[t])['rock'] for t in('medium, firm pad','plush, soft pad','fresh pile, firm pad','gap 70 mm','pulled back 0.2')}; return n,w,tol(d,3),tol(d,1),rolls(d,5)
E={'first design':D['first design'],'v5':D['v5']}
for W in(60,70,80,90,100): E[f'W{W}']=V6(W)
for W in(70,80): E[f'W{W} long -60..112']=V6(W,A=-60,B=112,b0=56); E[f'W{W} back pad 40..104']=V6(W,b0=40); E[f'W{W} -52..104, 2+3 ribs']=dict(V6(W),x=[(-52,-28),(64,104)])
if __name__=='__main__':
    with ProcessPoolExecutor(10) as ex: R=list(ex.map(go2,E.items()))
    print(f"{'':26}{'medium':>8}{'plush':>7}{'fresh':>7}{'gap70':>7}{'pull':>7} | off-centre load before it leans 8 deg: firm/soft pad, lean at 5 mm")
    for n,w,a,b,c in R: print(n.ljust(26)+''.join(f'{v:7.1f}' for v in w.values())+f'  | {a:3d} mm {b:3d} mm  {c:.1f}')

"""Round 7: checks on states no earlier round covered. Foam pad figures are ASSUMED ranges (11 mm pad; soft: 25/50/65% squash at 10/25/60 kPa; firm: three times that)."""
import rock; from rock import *; from concurrent.futures import ProcessPoolExecutor
_c=curve
def padded(base,c,pad):
    P,Y,top=_c(base,c)
    if not pad: return P,Y,top
    q=np.array([0,10,25,60,150,400,4000])/1000*pad; s=np.array([0,.25,.5,.65,.75,.8,.85])*11; return P,Y-np.interp(P,q,s),top
V6=lambda W,A=-52,B=104,b0=48: dict(x=[(A,-12),(b0,B)],W=W,low=61,rise=3,run=10,n=4,g=2.)
D={'first design':dict(V1,g=3.),'v5':dict(V5,g=3.),'v6 W60':V6(60),'v6 W70':V6(70),'v6 short back W60':V6(60,B=88),'v6 short front W60':V6(60,A=-36)}
def cyc(d,cn,pad,gap=63.5,loads=(100,200,400,800),push=(0,.2,.4),bed=True):
    b=d.get('base','ribs p16')+(' bedded' if bed else ''); rock.curve=lambda *_:padded(b,cn,pad); r=cycle(d,cn,gap,loads,push); rock.curve=_c; return r
T={'medium, no pad':dict(cn='med10',pad=0),'medium, firm pad':dict(cn='med10',pad=3),'medium, soft pad':dict(cn='med10',pad=1),'plush, soft pad':dict(cn='plush15',pad=1),'fresh pile, firm pad':dict(cn='med10',pad=3,bed=False),'gap 60 mm':dict(cn='med10',pad=3,gap=60.5),'gap 70 mm':dict(cn='med10',pad=3,gap=69.5),'pulled back 0.2':dict(cn='med10',pad=3,push=(-.2,0,.4)),'hard push 0.6':dict(cn='med10',pad=3,push=(0,.6)),'flop, 1500 N':dict(cn='med10',pad=3,loads=(100,1500))}
def go(a): n,t=a; return n,t,cyc(D[n],**T[t])
def roll(d,off): b=d.get('base','ribs p16')+' bedded'; k=seat(d,63.5); return max(abs(solve(d,padded(b,'med10',3),N,0,(k+.5)*d['run'],off)['roll']) for N in(100,400,800))
if __name__=='__main__':
    with ProcessPoolExecutor(10) as ex: R=list(ex.map(go,[(n,t) for n in D for t in T],chunksize=3))
    print('rock, degrees (99 = tips until the couch stops it)'); print(' '*24+''.join(n.rjust(20) for n in D))
    for t in T: print(t.ljust(24)+''.join(f"{r['rock']:13.1f} {100*r['touch']:4.0f}% " for n,q,r in R if q==t))
    print('roll, load 5/10 mm off'.ljust(24)+''.join(f"{roll(D[n],5):13.1f}/{roll(D[n],10):.1f}  " for n in D))
    json.dump([(n,t,r) for n,t,r in R],open('r7.json','w'),default=float)

from r7 import *
F=dict(V6(80),x=[(-52,-28),(64,104)]); G={'v1':D['first design'],'v5':D['v5'],'v8':F}
g=lambda v:'tips' if v>40 else round(float(v),1)
R={'short, pad':('low6',3,63.5),'medium, no pad':('med10',0,63.5),'medium, pad':('med10',3,63.5),'plush, soft pad':('plush15',1,63.5)}
for t,a in R.items(): print(t,{n:g(cyc(d,*a)['rock']) for n,d in G.items()})
print('worst gap',{n:g(max(cyc(d,'med10',3,q)['rock'] for q in(60.5,62,63.5,66.5,69.5))) for n,d in G.items()})
print({t:{n:g(cyc(d,**T[t])['rock']) for n,d in G.items()} for t in T if 'pull' in t or 'fresh' in t or 'hard' in t})
print(list(T))

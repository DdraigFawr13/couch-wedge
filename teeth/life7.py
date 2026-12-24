from r7 import *; import math
F=dict(V6(80),x=[(-52,-28),(64,104)]); G={'first design':D['first design'],'v5':D['v5'],'v7':F}
print('all gaps, firm pad:',{n:[round(cyc(d,'med10',3,g)['rock'],1) for g in(60.5,62,63.5,66.5,69.5)] for n,d in G.items()})
F5={n:dict(d,low=d['low']+5) for n,d in G.items()}; print('push reacted 5 mm deeper, in the pile:',{n:round(cyc(d,'med10',3,68.5)['rock'],1) for n,d in F5.items()})
print('off-centre load before an 8 deg lean, no pad/firm/soft:'); from r7b import tol
for n,d in G.items(): print('  ',n,[tol(d,p) for p in(0,3,1)])
for n,d in G.items():
    r=d['rise']; lo=cyc(d,'med10',3)['lo']; lo=max(lo,-20)
    print('  ',n,'couch must lift',r,'mm to jump a step; hold against climbing at edge radius 5: level',round(math.tan(math.acos(1-r/5)),2),'at worst nose-down lean of',round(-lo,1),'deg:',round(math.tan(math.acos(1-max(.05,r-math.sqrt(25-(5-r)**2)*math.tan(math.radians(-lo)))/5)),2))
    print('     tipping score:',round(((d['x'][-1][1])-((seat(d,63.5)+1)*d['run']))/(d['low']+(seat(d,63.5)+1)*d['rise']),2),' sticks out behind the couch edge:',d['x'][-1][1]-(seat(d,63.5)+1)*d['run'],'mm, reaches under it:',(seat(d,63.5)+1)*d['run']-d['x'][0][0],'mm')

import rock,json; from r7 import *
F=dict(V6(80),x=[(-52,-28),(64,104)])
for f in('curve.json','curve_new.json','curve_soft.json','curve_stiff.json'):
    rock.C=json.load(open(f)); print(f)
    for t in('medium, no pad','medium, firm pad','medium, soft pad','plush, soft pad'): print('  ',t.ljust(20),{n:round(float(cyc(d,**T[t])['rock']),1) for n,d in(('first',D['first design']),('v5',D['v5']),('v7',F))})

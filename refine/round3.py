from run2 import *
S=dict(low=61,rise=3,run=10,n=4,W=55,C=3,toe=2,px=16,pz=15,anchor=1,walls=5,infill=15)
c2=dict(low=59,rise=3,run=10,n=5,W=55,toe=3,px=16,pz=15,anchor=1,back=[(58,74),(84,30),(125,12)])
A=[(48,73),(66,16),(115,8)]
go({'cycle2':c2,'r3-a':dict(S,back=A),'r3-b':dict(S,back=[(48,73),(66,22),(115,8)]),
 'r3-a-28':dict(S,back=A,lh=.28),'cycle2-28':dict(c2,lh=.28),'r3-a-24':dict(S,back=A,lh=.24)},'round3.json')

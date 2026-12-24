"""v6 outline: two ribbed feet joined by an arch, steps over the middle. Corner order is anticlockwise. Radii by corner."""
import sys,os,math
from edges import rnd,ss
def shape(sl=10,sr=10,fh=8,arch=12,root=16,fx=-14,bx=66,A=-52,a1=-12,b0=48,B=104):
    P=[[A,0],[a1,0],[a1+sl,arch],[b0-sr,arch],[b0,0],[B,0],[B,fh],[bx,root],[48,73],[40,73],[40,70],[30,70],[30,67],[20,67],[20,64],[10,64],[10,61],[0,61],[fx,root],[A,fh]]
    R={0:2,1:2,2:8,3:8,4:2,5:2,6:3,7:10,8:4,17:3,18:10,19:3}; return P,R
def stress(P,R,W,h,cases=None,walls=5,k=.02):
    A,a1,b0,B=P[0][0],P[1][0],P[4][0],P[5][0]; out={}
    for t,rx,ty in((0,10,61),(1,20,64),(3,40,70)):
        for nm,F in(('weight',0),('weight+push',500),('push back',-300)):
            L=[dict(edge=[[max(rx-6,1),ty],[rx-1.5,ty]],force=[0,-1000])]
            if F>0: L.append(dict(edge=[[rx,ty+1.2],[rx,ty+2.6]],force=[F,0]))
            if F<0: L[0]['force']=[F,-1000]
            s=dict(outline=rnd(P,R),width=W,print=dict(walls=walls,infill=.15),loads=L,supports=[dict(edge=[[A+3,0],[a1-3,0]],type='contact',push=[0,1],k=k,grip=k/2),dict(edge=[[b0+3,0],[B-3,0]],type='contact',push=[0,1],k=k,grip=k/2)])
            r,_=ss.solve(s,h); out[nm,t]=(round(r['peak_MPa'],1),[round(q) for q in r['at']])
    return out
def area(P,R): o=rnd(P,R); return abs(sum(o[i-1][0]*o[i][1]-o[i][0]*o[i-1][1] for i in range(len(o))))/2

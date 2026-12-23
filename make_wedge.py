"""Couch wedge -> SolidCraft command script. mm. +X = away from couch, +Y = up, Z = width (print direction)."""
import json, os
LOW, RISE, RUN, STEPS = 57.5, 1.5, 9.0, 12   # tread heights 57.5..74.0
TAIL, WIDTH = 32.0, 70.0
TH, TB, TIP = 7.0, 8.0, 1.2                  # tooth height, base, blunt tip
L = STEPS*RUN + TAIL
top = LOW + STEPS*RISE
C = 6.0
pts = [[C,0],[L-C,0],[L,C],[L,top-C],[L-C,top],[STEPS*RUN,top]]
for k in reversed(range(STEPS)):
    h = LOW + k*RISE
    pts.append([(k+1)*RUN, h])
    pts.append([k*RUN if k else C, h])
pts += [[0,LOW-C],[0,C]]
cmds = []
def c(cmd, **p): cmds.append({"command":cmd,"params":p})
c("sketch.create", plane="XY", name="Profile")
c("sketch.line", points=pts, closed=True)
c("sketch.circle.center", center=[122,38], radius=12)
c("sketch.finish")
c("solid.extrude", distance=WIDTH, name="Wedge", body_name="CouchWedge", operation="new")
def tooth(name, x, z):
    # barb: vertical face on the +X side, 45 deg self-supporting underside, flat ledge on top
    for s,y,r in (("a",0,[x,z,x+TB,z+TB]), ("b",-TH,[x+TB-TIP,z+TB-TIP,x+TB,z+TB])):
        c("sketch.create", plane={"origin":[0,y,0],"x_dir":[1,0,0],"y_dir":[0,0,1]}, name=name+s)
        c("sketch.line", points=[[r[0],r[1]],[r[2],r[1]],[r[2],r[3]],[r[0],r[3]]], closed=True)
        c("sketch.finish")
    c("solid.loft", sections=[{"sketch":name+"a"},{"sketch":name+"b"}], operation="join", name=name)
P = 13.0
tooth("ToothA", 7, 1);  tooth("ToothB", 7+P, 6)
for n,cx,cz in (("ToothA",5,7),("ToothB",5,6)):
    c("solid.pattern.rectangular", features=[n], dir1=[1,0,0], count1=cx, spacing1=2*P,
      dir2=[0,0,1], count2=cz, spacing2=10, name=n+"s")
c("appearance.assign", bodies=["CouchWedge"], color="#7D6556")
json.dump({"commands":cmds}, open("couch-wedge.json","w"), indent=1)
a = sum(pts[i][0]*pts[(i+1)%len(pts)][1]-pts[(i+1)%len(pts)][0]*pts[i][1] for i in range(len(pts)))/2
A1,A2=TB*TB,TIP*TIP
print("expect bbox", [0,-TH,0],[L,top,WIDTH], "teeth",65, "volume", (abs(a)-3.14159265*144)*WIDTH + 65*TH/3*(A1+A2+(A1*A2)**.5))

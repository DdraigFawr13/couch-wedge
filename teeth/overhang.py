"""Printability of the edges, from the STL as printed (z up, bed at z=0): ledges steeper than 45 degrees hanging in the air, and tiny stub faces."""
import sys,numpy as np
def load(f):
    b=open(f,'rb').read()
    if b[:5]==b'solid' and b'facet' in b[:400]: v=np.array([l.split()[1:] for l in b.decode().splitlines() if l.strip().startswith('vertex')],float).reshape(-1,3,3)
    else: v=np.frombuffer(b[84:],np.dtype([('n','<f4',3),('v','<f4',(3,3)),('a','<u2')]))['v'].astype(float)
    return v
def check(f):
    v=load(f); n=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]); A=np.linalg.norm(n,axis=1)/2; k=A>1e-9; v,n,A=v[k],n[k]/(2*A[k,None]),A[k]; c=v.mean(1); z0=v[...,2].min(); z1=v[...,2].max()
    air=(n[:,2]<-.75)&(c[:,2]>z0+.02); up=(n[:,2]>.75)&(c[:,2]<z1-.02)
    print(f,'| hanging faces:',int(air.sum()),round(A[air].sum(),2),'mm2 at',sorted({(round(float(x)),round(float(y)),round(float(z),1)) for x,y,z in c[air]})[:14]); print('    upward ledges below the top face:',int(up.sum()),round(A[up].sum(),2),'mm2 at',sorted({(round(float(x)),round(float(y)),round(float(z),1)) for x,y,z in c[up]})[:14])
if __name__=='__main__': [check(f) for f in sys.argv[1:]]

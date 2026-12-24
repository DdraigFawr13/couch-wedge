from v6 import *; from concurrent.futures import ProcessPoolExecutor
K=dict(A=-52,a1=-28,b0=64,B=104)
O={'g':dict(fx=-26,bx=78,root=22,arch=12,sl=26,sr=16),'r':dict(fx=-24,bx=75,root=22,arch=14,sl=34,sr=22),'s':dict(fx=-24,bx=76,root=22,arch=18,sl=40,sr=26),'t':dict(fx=-22,bx=74,root=24,arch=16,sl=38,sr=24),'u':dict(fx=-22,bx=74,root=24,arch=20,sl=42,sr=28),'v':dict(fx=-26,bx=78,root=24,arch=22,sl=42,sr=28)}
def go(a): n,k,h=a; P,R=shape(**K,**k); return n,h,area(P,R),stress(P,R,80,h)
if __name__=='__main__':
    J=[(n,k,1.) for n,k in O.items()]
    if len(sys.argv)>1: J=[(n,O[n],h) for n in sys.argv[1:] for h in(1.,.5)]
    with ProcessPoolExecutor(6) as ex:
        for n,h,A,s in ex.map(go,J): print(n.ljust(26),h,'area',round(A),{c:max(v for (m,t),v in s.items() if m==c) for c in('weight','weight+push','push back')})

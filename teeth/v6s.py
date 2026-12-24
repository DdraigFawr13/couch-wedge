from v6 import *; from concurrent.futures import ProcessPoolExecutor
O={'base':{},'thicker feet':dict(fh=9,root=20),'thin feet':dict(fh=7,root=14),'wide roots':dict(fx=-22,bx=72,root=18),'low arch':dict(arch=9),'tall arch':dict(arch=20),'tall arch wide roots':dict(arch=20,fx=-22,bx=72,root=18)}
def go(a): n,k=a; P,R=shape(**k); s=stress(P,R,60,1.); return n,area(P,R),s
if __name__=='__main__':
    with ProcessPoolExecutor(7) as ex:
        for n,A,s in ex.map(go,O.items()):
            print(n.ljust(22),'area',round(A),{c:max(v for (m,t),v in s.items() if m==c) for c in('weight','weight+push','push back')})

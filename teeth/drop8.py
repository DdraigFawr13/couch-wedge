from solid_vs_arch import *; import re
exec(re.search(r'O=\{.*\}',open('v7s.py').read()).group(0))
def go(a):
    n,h=a; p,r=shape(A=-52,a1=-28,b0=64,B=104,**O[n]); V['x']=(p,r,80,[(-49,-31),(67,101)]); return n,h,run(('x',2211,h))[4]
if __name__=='__main__':
    with ProcessPoolExecutor(6) as ex:
        for n,h,o in ex.map(go,[(n,h) for n in 'ust' for h in(1.,.5)]): print('10 mm drop of 20 kg, 2211 N:',n,h,o,flush=True)

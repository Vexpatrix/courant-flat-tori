"""The finite integer and rational checks in the torus paper."""
if not __debug__: raise RuntimeError("Enable assertions")
from math import isqrt
from fractions import Fraction as F
for d in range(2,7):
    a=[1]+[0]*(32 if d==5 else 26)
    for _ in range(d):
        a=[v+2*sum(a[i-h*h] for h in range(1,isqrt(i)+1)) for i,v in enumerate(a)]
    if d==4:
        for k in range(1,len(a)):
            assert a[k]==8*sum(h for h in range(1,k+1) if k%h==0 and h%4)
            assert a[k]>0
    if d==6:
        chi=(0,1,0,-1)
        for k in range(1,len(a)):
            assert a[k]==sum(h*h*(16*chi[(k//h)%4]-4*chi[h%4])
                             for h in range(1,k+1) if k%h==0)
    s=0;S=[];rows=[]
    for k,v in enumerate(a,1):
        s=v-s
        if 2<=k<=27 and s<2:rows.append((k,1+sum(a[:k])))
        if 2<=k<=27:S.append(s)
    print(d,'exceptions',rows,'min other',min(x for x in S if x>=2))
    if d==4:assert S[17-2]==-31 and min(x for x in S if x>=2)==7
    if d==5:
        assert min(S)==9 and s==-9
        print('Outside the cutoff, S_5(33) =',s)
    if d==6:print(S[:19])
    if d>=4:assert rows==([(17,1282)] if d==4 else [])
for d,j in ((2,F(12,5)),(4,F(15,4)),(5,F(17,4))):
    v=1;term=1
    for i in range(1,6):
        term*= -j*j/(2*i*(2*i+d-2))
        v+=term
    print(d,v)
    assert v>0
    assert j*j < 2*6*(2*6+d-2)  # The omitted alternating tail starts positive and decreases.
# A common upper bound for the dimension-dependent constant leaves the
# geometric factor largest at d=5, N=28. Check the printed decimals exactly.
lower=F(529,100)
assert 0<lower and lower**2<28
assert F(28,25)**2>F(5,4) and F(541,100)**2>28+F(5,4)
assert lower-F(28,25)==F(417,100) and F(13,17)*F(541,417)<1
for d,j2,g2,r,h in [(2,F(144,25),1,F(5,6),F(3,4)),(3,F(314,100)**2,F(9,16)*F(22,7),F(4,5),F(9,10)),(4,F(225,16),4,F(13,17),F(1)),(5,F(289,16),F(225,64)*F(22,7),F(13,17),F(28,25))]:
    assert 4**d*g2**2 <= (r*r*j2)**d
    assert 0<h<lower and h*h>=F(d,4)
    assert r*r*(28+F(d,4))<(lower-h)**2
assert 32*F(22,7)**2*18**2/F(15,4)**4<520

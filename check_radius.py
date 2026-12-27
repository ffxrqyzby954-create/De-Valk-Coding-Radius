"""Exact checks for Coding_Radius.tex. Python 3, standard library."""
from collections import Counter
from itertools import permutations, product

if not __debug__:
    raise ValueError('Run without -O, with assertions enabled.')


def chsh():
    count=0
    for b0,b1,c0,c1 in product((0,1),repeat=4):
        for p,q in product(range(11),repeat=2):
            losses=sum((p if a else 10-p)*(q if d else 10-q)
                       for a,d in product((0,1),repeat=2)
                       if ((b0,b1)[a]^(c0,c1)[d])!=a*d)
            assert losses>=min(p,10-p)*min(q,10-q)
            count+=1
    print('Biased setting and answer table combinations:',count)


def experiments():
    projections=splits=0
    for n in range(4,9):
        # n+1 sites, n-1 interior bits.
        rows=list(product((0,1),repeat=n+1))
        law={z:(15 if sum(z[1:n])%2==z[0]*z[n] else 1) for z in rows}
        total=sum(law.values())
        assert total==16*2**n
        for t in range(1,n-1):
            wins=sum(mass for z,mass in law.items()
                     if ((sum(z[1:t+1])%2)^(sum(z[t+1:n])%2))==z[0]*z[n])
            assert 16*wins==15*total
            splits+=1
        for mask in product((0,1),repeat=n+1):
            if all(mask[1:n]):
                continue
            freq=Counter()
            for row,mass in law.items():
                freq[tuple(y for y,b in zip(row,mask) if b)]+=mass
            assert len(freq)==2**sum(mask)
            assert all(v*len(freq)==total for v in freq.values())
            projections+=1
    print('Uniform projections and interior splits:',projections,splits)


def priorities():
    total=vertices=0
    for n in range(1,9):
        for order in permutations(range(n)):
            def check(lo,hi):
                nonlocal vertices
                if lo>=hi:
                    return
                i=min(range(lo,hi),key=order.__getitem__)
                a=max((j for j in range(i) if order[j]<order[i]),default=-1)
                b=min((j for j in range(i+1,n) if order[j]<order[i]),default=n)
                assert lo==a+1 and hi==b
                vertices+=1
                check(lo,i)
                check(i+1,hi)
            check(0,n)
            total+=1
    print('Priority orders and recursive intervals:',total,vertices)


def splits():
    for r in range(1,10001):
        n,h=4*r+3,2*r+1
        assert h+r<=n-r-1 and h+1-r>r
        assert n+1==4*(r+1)
    print('Two-sided input partitions:',10000)


if __name__=='__main__':
    chsh()
    experiments()
    priorities()
    splits()

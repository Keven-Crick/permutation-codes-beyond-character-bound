import ast,itertools,math,collections,functools
from fractions import Fraction

def partitions(n):
 if not n:yield ();return
 for i in range(n,0,-1):
  for t in partitions(n-i):
   if not t or t[0]<=i:yield (i,)+t

def central(t):return math.prod(math.factorial(t.count(a))*a**t.count(a) for a in set(t))
@functools.cache
def young(s,t):
 if not s:return int(not t)
 ans=0
 for k in range(1,len(t)+1):
  for J in itertools.combinations(range(len(t)),k):
   if sum(t[j] for j in J)==s[0]:ans+=young(s[1:],tuple(v for i,v in enumerate(t) if i not in J))
 return ans

def table(P):
 rows={};w=[math.factorial(sum(p))//central(p) for p in P];f=sum(w)
 for s in P:
  v=[young(s,t) for t in P]
  for r in rows.values():
   a,b=divmod(sum(x*y*z for x,y,z in zip(v,r,w)),f);assert not b
   v=[x-a*y for x,y in zip(v,r)]
  assert sum(x*x*z for x,z in zip(v,w))==f
  rows[s]=v
 return rows

def cycles(p):
 A=set(p);t=[]
 while A:
  i=A.pop();j=p[i];m=1
  while j!=i:A.remove(j);m+=1;j=p[j]
  t.append(m)
 return tuple(sorted(t,reverse=True))

def permutations(a,b):
 for u in itertools.permutations(range(b)):
  for maps in itertools.product(itertools.permutations(range(a)),repeat=b):
   yield tuple(a*u[i]+v for i,t in enumerate(maps) for v in t),(b-len(cycles(u)))%2

def character(L,P):
 block=L[0]=='blocksign'
 if block:
  assert L[2]==1;L=L[1]
 youngtype=isinstance(L[0],int)
 shape=[(abs(i),1) for i in L] if youngtype else L
 n=sum(P[0]);assert all(a>0 and b>0 for a,b in shape) and sum(a*b for a,b in shape)==n
 hist=collections.Counter()
 for terms in itertools.product(*(permutations(*ab) for ab in shape)):
  p=();sign=0
  for l,(v,e) in zip(L,terms):
   if youngtype and l<0:sign+=len(v)-len(cycles(v))
   if block:sign+=e
   p+=tuple(j+len(p) for j in v)
  t=cycles(p)
  if block:sign+=n-len(t)
  if sign%2==0:hist[t]+=1
 return [Fraction(central(t)*hist[t],sum(hist.values())) for t in P]

def step(t):
 p=[]
 for a in t:
  j=len(p);p.extend(range(j+1,j+a));p.append(j)
 c=collections.Counter();
 for i,j in itertools.combinations(range(len(p)),2):
  p[i],p[j]=p[j],p[i];c[cycles(p)]+=1;p[i],p[j]=p[j],p[i]
 return c

def reject(fn):
 try:fn()
 except AssertionError:return
 raise RuntimeError('control accepted')
for n,d,m in [(7,3,126),(7,4,63),(8,4,448)]:
 C=open('L'+str(n)+str(d)).read().split()
 def lower(C):
  assert len(C)==m and all(sorted(x)==list('01234567'[:n]) for x in C)
  for x,y in itertools.combinations(C,2):assert Fraction(n-len(cycles([x.index(i) for i in y])))>=d
 lower(C);reject(lambda:lower(C[1:]+C[1:2]));print('lower',d,m)
for n,U in [(7,104),(9,4849),(10,39667)]:
 N,Y=ast.literal_eval(open('proof%d4'%n).read());assert N==U+1
 P=list(partitions(n));T=table(P);F=math.factorial(n);h=math.comb(n,2);S={t:step(t) for t in P}
 def check(Y):
  V=[Fraction(1)]*len(P);cost=0
  for k,y in Y:
   y=Fraction(y);assert y>=0
   kind,q=k[:2]
   if kind=='chi':a=[-x for x in T[q]]
   elif kind=='cut':
    r=k[2];assert type(r)==int
    a=[-x for x in character(q,P)];m=-a[-1];a[-1]=2*r*m;cost+=y*m*m*r*(r+1)
   else:
    b=F//central(q)
    if kind=='cross':a=[S[t][q] for t in P];a[-1]-=b
    else:
     assert kind=='hole';a=[-sum(v*S[u][q] for u,v in S[t].items()) for t in P];a[-1]+=2*h*b;cost+=y*b*(F//2)
   V=[v+y*x for v,x in zip(V,a)]
  assert min(v for v,t in zip(V,P) if n-len(t)>=4 and (n-len(t))%2==0)>=0 and N*V[-1]-cost>N*N
 check(Y);reject(lambda:check([]));print('upper',n,U)

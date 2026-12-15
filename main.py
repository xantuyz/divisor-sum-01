import os
from math import gcd,isqrt,prod
P=[]
for i in range(2,1000):
 if all(i%p for p in P if p*p<=i):P.append(i)
G=prod(P)
C={}
def pr(n):
 d=n-1;s=(d&-d).bit_length()-1;d>>=s
 for a in 2,3,5,7,11,13,17,19,23,29,31,37:
  x=pow(a,d,n)
  if x in(1,n-1):continue
  for _ in range(s-1):
   x=x*x%n
   if x==n-1:break
  else:return 0
 return 1
def rho(n):
 c=1
 while 1:
  y=2;r=q=g=1
  while g==1:
   x=y
   for _ in range(r):y=(y*y+c)%n
   k=0
   while k<r and g==1:
    ys=y
    for _ in range(min(64,r-k)):
     y=(y*y+c)%n;q=q*(x-y)%n
    g=gcd(q,n);k+=64
   r*=2
  if g==n:
   g=1
   while g==1:
    ys=(ys*ys+c)%n;g=gcd(x-ys,n)
  if g<n:return g
  c+=1
def fc(n,o):
 if n<2:return
 if pr(n):o.append(n);return
 r=isqrt(n)
 if r*r==n:fc(r,o);fc(r,o);return
 d=rho(n);fc(d,o);fc(n//d,o)
def sg(n):
 if n in C:return C[n]
 m=n;res=1;g=gcd(n,G)
 if g>1:
  for p in P:
   if g%p==0:
    t=1
    while n%p==0:n//=p;t=t*p+1
    res*=t
    while g%p==0:g//=p
    if g<2:break
 if n>1:
  f=[];fc(n,f);d={}
  for p in f:d[p]=d.get(p,0)+1
  for p,e in d.items():res*=(p**(e+1)-1)//(p-1)
 C[m]=res
 return res
i=os.environ.get("MAKEFUN_INPUT_DIR","/input")
o=os.environ.get("MAKEFUN_OUTPUT_DIR","/output")
f=os.listdir(i)[0]
a=list(map(int,open(i+"/"+f).read().split()))
open(o+"/"+f[:-3]+".out","w").write("\n".join(str(sg(x)) for x in a[1:a[0]+1]))

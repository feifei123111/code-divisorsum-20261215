import os
from math import gcd,isqrt,prod
from collections import Counter
# trial division <1000, Miller-Rabin 7-base exact <2**64, Pollard-Brent
S=bytearray(b"\1"*1000)
for i in range(2,32):
 if S[i]:S[i*i::i]=b"\0"*len(S[i*i::i])
P=[i for i in range(2,1000)if S[i]]
def prime(n):
 d=n-1;r=(d&-d).bit_length()-1;d>>=r
 for a in(2,325,9375,28178,450775,9780504,1795265022):
  a%=n
  if a:
   x=pow(a,d,n)
   if x not in(1,n-1):
    for _ in range(r-1):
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
    z=y
    for _ in range(min(128,r-k)):
     y=(y*y+c)%n;q=q*abs(x-y)%n
    g=gcd(q,n);k+=128
   r*=2
  if g==n:
   g=1
   while g==1:z=(z*z+c)%n;g=gcd(abs(x-z),n)
  if g<n:return g
  c+=1
def fac(n,o):
 s=isqrt(n)
 if s*s==n:fac(s,o);fac(s,o)
 elif prime(n):o+=[n]
 else:d=rho(n);fac(d,o);fac(n//d,o)
def sigma(x):
 m=x;f=[]
 for p in P:
  if p*p>m:break
  while m%p<1:f.append(p);m//=p
 if m>1:fac(m,f)
 return prod((p**(e+1)-1)//(p-1)for p,e in Counter(f).items())
i=os.getenv("MAKEFUN_INPUT_DIR","/input")
o=os.getenv("MAKEFUN_OUTPUT_DIR","/output")
n=os.listdir(i)[0]
a=list(map(int,open(i+"/"+n).read().split()))
c={};r=[]
for x in a[1:]:
 if x not in c:c[x]=sigma(x)
 r.append(str(c[x]))
os.makedirs(o,exist_ok=1)
open(o+"/"+n[:-3]+".out","w").write("\n".join(r)+"\n")

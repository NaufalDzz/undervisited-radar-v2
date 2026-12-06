from glob import*
from json import*
from math import*
for f in glob('/input/*.in'):
 a=[*load(open(f)).values()][1]
 e=[]
 o=[]
 for p in 0,1:
  for g in a:
   k,*t,v,r,z,j,d=g.values()
   if p==(v<25e3):
    y=[log(x)for x in d if x]
    n=len(y)
    if n and(n<5 or max(y[t]-y[t-1]for t in range(1,n))<1.2):
     q=n*(n*n-1)/6
     b=sum((2*t-n+1)*y[t]for t in range(n))
     if p:
      d=(b-q*w)/(q+10-5*(n>5));u=sum(y)/n+(d+w)*(n-1)/2;g=log(1e5-v)-u;r=log((r+1)/v);z=log(z or 1)
      if n>5:
       c=.4+.285*(1+tanh(1+.5*(r+z)+10*w+.1*log(j)));u=0;b=1e-9;z=w
       for t in range(30):d*=c;z*=.88;u+=d+z;b+=exp(u)
       q=2*(1+tanh(1.75*(log(b)+.2-g)))
      else:q=(1+tanh(1.25-4*w+10*d+.5*(r+z)-.2*u))*(1+tanh(1.15*(3.5+35*w+d+.25*r+.6*z-g)))
      o+=[(-q,k)]
     elif n==len(d)>5:e+=[b/q]
  y=sorted(e)[len(e)//5:len(e)-len(e)//5]
  w=sum(y)/len(y)if y else 0
 o=sorted(o)[:10]
 dump([x[1]for x in o[:0 if 200*w-sum(x[0]for x in o)<4 else max(2+3*(w>-.004)+5*(w>.01),sum(x[0]<-2.2 for x in o))]],open('/output/'+f[7:-2]+'out','w'))
from glob import*
from json import*
from math import*

s=lambda x:1/(1+exp(-max(-500,x)))
i=[1/log(j+2)for j in range(10)]

for f in glob('/input/*.in'):
 e,l,a,o=[],[],[],[]
 for g in load(open(f))['games']:
  d=g['daily_visits']
  y=[log(z)for z in d if z]
  n=len(y)
  if n and(n<5 or max(y[j]-y[j-1]for j in range(1,n))<1.2):
   q=n*(n*n-1)
   b=sum((2*j-n+1)*y[j]for j in range(n))*6
   v=g['visits']
   if v<25e3:
    if n>5:
     l+=[b/q]
    a+=[(g,v,n,q,b,sum(y)/n)]
   elif n==len(d)>5:
    e+=[b/q]
 e.sort()
 t=len(e)//5
 e=e[t:-t]
 w=sum(e)/len(e)if e else 0
 l.sort()
 l=l[-10:]
 m=3*w+(sum(l)/len(l)if l else w)
 if not(e and m<.03):
  for g,v,n,q,b,u in a:
   c=60-30*(n>5)
   b=(b+c*w)/(q+c)
   d=b-w
   u+=b*(n-1)/2
   r=log(1e5-v)-u
   p=log((g['favorites']+1)/v)
   z=log(g['avg_session_min']or 1)
   if n>5:
    c=.4+.57*s(2+p+z+20*w+.2*log(g['days_since_release']))
    u=t=0
    z=w
    for j in range(30):
     d*=c
     z*=.88
     u+=d+z
     t+=exp(u)
    p=s(3.5*(log(t)+.2-r))
   else:
    p=s(2.5-8*w+20*d+p+z-.4*u)*s(2.3*(3.5+35*w+d+.25*p+.6*z-r))
   o+=[(-p,g['id'])]
 o.sort()
 o=o[:10]
 if o and not(e and m>.22):
  q=s(9-80*m)if e else 1
  o=o[:max(range(1,len(o)+1),key=lambda k:sum(-o[j][0]*i[j]for j in range(k))*(q/sum(i[:max(k,2)])+(1-q)/sum(i[:max(k,5)])))]
 with open('/output/'+f[7:-2]+'out','w')as f:
  dump([x[1]for x in o],f)


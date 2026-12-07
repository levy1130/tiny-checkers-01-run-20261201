import json as j,os,sys,urllib.request as w
R=[i>>2 for i in range(32)]
F=[(i&3)*2+((i>>2)&1) for i in range(32)]
def N(r,f):return r*4+(f-(r&1))//2 if 0<=r<8 and 0<=f<8 else-1
J=[];M={}
for i in range(32):
 r,f=R[i],F[i];t=[]
 for d in range(4):
  a=1-(d//2)*2;e=(d%2)*2-1;m=N(r+a,f+e);l=N(r+2*a,f+2*e);t.append((m,l) if l>=0 else None)
  if l>=0:M[(i,l)]=m
 J.append(t)
def C(m):return R[m[1]]-R[m[0]] in(2,-2)
def D(y):return(0,1,2,3) if abs(y)==2 else((0,1) if y>0 else(2,3))
A=[0,0,2,4,7,11,16,0]
P=[A[R[i]]+3*(2<=R[i]<=5 and 2<=F[i]<=5)-(F[i] in(0,7))+[0,0,8,0,4,0,8,0][F[i]]*(R[i]==0) for i in range(32)]
K=[3*(min(F[i],7-F[i])+min(R[i],7-R[i]))-6 for i in range(32)]
def E(b):
 m=p=n=0
 for i,x in enumerate(b):
  if x:
   n+=1;s=(x>0)*2-1;t=i if x>0 else 31-i;m+=s*(100,165)[abs(x)-1];p+=s*(P[t],K[t])[abs(x)-1]
 return m+p+(m*(24-n))//96
def Z(b,m):
 s=0
 for i in range(len(m)-1):
  t=b[M[(m[i],m[i+1])]];s+=300 if abs(t)==2 else 100
 return s
def c(b,q,y,z,h,o):
 v=7*(z>0);f=0
 for a in D(y):
  t=J[q][a]
  if t:
   n,l=t;x=b[n]
   if b[l]==0 and x and(x>0)!=(z>0):
    f=1;b[n]=0;b[q]=0;b[l]=y
    if abs(y)==1 and R[l]==v:o.append(h+[l])
    else:c(b,l,y,z,h+[l],o)
    b[n]=x;b[q]=y;b[l]=0
 if not f and len(h)>1:o.append(h)
def g(b,z):
 o=[]
 for q,x in enumerate(b):
  if x and(x>0)==(z>0):c(b,q,x,z,[q],o)
 if o:
  s=set();u=[]
  for h in o:
   k=(h[0],h[-1],frozenset(M[(h[i],h[i+1])] for i in range(len(h)-1)))
   if k not in s:s.add(k);u.append(h)
  return u
 v=[]
 for q,x in enumerate(b):
  if x and(x>0)==(z>0):
   for a in D(x):
    t=N(R[q]+1-(a//2)*2,F[q]+(a%2)*2-1)
    if t>=0 and b[t]==0:v.append([q,t])
 return v
def mk(b,h):
 o=b[h[0]];y=o;b[h[0]]=0;t=[];a=h[0]
 for x in h[1:]:
  if R[x]-R[a] in(2,-2):
   m=M[(a,x)];t.append((m,b[m]));b[m]=0
  a=x
 if abs(y)==1 and R[h[-1]]==7*(y>0):y=2 if y>0 else-2
 b[h[-1]]=y;return t,o
def um(b,h,t,o):
 b[h[-1]]=0
 for q,x in t:b[q]=x
 b[h[0]]=o
X=100000
N2=[0];L=[20000];T={};Y={}
class Ab(Exception):pass
def W(n,l):
 N2[0]+=1
 if N2[0]&1023==0 and N2[0]>L[0]:raise Ab()
 return n>=40 or l>=400
def q(b,z,a,be,p,n,l):
 if W(n,l):return 0
 s=E(b)*z
 if s>=be:return be
 a=max(a,s)
 if p>48:return a
 v=g(b,z)
 if not v:return-X+p
 if not C(v[0]):return a
 v.sort(key=lambda m:-Z(b,m))
 for m in v:
  t,o=mk(b,m)
  try:r=-q(b,-z,-be,-a,p+1,0,l+1)
  finally:um(b,m,t,o)
  if r>=be:return be
  if r>a:a=r
 return a
def s(b,z,d,a,be,p,n,l):
 if W(n,l):return 0
 if d<=0:return q(b,z,a,be,p,n,l)
 k=(tuple(b),z,0 if n<30 else n,0 if l<360 else l);e=T.get(k)
 if e and e[0]>=d:
  _,v,f=e
  if f==0 or(f==1 and v>=be)or(f==2 and v<=a):return v
 v=g(b,z)
 if not v:return-X+p
 K2=Y.get((p,z))
 def o(m):
  if C(m):return-10000-Z(b,m)
  if m==K2:return-5000
  return 0
 v.sort(key=o);be2=-X;bm=None;f=2
 for m in v:
  cc=C(m);t2,o2=mk(b,m)
  try:r=-s(b,-z,d-1,-be,-a,p+1,0 if cc else n+1,l+1)
  finally:um(b,m,t2,o2)
  if r>be2:be2=r;bm=m
  if r>a:a=r;f=0
  if a>=be:
   f=1
   if not cc:Y[(p,z)]=m
   break
 if len(T)>400000:T.clear()
 T[k]=(d,be2,f);return be2
def B(b,z,n,l):
 v=g(b,z)
 if len(v)==1:return v[0]
 L[0]=20000;N2[0]=0;be=v[0];d=1
 try:
  while d<=40:
   cb=None;cv=-X
   for m in v:
    t,o=mk(b,m)
    try:r=-s(b,-z,d-1,-X,X,1,0 if C(m) else n+1,l+1)
    finally:um(b,m,t,o)
    if r>cv:cv=r;cb=m
   be=cb;d+=1
 except Ab:pass
 return be
U=None
def pt(h,y):
 q2=w.Request(U+h,data=j.dumps(y).encode(),headers={"content-type":"application/json"})
 with w.urlopen(q2) as r:return j.load(r)
def pp(t):
 a=t.split();b=[0]*32;V=[0,1,2,-1,-2]
 for i,ch in enumerate(a[0]):b[i]=V[".bBwW".index(ch)]
 return b,1 if a[1]=="b" else-1,int(a[2])
def ms(h):return"".join(chr(97+F[s])+str(R[s]+1) for s in h)
def mn():
 global U
 U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
 while True:
  y=pt("/game",{})
  if y["status"]=="done":break
  while y["status"]=="your_move":
   b,z,n=pp(y["position"]);l=y["plies"];lg=y["legal_moves"]
   sm=lg[0] if len(lg)==1 else ms(B(b,z,n,l))
   if sm not in lg:sm=lg[0]
   y=pt("/move",{"game":y["game"],"move":sm})
if __name__=="__main__":mn()

import json,os,urllib.request as u
E=os.environ.get("MAKEFUN_ENV_URL") or exit("no env")
def P(p,b):
 q=u.Request(E+p,json.dumps(b).encode(),{"Content-Type":"application/json"})
 return json.load(u.urlopen(q))
R=[i>>2 for i in range(32)]
F=[(i&3)*2+(i>>2&1) for i in range(32)]
NM=["abcdefgh"[F[i]]+str(R[i]+1) for i in range(32)]
SQ=dict(zip(NM,range(32)))
def nb(s,d):
 r=R[s]+(1 if d<2 else-1);f=F[s]+(-1 if d%2==0 else 1)
 return r*4+f//2 if 0<=r<8 and 0<=f<8 else-1
ST=[[nb(s,d) for d in range(4)] for s in range(32)]
JP=[[nb(ST[s][d],d) if ST[s][d]>=0 else-1 for d in range(4)] for s in range(32)]
A=[0,2,4,7,11,16,22,0]
U=[A[R[s]]+4*(2<=R[s]<=5 and 2<=F[s]<=5)-2*(F[s] in(0,7))+3*(R[s]==0)*((F[s] in(2,4,6))+(F[s] in(2,6))) for s in range(32)]
K=lambda e,j:j>=28 if e==0 else j<4
Z=100000
D={}
H=[0]*2048
N=[0]
O=[0]
class B(Exception):pass
def J(q,g,a,b,o,t,k,st,h,v):
 n=0
 for d in range(a,b+1):
  m=ST[q][d];l=JP[q][d]
  if m<0 or l<0 or o>>l&1 or not t>>m&1:continue
  n=1
  x=k|(1<<m)
  if not g and K(v,l):h.append(st|(l<<5)|(1<<10)|(x<<11))
  else:J(l,g,a,b,o&~(1<<m),t&~(1<<m),x,st,h,v)
 if not n and k:h.append(st|(q<<5)|(k<<11))
def G(b,w,k,e):
 u=b if e==0 else w
 t=w if e==0 else b
 o=b|w
 m=[]
 x=u
 while x:
  l=x&-x;x^=l;s=l.bit_length()-1
  g=k>>s&1
  a=0 if g or e==0 else 2
  c=3 if g else(1 if e==0 else 3)
  J(s,g,a,c,o^(1<<s),t,0,s,m,e)
 if m:return m
 x=u
 while x:
  l=x&-x;x^=l;s=l.bit_length()-1
  g=k>>s&1
  a=0 if g or e==0 else 2
  c=3 if g else(1 if e==0 else 3)
  for d in range(a,c+1):
   j=ST[s][d]
   if j>=0 and not o>>j&1:m.append(s|(j<<5)|((1<<10) if not g and K(e,j) else 0))
 return m
def Y(b,w,k,e,v):
 f=v&31;q=v>>5&31;c=v>>10&1;t=v>>11
 if e==0:b,w=b^(1<<f)|(1<<q),w&~t
 else:w,b=w^(1<<f)|(1<<q),b&~t
 n=k&~t
 if k>>f&1:n^=(1<<f)|(1<<q)
 elif c:n|=1<<q
 return b,w,n
def V(b,w,k,e):
 a=0;p=0
 m=b
 while m:
  l=m&-m;m^=l;s=l.bit_length()-1
  if k>>s&1:a+=160
  else:a+=100;p+=U[s]
 m=w
 while m:
  l=m&-m;m^=l;s=l.bit_length()-1
  j=31-s
  if k>>s&1:a-=160
  else:a-=100;p-=U[j]
 v=a+p+int(a*(24-b.bit_count()-w.bit_count())/96)
 return v if e==0 else-v
def S(b,w,k,e,d,a,f,y,q,g):
 N[0]+=1
 if N[0]>L[0]:raise B
 if q>=40 or g>=400:return 0
 x=(b,w,k,e,q,g>=384)
 r=D.get(x)
 t=None
 if r and r[0]>=d:
  s=r[1]
  if r[2]==1:return s
  if r[2]==2 and s>=f:return s
  if r[2]==3 and s<=a:return s
  t=r[3]
 m=G(b,w,k,e)
 if not m:return-Z+y
 c=m[0]>>11
 if d<=0 and not c:return V(b,w,k,e)
 if y>=100:return V(b,w,k,e)
 o=a;n=-Z-1;v=m[0]
 m.sort(key=lambda z:(z==t,(z>>11).bit_count(),(z>>10)&1,H[e*1024+(z&31)*32+((z>>5)&31)]),reverse=True)
 for z in m:
  nb,nw,nk=Y(b,w,k,e,z)
  s=-S(nb,nw,nk,1-e,d-1,-f,-a,y+1,0 if z>>11 else q+1,g+1)
  if s>n:n=s;v=z
  if s>a:a=s
  if a>=f:
   if not z>>11:H[e*1024+(z&31)*32+((z>>5)&31)]+=d*d+1
   break
 fl=3 if n<=o else(2 if n>=f else 1)
 D[x]=(d,n,fl,v)
 return n
def T(b,w,k,e,m,q,g):
 n=m[0]
 A=12000 if O[0]<4e6 else(8000 if O[0]<7e6 else(5000 if O[0]<9e6 else 3000))
 N[0]=0
 for d in range(1,13):
  L[0]=10**9 if d==1 else A
  a=-Z-1;u=None;c=-Z-1
  try:
   for z in m:
    nb,nw,nk=Y(b,w,k,e,z)
    s=-S(nb,nw,nk,1-e,d-1,-Z-1,-a,1,0 if z>>11 else q+1,g+1)
    if s>c:c=s;u=z
    if s>a:a=s
  except B:
   break
  if u is None:break
  n=u
  m.remove(u);m.insert(0,u)
  if c>Z-1000:break
 O[0]+=N[0]
 return n
def C(g):
 t=g["position"].split()
 b=w=k=0
 for i,h in enumerate(t[0]):
  if h in'bB':b|=1<<i
  elif h in'wW':w|=1<<i
  if h.isupper():k|=1<<i
 e=0 if t[1]=='b' else 1
 q=int(t[2])
 l=g["legal_moves"]
 if len(l)==1:return l[0]
 m=[];d={}
 for s in l:
  p=tuple(SQ[s[i:i+2]] for i in range(0,len(s),2))
  tk=0
  for i in range(len(p)-1):
   a,c=p[i],p[i+1]
   if abs(R[c]-R[a])==2:tk|=1<<((R[a]+R[c])//2*4+((F[a]+F[c])//2)//2)
  f=p[0]
  v=f|(p[-1]<<5)|((1<<10) if not(k>>f&1) and K(e,p[-1]) else 0)|(tk<<11)
  m.append(v);d[v]=s
 return d[T(b,w,k,e,m,q,g["plies"])]
L=[10000]
while True:
 g=P("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=P("/move",{"game":g["game"],"move":C(g)})

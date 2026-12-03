# v5: black man advance bonus 8 (was 6); trial-4/5 mean Elo 1128 vs v4 1090
import json,os,sys,urllib.request as u
R=[i//4 for i in range(32)];F=[(i%4)*2+(i//4)%2 for i in range(32)]
N=['abcdefgh'[F[i]]+str(R[i]+1) for i in range(32)]
def q(r,f):return r*4+(f-r%2)//2 if 0<=r<8 and 0<=f<8 and (r+f)%2==0 else -1
S=[];J=[]
for i in range(32):
 r,f=R[i],F[i];s=[];j=[]
 for d in(-1,1):
  for e in(-1,1):
   t=q(r+d,f+e)
   if t>=0:s.append((d,t))
   m=q(r+d,f+e);l=q(r+2*d,f+2*e)
   if m>=0 and l>=0:j.append((d,m,l))
 S.append(s);J.append(j)
T=[0]*5
T[1]=tuple(100+8*R[i]+(R[i]==0)*8 for i in range(32))
T[3]=tuple(-(100+6*(7-R[i])+(R[i]==7)*8) for i in range(32))
k=tuple(275+(3-abs(3-R[i]))+(3-abs(3-F[i])) for i in range(32))
T[2]=k;T[4]=tuple(-v for v in k)
B=14000;D=[0];Y={};K=[0]*64;H={};M=100000
class A(Exception):pass
def j(b,s,p,t,a,z,g):
 w=7 if z==0 else 0;v=1 if z==0 else -1;o=False
 for d,m,l in J[s]:
  x=b[m]
  if x and (x-1)//2!=z and b[l]==0 and (g or d==v):
   n=bytearray(b);n[m]=0;n[l]=n[s];n[s]=0;n=bytes(n)
   if not g and R[l]==w:a.append((p+[l],t+[m]));o=True
   elif j(n,l,p+[l],t+[m],a,z,g):o=True
   else:a.append((p+[l],t+[m]));o=True
 return o
def c(b,z):
 a=[]
 for i,p in enumerate(b):
  if p and (p-1)//2==z:j(b,i,[i],[],a,z,p==2 or p==4)
 return a
def G(b,z):
 a=c(b,z)
 if a:return[(1,p,t) for p,t in a]
 o=[];v=1 if z==0 else -1
 for i,p in enumerate(b):
  if p and (p-1)//2==z:
   g=p==2 or p==4
   for d,t in S[i]:
    if(g or d==v) and b[t]==0:o.append((0,(i,t),()))
 return o
def E(b,z):
 s=0
 for i,p in enumerate(b):
  if p:s+=T[p][i]
 s+=s*abs(s)//1600
 return s if z==0 else -s
def V(b,z):
 n=bytearray(b);_,p,t=z
 e=n[p[0]];n[p[0]]=0
 for x in t:n[x]=0
 if e==1 and R[p[-1]]==7:e=2
 elif e==3 and R[p[-1]]==0:e=4
 n[p[-1]]=e;return bytes(n)
def Q(b,z,a,f,d):
 D[0]+=1
 if D[0]>B:raise A
 x=c(b,z)
 if not x or d<=0:return E(b,z)
 w=1-z;r=-M
 for p,t in x:
  s=-Q(V(b,(1,p,t)),w,-f,-a,d-1)
  if s>r:r=s
  if r>a:a=r
  if a>=f:break
 return r
def Z(b,z,d,a,f,y):
 D[0]+=1
 if D[0]>B:raise A
 e=Y.get((b,z));m=None
 if e:
  v,g=e[1],e[2];m=e[3]
  if e[0]>=d:
   if g==0:return v
   if g==1 and v>=f:return v
   if g==2 and v<=a:return v
 o=G(b,z)
 if not o:return -M+y
 if d<=0:return Q(b,z,a,f,16)
 w=1-z
 def K2(x):
  n,p,t=x
  if x==m:return(0,0)
  if n:return(1,-sum(300 if b[t2]%2==0 else 100 for t2 in t))
  if K[y]==x:return(2,0)
  p2=b[p[0]];r2=(p2==1 and R[p[-1]]==7) or(p2==3 and R[p[-1]]==0)
  return(3,-H.get((p[0],p[-1]),0) if not r2 else -10000)
 o.sort(key=K2);a0=a;r=-M;bm=None
 for n2,x in enumerate(o):
  nb=V(b,x)
  if not x[0] and n2>2 and d>2:
   s=-Z(nb,w,d-2,-f,-a,y+1)
   if s>a:s=-Z(nb,w,d-1,-f,-a,y+1)
  else:s=-Z(nb,w,d-1,-f,-a,y+1)
  if s>r:r=s;bm=x
  if r>a:a=r
  if a>=f:
   if not x[0]:
    K[y]=x;h=(x[1][0],x[1][-1]);H[h]=H.get(h,0)+d*d
   break
 Y[(b,z)]=(d,r,0 if a0<r<f else(1 if r>=f else 2),bm)
 return r
def W(x):return ''.join(N[s] for s in x[1])
P='.bBwW'.index
def h(s,legal):
 global K
 q=s.split();b=bytes(map(P,q[0]));z=0 if q[1]=='b' else 1
 if len(legal)==1:return legal[0]
 o=G(b,z)
 if not o:return legal[0]
 L=set(legal);a=[(W(x),x) for x in o if W(x) in L]
 if not a:return legal[0]
 if len(a)==1:return a[0][0]
 D[0]=0;Y.clear();H.clear();K=[0]*64
 w=1-z;r0=a[0][0]
 try:
  for d in range(1,13):
   D[0]=0;r1=None;r2=-M;al=-M;be=M
   for ms,x in a:
    s=-Z(V(b,x),w,d-1,-be,-al,0)
    if s>r2:r2=s;r1=ms
    if s>al:al=s
   r0=r1
 except A:pass
 return r0
def p(t,y):
 E2=os.environ.get('MAKEFUN_ENV_URL') or sys.exit('MAKEFUN_ENV_URL is not set')
 r=u.Request(E2+t,data=json.dumps(y).encode(),headers={'content-type':'application/json'})
 try:
  with u.urlopen(r) as s:return json.load(s)
 except Exception as e:sys.exit(f'{t}: {e}')
while True:
 g=p('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  g=p('/move',{'game':g['game'],'move':h(g['position'],g['legal_moves'])})
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)

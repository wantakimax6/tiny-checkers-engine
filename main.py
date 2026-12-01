import json as j,os,urllib.request as u
E=os.environ["MAKEFUN_ENV_URL"]
S=[];U=[];A=[]
for q in range(32):
 r,f=q//4,(q%4)*2+q//4%2;s=[];t=[];a=0
 for d in(-1,1):
  for e in(-1,1):
   x,y=r+d,f+e
   if 0<=x<8 and 0<=y<8:s.append(v:=x*4+y//2);a|=1<<v
   else:s.append(-1)
   x,y=r+2*d,f+2*e;t.append(x*4+y//2 if 0<=x<8 and 0<=y<8 else-1)
 S.append(s);U.append(t);A.append(a)
Y=((0,1,2,3),(2,3),(0,1))
N=tuple(chr(97+(q%4)*2+q//4%2)+str(q//4+1)for q in range(32))
P=tuple((q//4)*7+(6 if q//4<2 else 0)for q in range(32))
K=tuple(12-2*abs(((q%4)*2+q//4%2)-3.5)-2*abs(q//4-3.5)for q in range(32))
def T(p,b,m):
 return[[sum(b+(-p[(i*8+k)^31]if m else p[i*8+k])for k in range(8)if v>>k&1)for v in range(256)]for i in range(4)]
TT=[T(*a)for a in((P,100,0),(K,200,0),(P,-100,1),(K,-200,1))]
D=0;B=50000;G={};J=[0]*64
L=lambda m:-m[2]
class O(Exception):pass
def ck():
 global D;D+=1
 if D>B:raise O
def jp(b,s,q,k,h,v,o):
 e,f=b[2-2*s],b[3-2*s];g=e|f;z=b[0]|b[1]|b[2]|b[3];d=Y[0 if k else 1+s];w=0;oi=2*s+k
 for a in d:
  i=S[q][a];t=U[q][a]
  if i>=0 and t>=0 and(g>>i)&1 and not(z>>t)&1:
   w=1;kv=(f>>i)&1;nb=list(b);nb[2-2*s+kv]^=1<<i;nb=tuple(nb)
   r=not k and(t>=28 if s==0 else t<4)
   if r:
    fn=list(nb);fn[2*s+1]|=1<<t;fn=tuple(fn)
    o.append((h+(t,),fn,v+(30 if kv else 10),1))
   else:jp(nb,s,t,k,h+(t,),v+(30 if kv else 10),o)
 if not w:
  fn=list(b);fn[oi]|=1<<q;fn=tuple(fn)
  o.append((h,fn,v,1))
def gc(b,s):
 e,f=b[2*s],b[2*s+1];w=b[2-2*s],b[3-2*s];v=w[0]|w[1];o=[];z=e|f
 while z:
  l=z&-z;q=l.bit_length()-1;z^=l
  if v&A[q]:
   k=(f>>q)&1;nb=list(b);nb[2*s+k]^=1<<q;nb=tuple(nb)
   jp(nb,s,q,k,(q,),0,o)
 return[m for m in o if len(m[0])>1]
def hq(b,s):
 o=b[0]|b[1]|b[2]|b[3];z=b[2*s]|b[2*s+1];f=b[2*s+1]
 while z:
  l=z&-z;q=l.bit_length()-1;z^=l
  for a in Y[0 if(f>>q)&1 else 1+s]:
   t=S[q][a]
   if t>=0 and not(o>>t)&1:return 1
 return 0
def gm(b,s):
 z=gc(b,s)
 if z:return z
 e,f=b[2*s],b[2*s+1];o=b[0]|b[1]|b[2]|b[3];r=[];w=e|f
 while w:
  l=w&-w;q=l.bit_length()-1;w^=l;k=(f>>q)&1
  for a in Y[0 if k else 1+s]:
   t=S[q][a]
   if t>=0 and not(o>>t)&1:
    cr=not k and(t>=28 if s==0 else t<4);nb=list(b);oi=2*s+k;nb[oi]^=1<<q;nb[oi+1 if cr else oi]|=1<<t;nb=tuple(nb)
    r.append(((q,t),nb,0,0))
 return r
def qs(b,s,a,c,p,n):
 ck()
 if n>=40:return 0
 v=0
 for i in range(4):
  t=TT[i];o=b[i];v+=t[0][o&255]+t[1][(o>>8)&255]+t[2][(o>>16)&255]+t[3][o>>24]
 if s:v=-v
 if v>=c:return c
 if v>a:a=v
 if p>32:return a
 z=gc(b,s)
 if not z:return -1e5+p if not hq(b,s) else a
 z.sort(key=L)
 for m in z:
  v=-qs(m[1],1-s,-c,-a,p+1,0)
  if v>=c:return c
  if v>a:a=v
 return a
def sr(b,s,d,a,c,p,n):
 ck()
 if n>=40:return 0
 if d==0:return qs(b,s,a,c,p,n)
 k=b+(s,);e=G.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=c:return e[1]
  if e[2]==2 and e[1]<=a:return e[1]
 z=gm(b,s)
 if not z:return -1e5+p
 z.sort(key=lambda m:L(m)-(m[0]==J[p])*999);a0=a;v=-1e5
 for m in z:
  w=-sr(m[1],1-s,d-1,-c,-a,p+1,0 if m[3] else n+1)
  if w>v:v=w
  if v>a:a=v
  if a>=c:J[p]=m[0];break
 f=2*(v<=a0)or 1*(v>=c)
 if len(G)<3e5:G[k]=(d,v,f)
 return v
def pp(p):
 f,t,n=p.split();m=k=x=y=0
 for i,ch in enumerate(f):
  if ch=="b":m|=1<<i
  elif ch=="B":k|=1<<i
  elif ch=="w":x|=1<<i
  elif ch=="W":y|=1<<i
 return(m,k,x,y,0 if t=="b" else 1,int(n))
def cm(p,l):
 global D,G
 m,k,x,y,s,n=pp(p);b=(m,k,x,y);z=gm(b,s)
 if len(z)==1:return"".join(N[q]for q in z[0][0])
 if{"".join(N[q]for q in w[0])for w in z}!=set(l):return l[0]
 D=0;G={};w=z;sc=[0]*len(z);q=[*range(len(z))]
 for d in range(1,41):
  q.sort(key=lambda i:-sc[i])
  try:
   a=-1e5;bw=w;cs=[0]*len(z)
   for i in q:
    w2=z[i];v=-sr(w2[1],1-s,d-1,-1e5,-a,1,0 if w2[3] else n+1);cs[i]=v
    if v>a:a=v;bw=w2
   w,sc=bw,cs
  except O:break
 return"".join(N[q]for q in w[0])
def pt(p,y):
 with u.urlopen(u.Request(E+p,data=j.dumps(y).encode()))as r:return j.load(r)
while(g:=pt("/game",{}))["status"]!="done":
 while g["status"]=="your_move":
  g=pt("/move",{"game":g["game"],"move":cm(g["position"],g["legal_moves"])})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}")

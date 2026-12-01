import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
N=[];S=[]
for i in range(32):
 r=i//4;f=(i%4)*2+(r&1);n=[];s=[]
 for a,b in((1,-1),(1,1),(-1,-1),(-1,1)):
  x=r+a;y=f+b
  if 0<=x<8 and 0<=y<8:
   j=x*4+(y-(x&1))//2;s.append(j)
   x+=a;y+=b
   if 0<=x<8 and 0<=y<8:n.append((j,x*4+(y-(x&1))//2))
 N.append(tuple(n));S.append(tuple(s))
def J(b,s,i):
 r=[];p=b[i]
 for m,l in N[i]:
  if b[l]==0 and b[m]*s<0 and(p*p==4 or(l//4-i//4)*s>0):
   c=b[:];p=c[i];c[i]=0;c[m]=0
   if s>0 and l>27 or s<0 and l<4:c[l]=2*s;r.append((i,l))
   else:
    c[l]=p;q=J(c,s,l)
    if q:r+=[(i,)+x for x in q]
    else:r.append((i,l))
 return r
def M(b,s):
 r=[]
 for i,p in enumerate(b):
  if p*s>0:r+=J(b,s,i)
 if r:return r
 for i,p in enumerate(b):
  if p*s>0:
   for l in S[i]:
    if b[l]==0 and(p*p==4 or(l//4-i//4)*s>0):r.append((i,l))
 return r
def A(b,v):
 c=b[:];p=c[v[0]];c[v[0]]=0
 for a,z in zip(v,v[1:]):
  if abs(a//4-z//4)==2:
   for m,l in N[a]:
    if l==z:c[m]=0
 if p==1 and v[-1]>27:p=2
 if p==-1 and v[-1]<4:p=-2
 c[v[-1]]=p
 return c
def E(b):
 s=0;n=0
 for i,p in enumerate(b):
  r=i//4;f=(i%4)*2+(r&1)
  if p:n+=1
  if p==1:s+=100+6*r
  elif p==2:s+=150+max(0,5-abs(f-3)-abs(r-3))
  elif p==-1:s-=100+6*(7-r)
  elif p==-2:s-=150+max(0,5-abs(f-3)-abs(r-3))
 return s+s*(24-n)//32
def jn(v):
 return sum(1 for a,z in zip(v,v[1:]) if abs(a//4-z//4)==2)
T={};C=[0];BD=12000
class X(Exception):pass
def R(b,s,d,a,e,pl):
 C[0]+=1
 if C[0]>BD:raise X
 k=(tuple(b),s);t=T.get(k)
 if t and t[0]>=d:
  if t[2]==0:return t[1]
  if t[2]==1:a=max(a,t[1])
  else:e=min(e,t[1])
  if a>=e:return t[1]
 ms=M(b,s)
 if not ms:return -99900+pl
 if d<=0:
  ms=[v for v in ms if jn(v)]
  if not ms:return s*E(b)
 o=a;bm=None
 ms.sort(key=lambda v:(-jn(v),v[-1]))
 if t and t[3] in ms:ms=[t[3]]+[v for v in ms if v!=t[3]]
 for v in ms:
  x=-R(A(b,v),-s,d-1,-e,-a,pl+1)
  if x>a:
   a=x;bm=v
   if a>=e:break
 T[k]=(d,a,1 if a>=e else 2 if a<=o else 0,bm)
 return a
def best(b,s):
 ms=M(b,s)
 if len(ms)==1:return ms[0]
 C[0]=0;bm=ms[0]
 for d in(2,4,6,8,10,12):
  try:
   a=-10**9;bb=None
   for v in ms:
    x=-R(A(b,v),-s,d-1,-10**9,-a,1)
    if x>a:a=x;bb=v
   bm=bb
  except X:break
 return bm
def post(p,y):
 q=urllib.request.Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 with urllib.request.urlopen(q) as r:return json.load(r)
def nm(i):return chr(97+(i%4)*2+(i//4&1))+str(i//4+1)
D={"b":1,"B":2,"w":-1,"W":-2}
while True:
 g=post("/game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":
  b=[D.get(c,0) for c in g["position"].split()[0]]
  s=1 if g["colour"]=="black" else -1
  try:m="".join(nm(i) for i in best(b,s))
  except Exception:m=""
  if m not in g["legal_moves"]:m=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":m})
 print("game",g.get("game"),g.get("outcome"),g.get("reason"),file=sys.stderr)
print("done",g.get("wins"),g.get("draws"),g.get("losses"),file=sys.stderr)

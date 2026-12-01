import json,os,urllib.request as r
U=os.environ["MAKEFUN_ENV_URL"]
def post(p,d):
 q=r.Request(U+p,data=json.dumps(d).encode())
 with r.urlopen(q) as x:return json.load(x)
M=100000
ST=[[-1]*4 for _ in range(32)]
JM=[[-1]*4 for _ in range(32)]
AV=(0,0,2,4,7,11,16,0)
PM=[];PK=[]
for q in range(32):
 a=q>>2;f=(q&3)*2+(a&1)
 for d,(x,y) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  u,v=a+x,f+y
  if 0<=u<8 and 0<=v<8:ST[q][d]=u*4+(v>>1)
  u+=x;v+=y
  if 0<=u<8 and 0<=v<8:JM[q][d]=u*4+(v>>1)
 m=AV[a]+(3 if 2<=a<=5 and 2<=f<=5 else 0)-(1 if f in(0,7) else 0)
 if a==0:m+=8 if f in(2,6) else(4 if f==4 else 0)
 PM.append(m);PK.append(3*(min(f,7-f)+min(a,7-a))-6)
CR=(0xF0000000,15)
DR=((0,1),(2,3),(0,1,2,3))
b=w=k=s=q=g=0
n=L=A=0
T={};K=[0]*256;H=[0]*2048;V=[]
def P(p):
 global b,w,k,s,q
 b=w=k=0;t=p.split()
 for i,c in enumerate(t[0]):
  if c=='b':b|=1<<i
  elif c=='B':b|=1<<i;k|=1<<i
  elif c=='w':w|=1<<i
  elif c=='W':w|=1<<i;k|=1<<i
 s=t[1]=='w';q=int(t[2])
def J(q,a,p,h,f,l,o,t,c,y,v):
 z=0
 for d in range(f,l+1):
  e=JM[q][d]
  if e<0 or(o>>e)&1:continue
  m=ST[q][d]
  if not(t>>m)&1:continue
  z=1;u=c|(1<<m)
  if not h and(y>>e)&1:v.append((p+(e,),u,1))
  else:J(e,a,p+(e,),h,f,l,o&~(1<<m),t&~(1<<m),u,y,v)
 if not z and c:v.append((p,c,0))
def G():
 u=b if not s else w;t=w if not s else b;o=u|t;y=CR[s];f=2 if s else 0;v=[]
 m=u
 while m:
  e=m&-m;z=e.bit_length()-1;m^=e;h=(k>>z)&1
  if h:J(z,z,(z,),1,0,3,o&~(1<<z),t,0,y,v)
  else:J(z,z,(z,),0,f,f+1,o&~(1<<z),t,0,y,v)
 if v:return list({(x[0],x[1]):x for x in v}.values())
 r=[];m=u
 while m:
  e=m&-m;z=e.bit_length()-1;m^=e;h=(k>>z)&1
  for d in DR[2 if h else s]:
   e2=ST[z][d]
   if e2>=0 and not(o>>e2)&1:r.append(((z,e2),0,1 if not h and(y>>e2)&1 else 0))
 return r
def Mk(v):
 global b,w,k,s,q,g
 a,v2,c=v[0][0],v[0][-1],v[1]
 V.append((b,w,k,s,q));h=(k>>a)&1
 if not s:b=(b^(1<<a))|(1<<v2);w&=~c
 else:w=(w^(1<<a))|(1<<v2);b&=~c
 k&=~c
 if h:k^=1<<a|1<<v2
 elif v[2]:k|=1<<v2
 q=0 if c else q+1;s^=1;g+=1
def X():
 global b,w,k,s,q,g
 b,w,k,s,q=V.pop();g-=1
def W(x,y):return x+y if x>M-128 else(x-y if x<-M+128 else x)
def E():
 a=0;p=0;m=b
 while m:
  e=m&-m;z=e.bit_length()-1;m^=e
  if(k>>z)&1:a+=130;p+=PK[z]
  else:a+=100;p+=PM[z]
 m=w
 while m:
  e=m&-m;z=e.bit_length()-1;m^=e
  if(k>>z)&1:a-=130;p-=PK[31-z]
  else:a-=100;p-=PM[31-z]
 return(a+a*(24-(b|w).bit_count())//96+p)*(1 if not s else-1)
def O(v,y,m):
 def ky(x):
  if m and x==m:return-600
  if x[1]:return-500-x[1].bit_count()*4-(x[1]&k).bit_count()*2-(1 if x[2] else 0)
  if x[2]:return-400
  if x in K[y*2:y*2+2]:return-300
  return-min(H[s*1024+(x[0][0]|(x[0][-1]<<5))],299)
 v.sort(key=ky)
def S(d,a,e,y):
 global n,A
 n+=1
 if L and n>=L:A=1;return 0
 if q>=40:return 0
 v=G()
 if not v:return-M+y
 if g>=400:return 0
 if d<=0 and not v[0][1]:return E()
 if d<0:d=0
 z=(b,w,k,s,q);t=T.get(z)if g<=272 else 0;m=t[3]if t else 0
 if t and t[0]>=d:
  c=W(t[2],-y)
  if t[1]==1 or(t[1]==2 and c>=e)or(t[1]==3 and c<=a):return c
 O(v,y,m);B=-M-1;F=v[0];a0=a
 for i,x in enumerate(v):
  Mk(x);c=-S(d-1,-a-1,-a,y+1)if i else-S(d-1,-e,-a,y+1);X()
  if A:return 0
  if a<c<e:
   Mk(x);c=-S(d-1,-e,-a,y+1);X()
   if A:return 0
  if c>B:B=c;F=x
  if c>a:a=c
  if a>=e:
   if not x[1] and not x[2]:
    if K[y*2]!=x:K[y*2+1]=K[y*2];K[y*2]=x
    H[s*1024+(x[0][0]|(x[0][-1]<<5))]+=d*d+1
   break
 if g>272:return B
 T[z]=(d,3 if B<=a0 else(2 if B>=e else 1),W(B,y),F)
 return B
def R(y):
 global n,A,L,g
 g=y;v=G()
 if len(v)==1:return v[0]
 z=[(x,0)for x in v];n=0;A=0;B=z[0][0];d=1
 while d<=64:
  L=0 if d==1 else 12000;a=-M-1
  for i,(x,_)in enumerate(z):
   Mk(x);c=-S(d-1,-M-1,-a,1);X()
   if A:break
   z[i]=(x,c)
   if c>a:a=c
  if A:break
  z.sort(key=lambda t:-t[1]);B=z[0][0]
  if z[0][1]>=M-128:break
  d+=1
 return B
F="abcdefgh"
while 1:
 t=post("/game",{})
 if t["status"]=="done":break
 while t["status"]=="your_move":
  P(t["position"]);v=R(t["plies"]);m="".join(F[((z&3)*2+((z>>2)&1))]+str((z>>2)+1)for z in v[0])
  if m not in t["legal_moves"]:m=t["legal_moves"][0]
  t=post("/move",{"game":t["game"],"move":m})

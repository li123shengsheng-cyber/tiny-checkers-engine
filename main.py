import json as j,os
from urllib.request import*
U=os.environ.get("MAKEFUN_ENV_URL")or exit(9)
H=lambda p,b:j.load(urlopen(Request(U+p,data=j.dumps(b).encode())))
S=[-1]*128;J=[-1]*128
for q in range(32):
 a=q>>2;f=(q&3)*2+(a&1)
 for d in range(4):
  u=1 if d<2 else-1;v=-1 if d%2==0 else 1
  x=a+u;y=f+v
  if 0<=x<8 and 0<=y<8:S[q*4+d]=x*4+(y>>1)
  x=a+2*u;y=f+2*v
  if 0<=x<8 and 0<=y<8:J[q*4+d]=x*4+(y>>1)
P=(4,6,6,6,1,1,1,-1,2,8,8,4,8,12,12,6,11,17,17,13,19,23,23,17,24,26,26,26,0,0,0,-2)
V=(-8,0,4,-4,0,8,4,-4,0,8,12,4,8,16,12,4,4,12,16,8,4,12,8,0,-4,4,8,0,-4,4,0,-8)
Z=[(i+1)*11400714819323198485%(1<<64)for i in range(128)]
B=lambda m:(m&-m).bit_length()-1
def D(p):
 s,d,t=p.split();b=w=k=0
 for i,c in enumerate(s):
  v=ord(c)
  if v!=46:
   q=1<<i
   if v&1:w|=q
   else:b|=q
   if v<90:k|=q
 return b,w,k,0 if d=='b' else 1,int(t)
def E(b,w,k,s):
 v=0;p=0
 for m,g in((b,1),(w,-1)):
  while m:
   q=B(m);m&=m-1;z=q if g>0 else 31-q
   if k>>q&1:v+=g*140;p+=g*V[z]
   else:v+=g*100;p+=g*P[z]
 v=v+p+v*(24-(b|w).bit_count())//64
 return v if s==0 else-v
def DZ(g,s):
 return(0 if g or s==0 else 2,3 if g else 1 if s==0 else 3)
def X(s,q,g,a,z,o,e,T,c,L,pa):
 f=0
 for d in range(a,z+1):
  l=J[q*4+d]
  if l<0 or o>>l&1:continue
  m=S[q*4+d]
  if not e>>m&1:continue
  f=1;u=T|1<<m;w=None if pa is None else pa+[l]
  if not g and c>>l&1:L.append((s|l<<5|1024,u,w))
  else:X(s,l,g,a,z,o&~(1<<m),e&~(1<<m),u,c,L,w)
 if not f and T:L.append((s|q<<5,T,pa))
def G(b,w,k,s,P=0):
 u=b if s==0 else w;e=w if s==0 else b;o=b|w;c=15<<28 if s==0 else 15;L=[];p=u
 while p:
  q=B(p);p&=p-1;g=k>>q&1;a,z=DZ(g,s)
  X(q,q,g,a,z,o&~(1<<q),e,0,c,L,[q] if P else None)
 if L:return L,1
 p=u
 while p:
  q=B(p);p&=p-1;g=k>>q&1;a,z=DZ(g,s)
  for d in range(a,z+1):
   t=S[q*4+d]
   if t>=0 and not o>>t&1:L.append((q|t<<5|(1024 if not g and c>>t&1 else 0),0,[q,t] if P else None))
 return L,0

M=10**5
TT={}
N=8000
def solve(b,w,k,s,t,g,mv):
 if len(TT)>300000:TT.clear()
 K=[[0,0]for _ in range(256)];y=[0]*2048;n=[0,0,False]
 def nm(b,w,k,s,t,g,l,d,a,e,h):
  n[0]+=1
  if n[1] and n[0]>=n[1]:n[2]=True;return 0
  if t>=40 or g>=400:return 0
  mv,cp=G(b,w,k,s)
  if not mv:return -M+l
  if d<=0 and not cp:return E(b,w,k,s)
  key=h^t;x=TT.get(key);tp=-1;tc=0
  if x:
   v=x[0]
   if x[1]>=d and(x[2]==1 or x[2]==2 and v>=e or x[2]==3 and v<=a):return v
   tp=x[3];tc=x[4]
  om=[]
  for pc,tk,_ in mv:
   if pc==tp and tk==tc:v=6e8
   elif tk:v=5e8+tk.bit_count()*8+(tk&k).bit_count()*4+(pc>>10&1)
   elif pc>>10&1:v=4e8
   elif pc==K[l][0]:v=3e8+1
   elif pc==K[l][1]:v=3e8
   else:v=y[s*1024+(pc&1023)]
   om.append((-v,pc,tk))
  om.sort();a0=a;bs=-M-1;bp=om[0][1];bt=om[0][2]
  for _,pc,tk in om:
   f=pc&31;to=pc>>5&31;c=pc>>10&1;gg=k>>f&1;v=gg or c
   nk=(k&~tk&~(1<<f))|(v<<to)
   nh=h^Z[(s*2+gg)*32+f]^Z[(s*2+v)*32+to]^1<<63
   z=tk
   while z:
    q=B(z);z&=z-1
    nh^=Z[((1-s)*2+(k>>q&1))*32+q]
   if s==0:nb=b^1<<f|1<<to;nw=w&~tk
   else:nw=w^1<<f|1<<to;nb=b&~tk
   sc=-nm(nb,nw,nk,1-s,0 if tk else t+1,g+1,l+1,d-1,-e,-a,nh)
   if n[2]:return 0
   if sc>bs:bs=sc;bp=pc;bt=tk
   if sc>a:a=sc
   if a>=e:
    if not tk and not pc>>10&1:
     K[l][1]=K[l][0];K[l][0]=pc
     y[s*1024+(pc&1023)]+=d*d+1
    break
  fl=3 if bs<=a0 else 2 if bs>=e else 1
  TT[key]=(bs,d,fl,bp,bt)
  return bs
 h=0
 for m,a in((b,0),(w,2)):
  while m:
   q=B(m);m&=m-1
   h^=Z[(a+(k>>q&1))*32+q]
 if s:h^=1<<63
 bs=mv[0][:2]
 for d in range(1,17):
  n[1]=0 if d==1 else N;n[0]=0;n[2]=False
  v=nm(b,w,k,s,t,g,0,d,-M-1,M+1,h)
  if n[2]:break
  x=TT.get(h^t)
  if x:bs=(x[3],x[4])
  if v>=M-200:break
 return bs
def C(p,lg,gp):
 b,w,k,s,t=D(p)
 mv,cp=G(b,w,k,s,1)
 pc,tk=mv[0][:2] if len(mv)==1 else solve(b,w,k,s,t,gp,mv)
 pa=([m[2]for m in mv if m[0]==pc and m[1]==tk]or[mv[0][2]])[0]
 x="".join(chr(97+(q&3)*2+((q>>2)&1))+str((q>>2)+1)for q in pa)
 return x if x in lg else lg[0]
while 1:
 g=H("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=H("/move",{"game":g["game"],"move":C(g["position"],g["legal_moves"],g["plies"])})

import json,os,urllib.request
U=os.environ["MAKEFUN_ENV_URL"]
F="abcdefgh"
XY=[((i%4)*2+(i//4&1),i//4) for i in range(32)]
ID={p:i for i,p in enumerate(XY)}
JP=[[] for _ in range(32)];MD={}
STK=[[] for _ in range(32)]
for i,(x,y) in enumerate(XY):
 for dx in(-1,1):
  for dy in(-1,1):
   a=ID.get((x+dx,y+dy),-1);b=ID.get((x+2*dx,y+2*dy),-1)
   if a>=0:STK[i].append(a)
   if b>=0:JP[i].append((a,b));MD[i,b]=a
def ms(mv):return "".join(F[XY[i][0]]+str(XY[i][1]+1) for i in mv)
def bits(b):
 while b:l=b&-b;yield l.bit_length()-1;b^=l
def get(B,i):
 for k in range(4):
  if B[k]>>i&1:return k
 return -1
def caps(B,s):
 bm,bk,wm,wk=B;res=[]
 own=(wm,wk)if s else(bm,bk);ek=(0,1)if s else(2,3)
 for men in(0,1):
  for sq in bits(own[men]):
   st=[(B,sq,men==1,(sq,),0)]
   while st:
    b2,cur,kg,path,cap=st.pop();ex=0;em=b2[ek[0]]|b2[ek[1]];oc=b2[0]|b2[1]|b2[2]|b2[3]
    for mid,land in JP[cur]:
     if(kg or XY[land][1]-XY[cur][1]==(2,-2)[s])and em>>mid&1 and not oc>>land&1:
      ex=1;nb=list(b2);nb[ek[0]if b2[ek[0]]>>mid&1 else ek[1]]&=~(1<<mid)
      k=2*s+kg;nb[k]&=~(1<<cur);cr=0
      if not kg and XY[land][1]==(7,0)[s]:nb[2*s+1]|=1<<land;cr=1
      else:nb[k]|=1<<land
      if cr:res.append(path+(land,))
      else:st.append((tuple(nb),land,kg,path+(land,),1))
    if not ex and cap:res.append(path)
 return res
def quiets(B,s):
 bm,bk,wm,wk=B;occ=bm|bk|wm|wk;res=[]
 own=(wm,wk)if s else(bm,bk)
 for men in(0,1):
  for sq in bits(own[men]):
   for d in STK[sq]:
    if not occ>>d&1 and(men or XY[d][1]-XY[sq][1]==(1,-1)[s]):res.append((sq,d))
 return res
def legal(B,s):
 c=caps(B,s);return c if c else quiets(B,s)
def apply(B,s,path):
 nb=list(B);k=get(nb,path[0]);kg=k&1;nb[k]&=~(1<<path[0]);cap=0
 for a,b in zip(path,path[1:]):
  if abs(XY[b][1]-XY[a][1])==2:
   j=get(nb,MD[a,b]);nb[j]&=~(1<<MD[a,b]);cap=1
 if not kg and XY[path[-1]][1]==(7,0)[s]:nb[2*s+1]|=1<<path[-1]
 else:nb[k]|=1<<path[-1]
 return tuple(nb),cap
ADV=[10,2,6,11,17,25,36]
CB=[-4,0,3,5,5,3,0,-4]
def ev(B):
 bm,bk,wm,wk=B;sc=0
 for bb,sg in((bm,1),(wm,-1)):
  for i in bits(bb):x,y=XY[i];sc+=sg*(100+ADV[y if sg>0 else 7-y]+CB[x])
 for bb,sg in((bk,1),(wk,-1)):
  for i in bits(bb):x,y=XY[i];sc+=sg*(185+CB[x]//2)
 return sc
TT={};ND=[0];BUD=[0];M=10**5
AB=Exception
def qs(B,s,a,b,q,p):
 ND[0]+=1
 if ND[0]>BUD[0]:raise AB
 c=caps(B,s)
 if not c:return ev(B)if s==0 else -ev(B)
 best=-M
 for mv in c:
  nb,cp=apply(B,s,mv);v=-qs(nb,1-s,-b,-a,0,p+1)
  if v>best:best=v
  if v>a:a=v
  if a>=b:break
 return best
def neg(B,s,d,a,b,q,p):
 if q>=40:return 0
 if d<=0:return qs(B,s,a,b,q,p)
 ND[0]+=1
 if ND[0]>BUD[0]:raise AB
 k=(B,s);t=TT.get(k);tm=None
 if t:
  td,tv,tf,tm=t
  if td>=d:
   if tf==0:return tv
   if tf==1:a=max(a,tv)
   else:b=min(b,tv)
   if a>=b:return tv
 mv=legal(B,s)
 if not mv:return -M+p
 if tm in mv:mv.remove(tm);mv.insert(0,tm)
 best=-M;bmv=mv[0];a0=a
 for m in mv:
  nb,cp=apply(B,s,m);v=-neg(nb,1-s,d-1,-b,-a,0 if cp else q+1,p+1)
  if v>best:best=v;bmv=m
  if v>a:a=v
  if a>=b:break
 TT[k]=(d,best,(best>=b)-(best<=a0),bmv)
 return best
def choose(pos,leg):
 f=pos.split();B=[0]*4
 for i,ch in enumerate(f[0]):
  if ch!=".":B["bBwW".index(ch)]|=1<<i
 B=tuple(B);s=f[1]!="b";q=int(f[2])
 ours={ms(mv):mv for mv in legal(B,s)}
 cand=[ours[x] for x in leg if x in ours] or[*ours.values()]
 if len(cand)==1:return ms(cand[0])
 n=sum(x.bit_count() for x in B)
 BUD[0]=[36000,22000,13000,8800][(n>7)+(n>12)+(n>18)]
 if len(TT)>4*10**5:TT.clear()
 ND[0]=0;best=cand[0]
 try:
  for d in range(1,30):
   bv=None;a=-M
   for mv in cand:
    nb,cp=apply(B,s,mv);v=-neg(nb,1-s,d-1,-M,-a,0 if cp else q+1,1)
    if bv is None or v>a:a=v;bv=mv
   best=bv;cand.remove(bv);cand.insert(0,bv)
 except AB:pass
 return ms(best)
def post(p,b):
 r=urllib.request.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with urllib.request.urlopen(r) as x:return json.load(x)
while True:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})

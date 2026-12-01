import os,json,urllib.request as U
S=[];J=[];NM=[];BM=[];BK=[];L=lambda m:(m&-m).bit_length()-1
h=lambda rr,ff:rr*4+(ff>>1)if 0<=rr<8 and 0<=ff<8 else -1
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1);NM.append("abcdefgh"[f]+str(r+1))
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):S.append(h(r+dr,f+df));J.append(h(r+2*dr,f+2*df))
 m=(0,0,2,4,7,11,16,0)[r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(1 if f in(0,7)else 0)
 if r==0:m+=8 if f in(2,6)else 4 if f==4 else 0
 BM.append(100+m);BK.append(130+3*(min(f,7-f)+min(r,7-r))-6)
def ev(b,w,k,sd):
 s=0;m=b
 while m:q=L(m);m&=m-1;s+=BK[q]if k>>q&1 else BM[q]
 m=w
 while m:q=L(m);m&=m-1;s-=BK[31-q]if k>>q&1 else BM[31-q]
 s+=(100*(b.bit_count()-w.bit_count())+30*((b&k).bit_count()-(w&k).bit_count()))*(24-(b|w).bit_count())//96
 return -s if sd else s
CR=lambda s,t:t>=28 if s<1 else t<4
def gen(b,w,k,sd):
 us,th=(b,w)if sd==0 else(w,b);oc=b|w;out=[]
 rg=lambda kg:(0 if kg or sd==0 else 2,3 if kg or sd else 1)
 def jp(st,q,kg,o2,t2,cap,path):
  any_=0;d0,d1=rg(kg)
  for d in range(d0,d1+1):
   la=J[q*4+d];mid=S[q*4+d]
   if la<0 or o2>>la&1 or not t2>>mid&1:continue
   any_=1;c2=cap|1<<mid
   if not kg and CR(sd,la):out.append((st|la<<5|1<<10|c2<<11,path+(la,)))
   else:jp(st,la,kg,o2&~(1<<mid),t2&~(1<<mid),c2,path+(la,))
  if not any_ and cap:out.append((st|q<<5|cap<<11,path))
 m=us
 while m:q=L(m);m&=m-1;jp(q,q,k>>q&1,oc&~(1<<q),th,0,(q,))
 if out:return out
 m=us
 while m:
  q=L(m);m&=m-1;kg=k>>q&1;d0,d1=rg(kg)
  for d in range(d0,d1+1):
   t=S[q*4+d]
   if t>=0 and not oc>>t&1:out.append((q|t<<5|(not kg and CR(sd,t))<<10,(q,t)))
 return out
def ap(b,w,k,sd,mv):
 f=mv&31;t=mv>>5&31;cap=mv>>11;k&=~cap
 if k>>f&1:k=k&~(1<<f)|1<<t
 elif mv>>10&1:k|=1<<t
 return(b&~(1<<f)|1<<t,w&~cap,k)if sd==0 else(b&~cap,w&~(1<<f)|1<<t,k)
MATE=100000;TT={};HI=[0]*2048;ND=0;LIM=0
def ng(b,w,k,sd,qt,dp,al,be,ply):
 global ND;ND+=1
 if ND>=LIM:raise OverflowError
 if qt>=40:return 0
 ms=gen(b,w,k,sd)
 if not ms:return -MATE+ply
 if dp<=0 and not ms[0][0]>>11:return ev(b,w,k,sd)
 key=(b,w,k,sd,qt);e=TT.get(key);bm=e[3]if e else 0
 if e and e[0]>=dp and(e[1]==0 or e[1]==1 and e[2]>=be or e[1]==2 and e[2]<=al):return e[2]
 ms.sort(key=lambda x:((m:=x[0])==bm,(m>>11).bit_count()*4+((m>>11)&k).bit_count()*3+(m>>10&1)if m>>11 else m>>10&1,HI[sd*1024+(m&1023)]),reverse=True)
 a0=al;best=-MATE-1;bp=ms[0][0]
 for mv,_ in ms:
  b2,w2,k2=ap(b,w,k,sd,mv)
  s=-ng(b2,w2,k2,sd^1,0 if mv>>11 else qt+1,dp-1,-be,-al,ply+1)
  if s>best:best,bp=s,mv
  al=max(al,s)
  if al>=be:
   if not mv>>11 and not mv>>10&1:HI[sd*1024+(mv&1023)]+=dp*dp+1
   break
 TT[key]=(dp,2 if best<=a0 else 1 if best>=be else 0,best,bp)
 return best
def pick(b,w,k,sd,qt):
 global ND,LIM;TT.clear();HI[:]=[0]*2048
 ms=gen(b,w,k,sd)
 if len(ms)==1:return ms[0]
 n=(b|w).bit_count();lim=6500 if n>14 else 10000 if n>8 else 16000
 ND=0;order=ms
 for dp in range(1,65):
  LIM=10**9 if dp==1 else lim;scored=[]
  try:
   for mv,path in order:
    b2,w2,k2=ap(b,w,k,sd,mv)
    s=-ng(b2,w2,k2,sd^1,0 if mv>>11 else qt+1,dp-1,-MATE-1,MATE+1,1)
    scored.append((s,mv,path))
  except OverflowError:break
  scored.sort(reverse=True);order=[x[1:]for x in scored];best=order[0]
  if scored[0][0]>=MATE-128:break
 return best
def parse(pos):
 t=pos.split();b=w=k=0
 for i,ch in enumerate(t[0]):b|=(ch in'bB')<<i;w|=(ch in'wW')<<i;k|=(ch in'BW')<<i
 return b,w,k,t[1]=='w',int(t[2])
URL=os.getenv('MAKEFUN_ENV_URL','').rstrip('/')
def post(path,obj):
 r=U.Request(URL+path,json.dumps(obj).encode(),{'Content-Type':'application/json'})
 try:
  with U.urlopen(r,timeout=30)as x:return json.loads(x.read())
 except Exception:return None
def main():
 g=post('/game',{})
 while g and g['status']!='done':
  if g['status']=='your_move':
   b,w,k,sd,qt=parse(g['position']);mv,path=pick(b,w,k,sd,qt)
   txt=''.join(NM[q]for q in path)
   if txt not in g['legal_moves']:txt=g['legal_moves'][0]
   g=post('/move',{'game':g['game'],'move':txt})or post('/move',{'game':g['game'],'move':g['legal_moves'][0]})or post('/game',{})
  else:g=post('/game',{})
if __name__=='__main__':main()

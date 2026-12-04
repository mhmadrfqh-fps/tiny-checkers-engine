import json,os,sys
from urllib.request import*
F='abcdefgh'
def f(i):return(i%4)*2+i//4%2
D=(1,1,-1,-1);C=(1,-1,1,-1)
N1=[[(lambda a,b:a*4+(b-a%2)//2 if 0<=a<8 and 0<=b<8 and(a+b)%2==0 else-1)(i//4+D[d],f(i)+C[d])for d in range(4)]for i in range(32)]
G=range(32)
R=(0,2,5,9,14,20,28,40)
Q=(0,3,6,8,8,6,3,0)
P=[R[i//4]+Q[f(i)]+6*(i<4)for i in G]
K=[max(0,14-abs(2*(i//4)-7)-abs(2*f(i)-7))for i in G]
V=[[0 if p==0 else p//abs(p)*((100+75*(abs(p)==2))+(K,P)[abs(p)!=2][i if p>0 else 31-i])for i in G]for p in range(-2,3)]
BG=36000
B=[0]*32;E=0;NP=0;ND=0;TT={};HI=[[0]*32 for _ in range(32)]
class A(Exception):pass
def ms(m):return ''.join(F[f(x)]+str(x//4+1)for x in m)
def md(a,c):
 r=(a//4+c//4)//2;q=(f(a)+f(c))//2;return r*4+(q-r%2)//2
def cr(p,k):return abs(p)==1 and k//4==(7 if p>0 else 0)
def jp(q,p,o):
 v=B[q]
 if cr(v,q):o.append(p);return
 d=(0,1,2,3)if abs(v)==2 else((0,1)if v>0 else(2,3));n=0
 for x in d:
  j=N1[q][x]
  if j<0:continue
  w=B[j]
  if w and w*v<0:
   k=N1[j][x]
   if k>=0 and B[k]==0:
    n=1;B[q]=0;B[j]=0;B[k]=v;jp(k,p+(k,),o);B[q]=v;B[j]=w;B[k]=0
 if not n:o.append(p)
def gm(s):
 c=[];t=[]
 for i in range(32):
  p=B[i]
  if p*s<=0:continue
  d=(0,1,2,3)if abs(p)==2 else((0,1)if s==1 else(2,3))
  for x in d:
   j=N1[i][x]
   if j<0:continue
   q=B[j]
   if q==0:t.append((i,j))
   elif q*s<0:
    k=N1[j][x]
    if k>=0 and B[k]==0:c.append((i,j,k))
 if c:
  o=[]
  for i,j,k in c:
   p=B[i];w=B[j];B[i]=0;B[j]=0;B[k]=p;jp(k,(i,k),o);B[i]=p;B[j]=w;B[k]=0
  return o,1
 return t,0
def cp(m):return len(m)>2 or abs(m[0]//4-m[1]//4)==2
def dm(s,m):
 global E,NP
 p=B[m[0]];B[m[0]]=0;E-=V[p+2][m[0]];c=[]
 for a,b in zip(m,m[1:]):
  if abs(a//4-b//4)==2:
   x=md(a,b);q=B[x];c.append((x,q));B[x]=0;E-=V[q+2][x];NP-=1
 w=cr(p,m[-1])
 if w:p=2*s
 B[m[-1]]=p;E+=V[p+2][m[-1]]
 return(m[0],c,w,B[m[-1]])
def um(s,m,u):
 global E,NP
 a,c,w,t=u;B[m[-1]]=0;E-=V[t+2][m[-1]]
 for x,q in c:B[x]=q;E+=V[q+2][x];NP+=1
 p=s if w else t;B[a]=p;E+=V[p+2][a]
def sr(s,d,a,b,y,n):
 global ND
 ND+=1
 if ND>BG:raise A
 ky=(tuple(B),s);e=TT.get(ky);t=None
 if e:
  if e[0]>=d and(e[2]==0 or(e[2]==1 and e[1]>=b)or(e[2]==2 and e[1]<=a)):return e[1]
  t=e[3]
 m,c=gm(s)
 if not m:return-100000+y
 if d<=0 and not c:
  v=s*E;return v+v*(24-NP)//48
 def k(x):
  if x==t:return-10**7
  if cp(x):return-1000*(len(x)-1)-100*sum(abs(B[md(p,q)])for p,q in zip(x,x[1:]))
  return-HI[x[0]][x[-1]]
 m.sort(key=k);r=-10**9;w=None;g=a
 for x in m:
  u=dm(s,x);n2=0 if cp(x) else n+1
  v=0 if n2>=40 else-sr(-s,d-1,-b,-g,y+1,n2)
  um(s,x,u)
  if v>r:r=v;w=x
  if v>g:
   g=v
   if g>=b:
    if not cp(x):HI[x[0]][x[-1]]+=d*d
    break
 TT[ky]=(d,r,2 if r<=a else 1 if r>=b else 0,w)
 return r
def ch(b,s,n,l):
 global E,NP,ND
 B[:]=b;E=0;NP=0
 for i,p in enumerate(b):
  if p:E+=V[p+2][i];NP+=1
 m,c=gm(s)
 if len(m)==1:return ms(m[0])
 ND=0;TT.clear();bs=m[0]
 try:
  for d in range(1,41):
   m.sort(key=lambda x:x!=bs);db=bs;v=-10**9;g=-10**9
   for j,x in enumerate(m):
    u=dm(s,x);n2=0 if cp(x) else n+1
    if n2>=40:q=0
    elif j==0:q=-sr(-s,d-1,-10**9,10**9,1,n2)
    else:
     q=-sr(-s,d-1,-g-1,-g,1,n2)
     if q>g:q=-sr(-s,d-1,-10**9,-g,1,n2)
    um(s,x,u)
    if q>v:v=q;db=x
    if q>g:g=q
   bs=db
 except A:pass
 return ms(bs)
U=os.getenv('MAKEFUN_ENV_URL')or''
def post(t,d):
 q=Request(U+t,data=json.dumps(d).encode(),headers={'content-type':'application/json'})
 try:
  with urlopen(q)as r:return json.load(r)
 except Exception as e:return{'__e__':str(e)}
def main():
 if not U:sys.exit('MAKEFUN_ENV_URL is not set')
 while 1:
  g=post('/game',{})
  if'__e__'in g:sys.exit('/game: '+g['__e__'])
  if g.get('status')=='done':break
  while g.get('status')=='your_move':
   p=g['position'].split();o={'b':1,'B':2,'w':-1,'W':-2,'.':0}
   b=[o[x]for x in p[0]];s=1 if p[1]=='b' else-1
   v=ch(b,s,int(p[2]),g['legal_moves']);x=post('/move',{'game':g['game'],'move':v})
   while'__e__'in x and g['legal_moves']:
    v=g['legal_moves'].pop(0);x=post('/move',{'game':g['game'],'move':v})
   if'__e__'in x:sys.exit('/move: '+x['__e__'])
   g=x
if __name__=='__main__':main()

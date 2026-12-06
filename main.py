import json,os,sys,urllib.request as U
E=os.environ["MAKEFUN_ENV_URL"]
def P(p,b):return json.load(U.urlopen(U.Request(E+p,json.dumps(b).encode(),{"content-type":"application/json"})))
def jm(B,i,s,m,t,o):
    f=0;r,c=divmod(i,8)
    for d in((s,)if m else(1,-1)):
        for e in(1,-1):
            r2=r+2*d;c2=c+2*e;k=(r+d)*8+c+e
            if 0<=r2<8 and 0<=c2<8 and B[k]*s<0 and B[r2*8+c2]==0:
                C=B[:];C[i]=0;C[k]=0;j=r2*8+c2;f=1
                if m and r2==(7 if s>0 else 0):C[j]=2*s;o.append((t+[j],C))
                else:C[j]=B[i];jm(C,j,s,m,t+[j],o)
    if not f and len(t)>1:o.append((t,B))
def gen(B,s):
    o=[];q=[]
    for i in range(64):
        p=B[i]
        if p*s>0:
            jm(B,i,s,abs(p)<2,[i],o)
            if not o:
                r,c=divmod(i,8)
                for d in((s,)if abs(p)<2 else(1,-1)):
                    for e in(1,-1):
                        r2=r+d;c2=c+e
                        if 0<=r2<8 and 0<=c2<8 and B[r2*8+c2]==0:
                            C=B[:];C[i]=0;j=r2*8+c2
                            C[j]=2*s if abs(p)<2 and r2==(7 if s>0 else 0) else p
                            q.append(([i,j],C))
    return o or q
def ev(B):
    v=0
    for i in range(64):
        p=B[i]
        if p:
            r,c=divmod(i,8);a=abs(p)
            x=100+r*4 if p>0 else 100+(7-r)*4
            if a>1:x=170
            x+=3-abs(c-3.5)*.8 if a<2 else 3-abs(c-3.5)-abs(r-3.5)
            v+=x if p>0 else-x
    return v
N=[0]
def ab(B,s,d,a,b):
    N[0]+=1
    g=gen(B,s)
    if not g:return-9999-d
    if d<=0 and len(g[0][0])<3 and abs(g[0][0][0]-g[0][0][1])<10:return ev(B)*s
    if N[0]>L:return ev(B)*s
    for t,C in g:
        v=-ab(C,-s,d-1+(len(t)>2 or abs(t[0]-t[1])>9),-b,-a)
        if v>a:
            a=v
            if a>=b:break
    return a
L=9000
def ch(pos,lg):
    z,sd,_=pos.split();B=[0]*64
    for i,x in enumerate(z):
        r=i//4;B[r*8+(i%4)*2+r%2]={'b':1,'B':2,'w':-1,'W':-2}.get(x,0)
    s=1 if sd=='b'else-1;g=gen(B,s);bm=None
    N[0]=0
    for d in range(1,30):
        bv=-1e9;m=None;N[0]=0;ok=1
        for t,C in g:
            n="".join("abcdefgh"[k%8]+str(k//8+1)for k in t)
            if n not in lg:continue
            v=-ab(C,-s,d-1,-1e9,-bv)
            if N[0]>L:ok=0;break
            if v>bv:bv=v;m=n
        if ok:bm=m
        else:break
    return bm or lg[0]
while 1:
    g=P("/game",{})
    if g["status"]=="done":break
    while g["status"]=="your_move":g=P("/move",{"game":g["game"],"move":ch(g["position"],g["legal_moves"])})

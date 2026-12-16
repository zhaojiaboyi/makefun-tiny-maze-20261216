import os
f=os.listdir('/input')[0];L=open('/input/'+f).read().split();i=1;o=[]
for _ in[0]*int(L[0]):
 R,C=map(int,L[i:i+2]);i+=2;G=''.join(L[i:i+R]);i+=R
 e=G.index('E');q={G.index('S')};seen=set(q);d=0
 while q and e not in q:
  q={p+x for p in q for x in(1,-1,C,-C)if 0<=p+x<len(G)and G[p+x]!='#'and p+x not in seen and(x!=1 or p%C<C-1)and(x!=-1 or p%C)}
  seen|=q;d+=1
 o+=str(d)if e in q else'-1',
os.makedirs('/output',exist_ok=True);open('/output/'+f[:-3]+'.out','w').write('\n'.join(o))

import os,glob
d=os.environ.get
i=glob.glob(d('MAKEFUN_INPUT_DIR','/input')+'/*')[0]
t=open(i).read().split();o=[];k=1
for _ in range(int(t[0])):
 R,C=int(t[k]),int(t[k+1]);k+=2;g='\n'.join(t[k:k+R]);k+=R;W=C+1
 s,e=g.find('S'),g.find('E');f=v={s};a=-1;n=0
 while f:
  if e in f:a=n;break
  f={x for p in f for x in(p-1,p+1,p-W,p+W)if 0<=x<len(g)and g[x]not in'#\n'and x not in v}
  v|=f;n+=1
 o+=a,
open(d('MAKEFUN_OUTPUT_DIR','/output')+'/'+i.split('/')[-1][:-3]+'.out','w').write('\n'.join(map(str,o)))

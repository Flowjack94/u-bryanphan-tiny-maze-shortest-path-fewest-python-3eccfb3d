import os
G=os.getenv;I=G('MAKEFUN_INPUT_DIR','/input');O=G('MAKEFUN_OUTPUT_DIR','/output');n=os.listdir(I)[0];t=open(I+'/'+n).read().split();p=1;a=[]
for _ in[0]*int(t[0]):
 R,C=map(int,t[p:p+2]);p+=2;w=C+2;g='#'*w+''.join(f'#{x}#'for x in t[p:p+R])+'#'*w;p+=R;s,e=g.find('S'),g.find('E');d={s:0};q=[s]
 for u in q:
  for v in(u-1,u+1,u-w,u+w):
   if g[v]!='#'and v not in d:d[v]=d[u]+1;q.append(v)
 a.append(str(d.get(e,-1)))
open(O+'/'+n[:-3]+'.out','w').write('\n'.join(a)+'\n')

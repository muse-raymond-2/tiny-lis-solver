import os
from bisect import*
for f in os.listdir('/input'):
 a=iter(map(int,open('/input/'+f).read().split()));o=''
 for _ in range(next(a)):
  s=[]
  for x in [next(a) for _ in range(next(a))]:
   s[(j:=bisect_left(s,x)):j+1]=[x]
  o+=str(len(s))+'\n'
 open('/output/'+f[:-3]+'.out','w').write(o)

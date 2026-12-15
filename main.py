import os,bisect as b
d='/input/';p=d+os.listdir(d)[0];a=list(map(int,open(p).read().split()));i=1;o=[]
while i<len(a):
 n=a[i];t=[]
 for x in a[i+1:i+n+1]:
  j=b.bisect_left(t,x);t[j:j+1]=[x]
 o.append(len(t));i+=n+1
open(p.replace('in','out'),'w').write('\n'.join(map(str,o)))

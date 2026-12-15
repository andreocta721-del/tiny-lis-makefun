from bisect import *
from glob import *
a = glob('/input/*')[0]
b = list(map(int, open(a).read().split()))[1:]
c = open(a.replace('in', 'out'), 'w')
while b:
    d = []
    for v in b[1:b[0] + 1]:
        i = bisect_left(d, v)
        d[i:i + 1] = [v]
    print(len(d), file=c)
    b = b[b[0] + 1:]

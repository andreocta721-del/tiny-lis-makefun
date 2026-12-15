from glob import*
from bisect import*
f = glob('/input/*')[0]
o = open(f.replace('in', 'out'), 'w')
d = list(map(int, open(f).read().split()))[1:]
while d:
    t = []
    for x in d[1:d[0] + 1]:
        j = bisect_left(t, x)
        t[j:j + 1] = x,
    d = d[d[0] + 1:]
    print(len(t), file=o)

import math

with open('input') as f:
    ids = [int(l.strip()) for l in f.readlines()]

occ = dict()
for i in set(ids):
    occ[i] = ids.count(i)

print(occ)

ans = []
for _ in range(3):
    mm = max(occ, key=occ.get)
    ans.append(mm)
    occ.pop(mm)

print(math.prod(ans))

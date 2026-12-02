import itertools
from collections import Counter

order = 'roygbvroygbv'
program = open('input').readline().strip()

combos = itertools.combinations(order, 2)
distances = dict()

for c in combos:
    start = order.index(c[0])
    stop = order.index(c[1])
    w = order[start+1:]
    distances[c] = w.index(c[1])+1

c = Counter(program)
print(c)
print(distances)

ans = 0
start = 'r'
for i in range(len(program)):

    d = (start, program[i])
    ans += distances[d]
    start = program[i]

print(ans)
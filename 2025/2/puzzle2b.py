
ranges = []
with open('test') as f:
    for line in [l.strip(',\n') for l in f.readlines()]:
        ranges.extend(line.split(','))

ans = 0
print(ranges)
for r in ranges:
    lo, hi = r.split('-')
    for i in range(int(lo), int(hi)+1):
        si = str(i)
        limit = len(si) // 2
        for x in range(limit):
            si[:x+1]
        # Todo: incomplete, get all divisors of len(si) and test them for repetition


print(ans)



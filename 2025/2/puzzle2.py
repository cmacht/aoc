
ranges = []
with open('input') as f:
    for line in [l.strip() for l in f.readlines()]:
        ranges.extend(line.split(','))

ans = 0
print(ranges)
for r in ranges:
    if r == '':
        continue
    rmin, rmax = r.split('-')
    for i in range(int(rmin), int(rmax)+1):
        si = str(i)
        if len(si) % 2 == 0:
            half = int(len(si)/2)
            a, b = si[:half], si[half:]
            if a == b:
                ans += i

print(ans)



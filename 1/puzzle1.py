with open("input") as f:
    nums = f.read().splitlines()

ans = 0
dial = 50
for n in nums:
    diff = n[-2:] if len(n) > 2 else n[1]

    if n[0] == "L":
        dial -= int(diff)
        if dial < 0:
            dial = 100 + dial
    else:
        dial += int(diff)
        if dial > 99:
            dial = dial - 100

    print(n, "-->", dial)

    if dial == 0:
        ans += 1


print(ans)





with open("input") as f:
    nums = f.read().splitlines()

ans = 0
dial = 50
for num in nums:
    op, n = num[0], int(num[1:])

    if n > 100:
        ans += int(num[1])
        n = int(num[-2:])

    if op == 'L':
        dial -= n
        if dial < 0:
            if abs(dial) != n:
                ans += 1
            dial = 100 - abs(dial)
    else:
        dial += n
        if dial > 99:
            if dial != 100:
                ans += 1
            dial = dial - 100

    if dial == 0:
        ans += 1

    print(num, "-->", dial, ', clicks:', ans)


print(ans)





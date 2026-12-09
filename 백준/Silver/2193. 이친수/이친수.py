

n = int(input())

ans = [0, 1, 1, 2, 3, 5]

if n > len(ans) - 1:
    while n != len(ans) - 1:
        ans.append(ans[-1] + ans[-2])

print(ans[n])


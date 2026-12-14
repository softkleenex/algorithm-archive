import sys
input = sys.stdin.readline

n_len = int(input())
n = list(map(int, input().split()))
n = sorted(n)
# print(n)




if len(n) >= 3:
    target = n[-2]
    print(target)
else:
    print(*n)
    quit(0)

now = 0
mid = n[0]

while now + 2 < len(n):
    print(mid, n[now + 1], n[now + 2])
    mid = n[now + 1]
    now += 2



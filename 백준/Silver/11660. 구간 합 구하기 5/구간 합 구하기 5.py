import sys
input = sys.stdin.readline


N, M = map(int, input().split())

table = []

for _ in range(N):
    table.append(list(map(int, input().split())))

# print(*table, sep = '\n')
# print()


for i in range(N):
    for i2 in range(1, N):
        table[i][i2] = table[i][i2 - 1] + table[i][i2]
    table[i] = [0] + table[i]
# print(*table, sep = '\n')


for _ in range(M):
    y1, x1, y2, x2 = map(int, input().split())
    y1 -= 1
    x1 -= 1
    y2 -= 1
    x2 -= 1
    ans = 0
    for i in range(y1, y2 + 1):
        ans += table[i][x2 + 1] - table[i][x1]

    print(ans)

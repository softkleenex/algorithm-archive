

N, M = map(int, input().split())

city = []

for  _ in range(M):
    temp = list(map(int,input().split()))
    city.append(temp)


def dfs(city):
    y, x = 0, 0
    if N == 1 and M == 1:
        return 1
    def check(y, x):
        city[y][x] = 0
        if y == M - 1 and x == N - 1:
            return 1
        else:
            if x + 1 < N and city[y][x+1]:
                city[y][x + 1] = 0
                if check(y, x + 1) == 1:
                    return 1
            if y+ 1 < M and city[y+1][x]:
                city[y + 1][x] = 0
                if check(y + 1, x) == 1:
                    return 1
            return -1


    return (check(y, x))


if dfs(city) == 1:
    print("Yes")
else:
    print("No")

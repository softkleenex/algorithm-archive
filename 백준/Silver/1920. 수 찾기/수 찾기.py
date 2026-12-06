import sys
input = sys.stdin.readline
N = int(input())
N = set(map(int, input().split()))
# print(N)


M = int(input())
M = list(map(int, input().split()))

for v in M:
    if v in N:
        print(1)
    else:
        print(0)

        
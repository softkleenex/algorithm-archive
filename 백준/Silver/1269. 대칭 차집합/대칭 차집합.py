Anum, Bnum = input().split()
A = set(input().split())
B = set(input().split())

ans = list(A - B) + list(B - A)
print(len(set(ans)))

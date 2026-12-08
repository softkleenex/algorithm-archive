def solve(N):
    ans_l = [0, [0, 1], [1, 1], [1, 2]]
    if N < len(ans_l):
        print(sum(ans_l[N]))
    else:
        now = 3
        ans = [0, 0]
        pre1 = ans_l[-1]
        pre2 = ans_l[-2]
        while now != N:
            ans = [sum(pre2) % 15746, sum(pre1) % 15746]

            pre2 = pre1.copy()
            pre1 = ans.copy()
            now += 1
        print(sum(ans) % 15746)



N = int(input())

solve(N)

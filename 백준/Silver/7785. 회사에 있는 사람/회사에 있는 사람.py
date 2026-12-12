import sys
input = sys.stdin.readline

n = int(input())

employee = set()


for _ in range(n):
    name, status = input().split()
    if status == "enter":
        employee.add(name)
    else:
        if name in employee:
            employee.remove(name)

employee = sorted(list(employee), reverse = True)

print(*employee, sep = '\n')

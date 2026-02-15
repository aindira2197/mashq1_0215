# 1
n = int(input())
for i in range(1, n + 1):
    print(i, "-", i % 2)

# 2
n = int(input())
for i in range(1, n + 1):
    if i % 3 == 0:
        print(i ** 2)

# 3
n = int(input())
s = 0
for i in range(1, n + 1):
    s += i ** 3
print(s)

# 4
n = int(input())
for i in range(1, n + 1):
    if i % 10 == 5:
        print(i)

# 5
n = int(input())
count = 0
for i in range(1, n + 1):
    if str(i) == str(i)[::-1]:
        count += 1
print(count)

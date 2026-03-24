n = int(input())
nominal = [1, 2, 4, 8, 16, 32, 64]
res = []
for i in range(len(nominal)-1, -1, -1):
    temp = n//nominal[i]
    n %= nominal[i]
    for x in range(temp):
        res.append(nominal[i])
print(*res)
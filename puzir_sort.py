lst = list(map(int, input().split()))
for x in range(len(lst)):
    for i in range(len(lst)-1):
        if lst[i]>lst[i+1]:
            lst[i], lst[i+1] = lst[i+1], lst[i]
print(*lst)
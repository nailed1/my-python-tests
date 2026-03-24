lst = list(map(int, input().split()))
for x, d in enumerate(lst):
    for y, f in enumerate(lst[x+1:], x+1):
        if f < d:
            lst[x], lst[y] = lst[y], lst[x]
            d = lst[x]
print(*lst)

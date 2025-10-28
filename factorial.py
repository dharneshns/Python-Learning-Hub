def fact(n):
    i = 1
    f = 1
    #for i in range(1, n + 1):
    while i <= n:
        f = f * i
        i += 1
    return f
    
n = 7

result = fact(n)

print(result)


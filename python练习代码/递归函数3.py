def fact(n):
    if n==1:
        return 1
    return n * fact(n - 1)

print(fact(8))
print(fact(4))

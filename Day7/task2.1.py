def compute(n):
    if n == 1:
        return 1
    else:
        result = n + compute(n - 1)
        return result
    
print(compute(2))
def my_division(a, b):
    try:
        quotient = a // b
        remain = a % b
        return quotient, remain
    except ZeroDivisionError:
        return "Division par 0 impossible"
    except TypeError:
        return "Les 2 arguments doivent etre des nombres"

print(my_division(42, 10))
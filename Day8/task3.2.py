liste = [1, 2, 3, 4, 5, 6]
num = 244


def check_even(number):
    if number % 2 == 0:
        return True
    else:
        return False


print(list(filter(lambda x: x % 2 == 0, [1, 2, 3, 4, 5, 6])))
print(check_even(num))
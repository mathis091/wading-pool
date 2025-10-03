def translate(x):
    result = (x * 9 / 5) + 32
    return result

result = (map(translate, [-10, 0, 17.6, 28, 100]))

for i in result:
    print(i)
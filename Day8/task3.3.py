liste = ['apple', 'banana', 'kiwi', 'pear']

def check_lenght(x):
    if len(x) <= 4:
        return True
    else:
        return False

result = filter(check_lenght, liste)

for i in result:
    print(i)
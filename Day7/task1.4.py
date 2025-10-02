def bread():
    print("<//////////>")
def lettuce():
    print("~~~~~~~~~~~~")
def tomato():
    print("O O O O O O")
def ham():
    print("============")
def burger():
    bread()
    lettuce()
    tomato()
    ham()
    ham()
    bread()
    print("")

def make_burger(n):
    if isinstance(n, int) and n > 0: 
        for i in range(n):
            burger()
    else:
        print("I can't do this!")

make_burger(1)
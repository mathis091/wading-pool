bottles = 99
for n in range(bottles, 0, -1):
    if n <= 1:
        print(f"{n} bottle of beer on the wall.")
        print(f"{n} bottle of beer.")
        print("Take one down, pass it around,")
        if n - 1 <= 1:
            print(f"{n-1} bottle of beer on the wall.\n")
        else:
            print(f"{n-1} bottles of beer on the wall.\n")
    else:
        print(f"{n} bottles of beer on the wall.")
        print(f"{n} bottles of beer.")
        print("Take one down, pass it around,")
        if n - 1 <= 1:
            print(f"{n-1} bottle of beer on the wall.\n")
        else:
            print(f"{n-1} bottles of beer on the wall.\n")

print("No more bottles of beer on the wall,")
print("no more bottles of beer")
print("Go to the store and buy some more,")
print("99 bottles of beer on the wall...")
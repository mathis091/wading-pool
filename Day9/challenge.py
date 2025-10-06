units = {
    1: "one",
    2: "two",
    3: "three",
    4: "four",
    5: "five",
    6: "six",
    7: "seven",
    8: "eight",
    9: "nine"
}
teens = {
    10: "ten",
    11: "eleven",
    12: "twelve",
    13: "thirteen",
    14: "fourteen",
    15: "fifteen",
    16: "sixteen",
    17: "seventeen",
    18: "eighteen",
    19: "nineteen"
}
tens = {
    20: "twenty",
    30: "thirty",
    40: "forty",
    50: "fifty",
    60: "sixty",
    70: "seventy",
    80: "eighty",
    90: "ninety"
}

def number_to_words(n):
    words = []
    for i in range(1, n+1):
        if i in units:
            words.append(units[i])
        elif i in teens:
            words.append(teens[i])
        elif i in tens:
            words.append(tens[i])
        else:
            if i == 1000:
                words.extend(["one", "thousand"])
            elif i <= 99:
                ten = i // 10 * 10
                unit = i % 10
                words.extend([tens[ten], units[unit]])
            elif i >= 100:
                cent = i // 100
                rest = i % 100
                ten = rest // 10 * 10
                unit = rest % 10
                words.extend([units[cent],"hundred"])
                if rest != 0:
                    words.append("and")
                    if rest in teens:
                        words.append(teens[rest])
                    else:
                        if ten == 0:
                            words.append(units[unit])
                        elif unit == 0:
                            words.append(tens[ten])
                        else:
                            words.extend([tens[ten], units[unit]])

    return words

def count_letters(n):
    count = 0
    for i in n:
        count += len(i)
    print(count)

# print(number_to_words(1000))
count_letters(number_to_words(1000))
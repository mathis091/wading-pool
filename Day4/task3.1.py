msg = input("Entrez un message a crypter: ")
key = input("Entrez une clé de chiffrement (1 - 26)")

text = msg.lower()

alphabet = "abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyz"
result = ""

# for letter in text:
#     get_letter = alphabet.index(letter) + int(key)
#     mot = alphabet[get_letter]
#     result += mot

# print(result)

def decoder(text, key):
    result = ""
    for letter in text:
        get_letter = alphabet.index(letter) - int(key)
        mot = alphabet[get_letter]
        result += mot
    return result

print(decoder(text, key))

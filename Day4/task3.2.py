msg = input("Entrez un message a décrypter: ")
key = input("Entrez la clé de déqchiffrement (1 - 26)")

text = msg.lower()

alphabet = "abcdefghijklmnopqrstuvwxyzabcdefghijklmnopqrstuvwxyz"

def decoder(text, key):
    result = ""
    for letter in text:
        get_letter = alphabet.index(letter) - int(key)
        mot = alphabet[get_letter]
        result += mot
    return result

print(decoder(text, key))
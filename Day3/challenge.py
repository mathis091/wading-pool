sentence = "the CataCat attaCk a Cat"
sentence = sentence.lower()
sentence2 = sentence[::-1]

occ = 0

words = ["cat","garden","mice"]

for w in words:
    occ += sentence.count(w)
    occ += sentence2.count(w)

print(f"There is {occ} currencies")
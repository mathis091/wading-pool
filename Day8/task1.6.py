liste = ["Bob", "Emmett", "Gratton", "Mason"]

trie = sorted(liste, key=len)
trie_r = sorted(liste, key=len, reverse=True)


print(trie)
print(trie_r)
from collections import Counter
import re

def frequency():
    try:
        with open('/home/admin/Documents/B-PRE-100-MPL-1-1-wadingpool-8/Day9/zen.txt') as f:
            content = (f.read())
            if not content:
                print("le fichier est vide")
            else:
                mots = content.split()
                cleaned = [re.sub(r"[^a-zA-Z']+", "", mot).lower() for mot in mots]
                print(Counter(cleaned))
    except FileNotFoundError:
        print("Le fichier n'est pas trouvé / n'existe pas")
    except PermissionError:
        print("Erreur de permission, impossible de lire le fichier")

frequency()
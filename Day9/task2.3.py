def read_lines(n):
    try:
        with open('/home/admin/Documents/B-PRE-100-MPL-1-1-wadingpool-8/Day9/primes.txt') as f:
            content = f.readlines()
            if not content:
                print("le fichier est vide")
            else:
                f.seek(0)
                for i in range(n):
                    line = f.readline()
                    if not line:
                        raise Exception("Il n'y a pas assez de ligne")
                    else:
                        print(line.strip())
    except FileNotFoundError:
        print("Le fichier n'est pas trouvé / n'existe pas")
    except PermissionError:
        print("Erreur de permission, impossible de lire le fichier")
    

read_lines(20000)
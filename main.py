""" Exo Artcode """
#### Imports et définition des variables globales

# Mandatory for the recursive solution to work on large inputs
import sys
sys.setrecursionlimit(2000)


#### Fonctions secondaires


def artcode_i(s):
    """retourne la liste de tuples encodant une chaîne
      de caractères passée en argument selon un algorithme itératif

    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """
    # votre code ici
    c=[]
    o=[]
    for i in s:
        if len(c) == 0:
            c=[i]
            o=[1]
        elif i ==c[-1]:
            o[-1]+=1
        else:
            c+=i
            o+=[1]
    return list(zip(c,o))

def artcode_r(s):
    """retourne la liste de tuples encodant
      une chaîne de caractères passée en argument selon un algorithme récursif

    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)
    """
    if s == "":
        return []
    # recherche nombre de caractères identiques au premier
    for i in range(1, len(s)+1):
        if i == len(s) or s[i] != s[0]:
            return [(s[0], i)] + artcode_r(s[i:])
    return[]

#### Fonction principale


def main():
    """Fonction principale qui teste les deux implémentations d'artcode."""
    print(artcode_i('MMMMaaacXolloMM'))
    print(artcode_r('MMMMaaacXolloMM'))

if __name__ == "__main__":
    main()

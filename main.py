"""fonction réalsé pour l'éxercise ASCIIART"""
#### Imports et définition des variables globales

# Mandatory for the recursive solution to work on large inputs
import sys
sys.setrecursionlimit(2000)


#### Fonctions secondaires


def artcode_i(s):
    """retourne la liste de tuples encodant une chaîne de caractères passée en argument 
    selon un algorithme itératif

    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)"""
    # votre code ici
    l=[]
    n=1
    for i in range(1,len(s)):
        if s[i]==s[i-1]:
            n+=1
        else:
            l.append((s[i-1],n))
            n=1
    l.append((s[len(s)-1],n))
    return l


def artcode_r(s):
    """retourne la liste de tuples encodant une chaîne de caractères passée en argument 
    selon un algorithme récursif

    Args:
        s (str): la chaîne de caractères à encoder

    Returns:
        list: la liste des tuples (caractère, nombre d'occurences)"""
    # votre code ici
    # cas de base
    if len(s)<=2:
        l=[]
        if len(s)!= 0:
            l.append((s[0],len(s)))
        return l
    # recherche nombre de caractères identiques au premier
    i=1
    n=1
    while(i<len(s) and s[i]==s[i-1]):
        n+=1
        i+=1
    t=(s[i-1],n)
    # appel récursif
    l=[t]+artcode_r(s[i:])
    return l

#### Fonction principale


def main():
    """fonction main"""
    print(artcode_i('MMMMaaacXolloMM'))
    print(artcode_r('MMMMaaacXolloMM'))

if __name__ == "__main__":
    main()

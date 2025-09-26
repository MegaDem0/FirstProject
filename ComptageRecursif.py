def compteur_lettre(chaine, lettre):
    if len(chaine) == 0:
        return 0
    if chaine[0] == lettre:
        return 1 + compteur_lettre(chaine[1:], lettre)
    else:
        return compteur_lettre(chaine[1:], lettre)
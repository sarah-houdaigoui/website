import random

mots_secrets = [] # contient l'ensemble des mots secrets possibles, extraits du fichier dico
with open('Documents/ENS/5e année/NSI 1ère/Cours 25/dico.txt','r') as f :
    for ligne in f:
        ligne = ligne.replace("\n","")
        mots_secrets.append(ligne)

pendu=[
    """
       +-------+
       |
       |
       |
       |
       |
    ==============
    """,
    """
       +-------+
       |       |
       |       O
       |
       |
       |
    ==============
    """
        ,
    """
       +-------+
       |       |
       |       O
       |       |
       |
       |
    ==============
    """,
    """
       +-------+
       |       |
       |       O
       |      -|
       |
       |
    ==============
    """,
    """
       +-------+
       |       |
       |       O
       |      -|-
       |
       |
    ==============
    """,
    """
       +-------+
       |       |
       |       O
       |      -|-
       |      |
       |
    ==============
    """,
    """
       +-------+
       |       |
       |       O
       |      -|-
       |      | |
       |
    ==============
    """
    ]

### Initialisation des variables ###
mot_secret = mots_secrets[random.randint(0,len(mots_secrets)-1)]
n = len(mot_secret)
affichage = ["_" for i in range(n)] # affichage des lettres trouvées
nb_lettres_trouvées = 0
mot_trouvé = False
lettres_proposées = []
affichage_pendu = 0 # indice de l'affichage du pendu


### Début du jeu ###
print("""JEU DU PENDU
""")

print(affichage)

# Boucle principale
while (not mot_trouvé) and affichage_pendu<len(pendu)-1 :
    lettre = input("Proposez une lettre : ")
    lettre = lettre.upper() # met la lettre en majuscule
    # Recherche de la lettre dans le mot
    k = 0 # nombre de lettres trouvées à cette étape
    for i in range(n) :
        if mot_secret[i] == lettre :
            k = k+1
            affichage[i] = lettre
    print("\n", affichage)
    # Vérification de si c'était une bonne lettre et affichage correspondant
    if n == 0 :
        affichage_pendu = affichage_pendu + 1
        print("Cette lettre est incorrecte")
        if lettre in lettres_proposées :
            print("En plus, vous avez déjà proposé cette lettre !")
    else :
        print("Cette lettre est correcte")
        if lettre in lettres_proposées :
            print("Faites attention, vous avez déjà proposé cette lettre !")
    if not (lettre in lettres_proposées) :
        lettres_proposées.append(lettre)
        nb_lettres_trouvées = nb_lettres_trouvées + k
    print(pendu[affichage_pendu])
    # Vérification des conditions de victoire
    if nb_lettres_trouvées == n :
        mot_trouvé = True

### Fin du jeu ###
if mot_trouvé :
    print("Bravo vous avez gagné !")
else :
    print("Désolé c'est perdu, le mot était " + mot_secret)

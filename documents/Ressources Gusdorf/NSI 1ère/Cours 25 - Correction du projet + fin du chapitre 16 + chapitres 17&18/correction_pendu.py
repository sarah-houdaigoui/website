import random

mots_secrets = []
with open('Documents/ENS/5e année/NSI 1ère/Cours 25/Correction projet/dico.txt','r') as f :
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

affichage_pendu = 0


mot_secret = mots_secrets[random.randint(0,len(mots_secrets))]
n = len(mot_secret)
affichage = ["_" for i in range(n)]
nb_lettres_trouvées = 0
mot_trouvé = False
lettres_proposées = []

print("""JEU DU PENDU
""")

print(affichage)

while (not mot_trouvé) and affichage_pendu<len(pendu)-1 :
    lettre = input("Proposez une lettre : ")
    lettre = lettre.upper()
    k = 0
    for i in range(len(mot_secret)) :
        if mot_secret[i] == lettre :
            k = k+1
            affichage[i] = lettre
    print("\n", affichage)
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
    if nb_lettres_trouvées == len(mot_secret) :
        mot_trouvé = True
if mot_trouvé :
    print("Bravo vous avez gagné !")
else :
    print("Désolé c'est perdu, le mot était " + mot_secret)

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

mot_secret = "CHEVAL"
affichage = ["_", "_", "_", "_", "_", "_"]
nb_lettres_trouvées = 0
mot_trouvé = False

while (not mot_trouvé) and affichage_pendu<len(pendu)-1 :
    lettre = input("Proposez une lettre pour le pendu : ")
    n = 0
    for i in range(len(mot_secret)) :
        if mot_secret[i] == lettre :
            n = n+1
            affichage[i] = lettre
    nb_lettres_trouvées = nb_lettres_trouvées + n
    print("\n", affichage)
    if n == 0 :
        affichage_pendu = affichage_pendu + 1
    print(pendu[affichage_pendu])
    if nb_lettres_trouvées == len(mot_secret) :
        mot_trouvé = True
if mot_trouvé :
    print("Bravo !")
else :
    print("Perdu !")

### Initialisation du jeu ###
nom = input("\n\n\nQuel est ton prénom ?\n> ")
print(f"Alors bonjour {nom} !")

print("\n\nTu arrives comme tous les matins devant l'école Georges Gusdorf.\nCependant, en traversant la cour de l'école, tu remarques Chlotilde et Agnès en train de discuter dans le bureau de la vie scolaire. \nElles sont penchées sur un gros carton et semblent être en train de manigancer quelque chose.\nTu dois absolument découvrir ce qui se trame !")
print("""\n\n Tu es devant la porte d'entrée de l'école.""")

prêt = input("""Es-tu prêt à commencer l'aventure en passant la porte d'entrée ? Si oui, écris "prêt-e"\n> """)
while prêt != "prêt" and prêt != "prête" :
    prêt = input("""Bon alors je t'attends, ecris "prêt-e" lorsque tu l'es !\n> """)

print("""\nDans chacun des lieux, pour connaître les instructions utilisables, tu peux taper "aide".""")


### Variables ###
victoire = 0
lieu = "entrée"
gel_hydroalcoolique = False
écharpe = False
infractions = 0
description_entrée = f"""\nTu es dans le hall d'entrée de l'école, Jean-Marc le surveillant est là avec une bouteille de gel hydroalcoolique à la main."""
description_couloir = f"""\nTu es dans le couloir menant aux salles de classe. A ta droite, tu aperçois le bureau vitré de la directrice Mme Dussausse. Sur le mur, de nombreuses affiches sont collées. Un peu plus loin dans le couloir, Caroline, une de tes camarades de classe, te fait un signe de la main. M. Dussausse, ton professeur de mathématiques, est déjà dans la salle, attendant le début des cours : c'est avec lui que tu as ton premier cours de la journée."""
description_classe = f"""\nTu es dans la salle de classe de ton premier cours de la journée. Tu as cours de mathématiques avec M. Dussausse.
Tu t'assois à ta place et le cours commence. M. Dussausse vous parler des équations à une inconnue."""
description_couloir2 = f"""\nTu es dans le couloir menant aux salles de classe. Comme nous sommes pendant les cours, le couloir est désert. Tu aperçois cependant Chlotilde au fond du couloir qui sort de la bibliothèque et retourne au bureau de la vie scolaire."""
description_bibliothèque = f"""\nTu es dans la bibliothèque de l'école. Elle a le même aspect que d'habitude avec ses étagères de livres et de jeux. Tu ne vois le carton que portait Chlotilde nul part par contre..."""




### JEU ###
print(description_entrée)
while victoire == 0:
    commande = input("> ")
    ## ENTREE ##
    if lieu == "entrée":
        if commande == "parler Jean-Marc" or commande == "parler à Jean-Marc":
            print(f"""Jean-Marc dit : \"Bonjour {nom} ! N'oublies pas de mettre du gel.\"""")
        elif commande == "mettre gel" or commande == "mettre du gel hydroalcoolique":
            gel_hydroalcoolique = True
            print(f"""Jean-Marc dit : \"Très bien, tu peux y aller !\". """)
        elif commande == "demander à Jean-Marc les objets perdus" or commande == "demander Jean-Marc objets perdus":
            objet = input("""Jean-Marc te demande : "Que cherches-tu dans les objets trouvés ?"
    > """)
            if objet == "écharpe" :
                print("""Jean-Marc dit : "Nous avons retrouvé cet écharpe hier dans l'école."
Tu reconnais l'écharpe de Caroline et la prend donc avec toi pour aller la rendre à Caroline.""")
                écharpe = True
            else :
                print("Jean-Marc te dit que cet objet n'est pas dans les objets trouvés")
        elif commande == "aller couloir" or commande == "aller dans le couloir":
            if gel_hydroalcoolique:
                print(description_couloir)
                lieu = "couloir"
            else:
                print(f"""Jean-Marc te dit : "Hé ! Où tu vas comme ça ? Tu n'as pas mis de gel !".\n Tu ne peux pas quitter le hall d'entrée.""")
        elif commande == "aide" :
            print("""Les commandes disponibles sont les suivantes :
    - Tu peux parler à Jean-Marc avec la commande "parler à Jean-Marc"
    - Tu peux mettre du gel hydroalcoolique avec la commande "mettre gel"
    - Tu peux te déplacer dans le couloir avec la commande "aller dans le couloir"
    - Tu peux demander à Jean-Marc de te montrer les objets perdus avec la commande "demander à Jean-Marc les objets perdus" """)
        else :
            print("Je ne comprends pas ce que tu veux faire.")
    ### COULOIR ###
    elif lieu == "couloir":
        if commande == "regarder bureau directrice" or commande == "regarder dans le bureau de la directrice":
            print("""Tu regardes discrètement à travers la vitre dans le bureau de la directrice.
Chlotilde et Mme Dussausse sont en train de discuter, Chlotilde a toujours dans les bras ce gros carton que tu as aperçu tout à l'heure.""")
        elif commande == "regarder affiches" or commande == "regarder les affiches":
            print("Les affiches sont à propos du goûter de Noël, c'est vrai qu'il a lieu aujourd'hui !")
        elif commande == "parler Caroline" or commande == "parler à Caroline" :
            print(f"""Tu dis : "Bonjour Caroline !"

Caroline te répond : "Bonjour {nom} !"

Tu lui demandes : "Est-ce que tu saurais pourquoi Chlotilde porte un gros carton ? Je suis curieux-se de savoir ce qu'il contient."

Caroline te répond : "Oui, je sais ce qu'il contient, j'ai vu le contenu quand Chlotilde est entrée dans le bureau de Mme Dussausse.
Mais je ne te le dirai que si tu m'aides à retrouver mon écharpe, je l'ai perdu dans l'école hier." """)
        elif commande == "rendre l'écharpe à Caroline" or commande == "rendre écharpe Caroline" :
            if écharpe == True :
                écharpe = False
                print(f"""Caroline est très contente d'avoir retrouvé son écharpe !
Elle te dit : "Merci beaucoup {nom} ! Je vais maintenant te dire ce que contient ce carton : je n'ai pas pu apercevoir exactement ce que c'était mais le contenu était brillant et très coloré." """)
            else :
                print("Tu n'as pas l'écharpe de Caroline, tu ne peux donc pas lui rendre !")
        elif commande == "aller en classe" or commande == "aller en cours":
            print(description_classe)
            lieu = "classe"
        elif commande == "aller hall" or commande == "aller entrée" or commande == "aller dans le hall" or commande == "aller dans le hall d'entrée" :
            lieu = "entrée"
            print(description_entrée)
        elif commande == "aide" :
            print("""Les commandes disponibles sont les suivantes :
    - Tu peux essayer de regarder dans le bureau de la directrice avec la commande "regarder dans le bureau de la directrice"
    - Tu peux regarder les affiches avec la commande "regardes les affiches"
    - Tu peux te déplacer dans la classe avec la commande "aller en classe"
    - Tu peux discuter avec Caroline avec la commande "parler à Caroline"
    - Selon le contenu de ta discution avec Caroline, peut-être pourras-tu faire autre chose... """)
        else :
            print("Je ne comprends pas ce que tu veux faire.")
    ### COULOIR 2 ###
    elif lieu == "couloir2" :
        if commande == "parler Chlotilde" or commande == "parler à Chlotilde" :
            print(f"""Chlotilde te lance un regard désapprobateur : "Que fais-tu ici {nom}, tu devrais être en cours ! Retourne en classe !" """)
        elif commande == "aller à la bibliothèque" or commande == "aller bibliothèque" :
            print(description_bibliothèque)
            lieu = "bibliothèque"
        elif commande == "aller en classe" or commande == "aller en cours" :
            lieu = "classe"
            print(description_classe)
        elif commande == "aide" :
            print("""Les commandes disponibles sont les suivantes :
    - Parler à Chlotilde maintenant est sûrement une mauvaise idée
    - Tu peux retourner en cours avec la commande "aller en cours"
    - Tu peux te déplacer dans la bibliothèque avec la commande "aller à la bibliothèque" """)
        else :
            print("Je ne comprends pas ce que tu veux faire.")
    ### CLASSE ###
    elif lieu == "classe" :
        if commande == "lever la main":
            print("Tu demandes à sortir et M. Dussausse accepte de te laisser sortir.")
            lieu = "couloir2"
            print(description_couloir2)
        elif commande == "aide" :
            print("Tu es en classe, tu ne peux donc pas faire grand chose à part suivre sagement le cours et lever la main pour demander quelque chose.")
        elif infractions < 3 :
            infractions+=1
            print(f'Mr Dussausse te reprend : "{nom}, tu dois lever la main avant de parler ou de te déplacer. Attention, je t\'ai maintenant repris {infractions} fois."')
        elif infractions == 3:
            print("Mr Dussausse en a vraiment marre, tu te prends une alerte.")
            victoire = -1
    ### BIBLIOTHEQUE ###
    elif lieu == "bibliothèque":
        if commande == "fouiller" or commande == "fouiller bibliothèque" or commande == "fouiller la bibliothèque" :
            print("Finalement tu trouves ce que tu cherches : un carton rempli de bonbons (il y a un gouter de Noël prévu après l'école !)")
            victoire = 1
        elif commande == "aller couloir" or commande == "aller dans le couloir" :
            lieu = "couloir2"
            print(description_couloir2)
        elif commande == "aide" :
            print("Peut-être que tu devrais essayer de fouiller la bibliothèque.")
        else :
            print("Je ne comprends pas ce que tu veux faire.")


### Conclusion du jeu ###
if victoire == 1:
    print("Félicitations, tu as réussi à trouver le mystère de l'école Georges Gusdorf !")
elif victoire == -1:
    print("Malheureusement pour toi, cette alerte est mauvais signe. Tu as échoué face au mystère de l'école Georges Gusdorf...")

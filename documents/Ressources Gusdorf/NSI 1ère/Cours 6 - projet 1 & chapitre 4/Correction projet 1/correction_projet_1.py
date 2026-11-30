# Correction du projet 1 : Création d'un répertoire téléphonique

def ecriture(contact, fichier) :
    # écrit le contenu du dictionnaire contact à la suite du fichier
    with open(fichier, 'a') as f :
        f.write(contact['nom']+";;"+contact['tel']+"\n")
    return
           
def lecture(fichier) :
    # sert au début de mon programme à lire le contenu du répertoire et
    # en faire un tableau de dictionnaire
    repertoire = []
    with open(fichier, 'r') as f :
        for ligne in f :
            ligne = ligne.replace("\n","")
            contact = ligne.split(";;")
            repertoire.append({'nom':contact[0], 'tel':contact[1]})
    return repertoire

def cherche_nom(nom, repertoire) :
    # permet de chercher le numéro de téléphone associé à
    # nom dans le tableau repertoire (si celui-ci existe)
    for contact in repertoire :
        if nom == contact['nom'] :
            return True, contact['tel']
    return False, ""

def menu(fichier) :
    # fonction principale, affiche le menu et gère les entrées de l'utilisateur
    repertoire = lecture(fichier)
    while True :
        # le menu tourne sans cesse grace au while True
        choix = input("\n0-quitter \n1-écrire dans le répertoire \n2-rechercher dans le répertoire \nVotre choix ? ")
        if choix == "0" :
            # 0 arrête le menu
            return
        elif choix == "1" :
            # 1 permet de rentrer de nouveaux noms dans le répertoire
            nom = input("\nNom (0 pour terminer) : ")
            while nom != "0" : 
                num_tel = input("Téléphone : ")
                contact = {'nom':nom, 'tel':num_tel}
                repertoire.append(contact)
                ecriture(contact, fichier)
                nom = input("\nNom (0 pour terminer) : ")
        elif choix == "2" :
            # 2 permet de chercher un nom dans le répertoire
            nom = input("\nEntrer un nom : ")
            trouvé, num_tel = cherche_nom(nom, repertoire)
            if trouvé :
                print(num_tel + "\n")
            else :
                print("Inconnu \n")
        else :
            # 0, 1 et 2 sont les seules commandes possibles
            print("Ce choix n'est pas valide")


menu("repertoire.txt")

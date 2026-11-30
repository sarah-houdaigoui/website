from random import randint

n = randint(1,100) #mon nombre secret
pas_trouvé = True
while pas_trouvé :
    essai = input("Devine à quel nombre je pense : ")
    essai = int(essai)
    if essai > n :
        print("Mon nombre est plus petit")
    elif essai < n :
        print("Mon nombre est plus grand")
    else :
        print("C’est ça ! Tu as gagné !")
        pas_trouvé = False

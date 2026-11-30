import random

tableau_questions=[]
tableau_réponses=[]
with open('qcm.txt','r',encoding='utf8') as f :
    for ligne in f:
        ligne = ligne.replace("\n","")
        ligne = ligne.split(";;")
        tableau_questions.append(ligne[0])
        tableau_réponses.append(ligne[1])

L = random.sample(range(30),10)
score = 0

for i in range(10) :
    print("\n\nQ" + str(i+1) + "- " + tableau_questions[L[i]])
    réponse = input("\nQuelle est votre réponse ?\n")
    if réponse == tableau_réponses[L[i]] :
        print("Bravo c'est une bonne réponse")
        score += 1
    else :
        print("Désolé c'est une mauvaise réponse, la bonne réponse était " + tableau_réponses[L[i]])

print("\n\nVous avez obtenu le score de " + str(score) + " sur 10")

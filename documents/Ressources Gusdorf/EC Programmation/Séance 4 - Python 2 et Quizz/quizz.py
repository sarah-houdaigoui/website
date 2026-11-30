tableau_questions = ["""Qui est le directeur ou la directrice de 
l'école Georges Gusdorf ? 
A - Nelly Dussausse ; B - Olivier Dussause ;
C - Sarah Houdaigoui ; D - Mickael Jackson 
Réponse : """,
"""Que signifie EGG ? 
A - Oeuf en anglais ; B - Ecole Golf Gadget ;
C - Ecole Georges Gusdorf ; D - Ecole Grosse Gaffe
Réponse : """,
"""Combien fait 2x8 ? 
A - 10 ; B - 15 ;
C - 61 ; D - 16
Réponse : """,
"""Qu'est-ce que Python ?
A - un serpent ; B - un ordinateur ;
C - un langage de programmation ; D - une vidéo Youtube
Réponse : """]
réponses = ["A", "C", "D", "C"]

for i in range(4) :
    rep = input(tableau_questions[i])
    if rep == réponses[i] :
        print("Bravo ! C'est la bonne réponse")
    else :
        print("Perdu ! La bonne réponse c'était " + réponses[i])
    

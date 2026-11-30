from tkinter import *
import copy

dessin = [["white" for i in range(20)] for i in range(24)]
sauvegarde = copy.deepcopy(dessin)

def clique(event) :
    x,y = event.x, event.y
    zone_x, zone_y = x//25,y//25
    MonCanevas.create_rectangle(zone_x*25, zone_y*25,zone_x*25+24, zone_y*25 +24,
    fill=couleurs[i], outline=couleurs[i])
    dessin[zone_x][zone_y] = couleurs[i]
    
MaFenetre = Tk()
MaFenetre.geometry("600x600")
MonCanevas = Canvas(MaFenetre, width = 600, height = 300, bg = "white")
MonCanevas.place(x=0, y=0)

MonCanevas.bind("<Button>",clique)

couleurs = ["red", "blue", "yellow", "green", "pink", "orange", "purple", "white", "black"]
i = 0

def change_couleur() :
    global i
    global Bouton_couleur
    if i < len(couleurs)-1 :
        i = i+1
    else :
        i = 0
    Bouton_couleur.destroy()
    Bouton_couleur = Button(text = "Couleur", fg = "black", bg = couleurs[i], command = change_couleur, 
    font="Arial 30", width=10)
    Bouton_couleur.place(x=10, y=315)

Bouton_couleur = Button(text = "Couleur", fg = "black", bg = couleurs[i], command = change_couleur, 
font="Arial 30", width=10)
Bouton_couleur.place(x=10, y=315)

def reinitialise() :
    global MonCanevas
    global dessin
    MonCanevas.delete(ALL)
    dessin = [["white" for i in range(20)] for i in range(24)]

Bouton_reinitialise = Button(text = "Blank", fg = "black", bg = "white", command = reinitialise, 
font="Arial 30", width=10)
Bouton_reinitialise.place(x=280, y=315)

def enregistre() :
    global sauvegarde
    sauvegarde = copy.deepcopy(dessin)

def affiche():
    for x in range(24) :
        for y in range(20) :
            MonCanevas.create_rectangle(x*25, y*25, x*25+24, y*25 +24,
            fill=sauvegarde[x][y], outline=sauvegarde[x][y])
            dessin[x][y] = sauvegarde[x][y]

Bouton_enregistre = Button(text = "Enregistre", fg = "black", bg = "white", command = enregistre,
font="Arial 30", width=10)
Bouton_enregistre.place(x=650, y=245)


Bouton_affiche = Button(text = "Affiche sauvegarde", fg = "black", bg = "white", command = affiche,
font="Arial 30", width=10)
Bouton_affiche.place(x=650, y=350)
MaFenetre.mainloop()

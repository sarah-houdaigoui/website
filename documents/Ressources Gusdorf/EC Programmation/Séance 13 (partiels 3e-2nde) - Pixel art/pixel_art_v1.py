from tkinter import *

def clique(event) :
    x,y = event.x, event.y
    zone_x, zone_y = x//25,y//25
    MonCanevas.create_rectangle(zone_x*25, zone_y*25,zone_x*25+24, zone_y*25 +24,
    fill=couleurs[i], outline=couleurs[i])
    
MaFenetre = Tk()
MaFenetre.geometry("600x600")
MonCanevas = Canvas(MaFenetre, width = 600, height = 500, bg = "white")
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
    Bouton_couleur.place(x=10, y=515)

Bouton_couleur = Button(text = "Couleur", fg = "black", bg = couleurs[i], command = change_couleur, 
font="Arial 30", width=10)
Bouton_couleur.place(x=10, y=515)

def reinitialise() :
    global MonCanevas
    MonCanevas.delete(ALL)

Bouton_reinitialise = Button(text = "Blank", fg = "black", bg = "white", command = reinitialise, 
font="Arial 30", width=10)
Bouton_reinitialise.place(x=280, y=515)

MaFenetre.mainloop()

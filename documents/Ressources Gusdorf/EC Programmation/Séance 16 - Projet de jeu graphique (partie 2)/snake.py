# Modules nécessaires pour coder le jeu
from tkinter import *
from random import randint

# Fonction qui fait jouer le jeu
def jeu():
    global pX,pY
    global Serpent
    global pomme

    # On  efface le canevas
    can.delete('all')

    # On redessine au bon endroit le corps du serpent
    i=len(Serpent)-1
    while i > 0:
        Serpent[i][0]=Serpent[i-1][0]
        Serpent[i][1]=Serpent[i-1][1]
        can.create_oval(Serpent[i][0], Serpent[i][1], Serpent[i][0] +10, Serpent[i][1]+10,outline='green', fill='white')
        i=i-1

    # On trouve le nouvel emplacement de la tête du serpent en fonction de la direction de déplacement
    if direction  == 'gauche':
        Serpent[0][0]  = Serpent[0][0] - depl
        if Serpent[0][0] < 0:
            Serpent[0][0] = 490
    elif direction  == 'droite':
        Serpent[0][0]  = Serpent[0][0] + depl
        if Serpent[0][0] > 490:
            Serpent[0][0] = 0
    elif direction  == 'haut':
        Serpent[0][1]  = Serpent[0][1] - depl
        if Serpent[0][1] < 0:
            Serpent[0][1] = 490
    elif direction  == 'bas':
        Serpent[0][1]  = Serpent[0][1] + depl
        if Serpent[0][1] > 490:
            Serpent[0][1] = 0

    # On dessine la tête du serpent
    can.create_oval(Serpent[0][0], Serpent[0][1], Serpent[0][0]+10, Serpent[0][1]+10,outline='green', fill='red')

    # On dessine la pomme au bon endroit
    pomme = can.create_rectangle(pX, pY, pX+10, pY+10, outline='green', fill='green')

    # Si le serpent mange la pomme, ce qui est à l'intérieur du "if" est exécuté
    if Serpent[1][0]==pX and Serpent[1][1]==pY :
        #On remet une pomme au hasard
        pX = randint(0, 49)*10
        pY = randint(0, 49)*10
        can.coords(pomme,pX, pY, pX+10, pY+10)
        #On ajoute un nouveau point au serpent
        Serpent.append([0,0])

    # On attend 70 ms avant de recommencer à exécuter la fonction jeu
    fen.after(70, jeu)


# Initialisation des variables
x = 250 # position initiale du serpent
y = 20 # position initiale du serpent
depl = 10 # nombre de pixels du déplacement du serpent
direction = 'bas' # direction initiale du serpent
Serpent=[[x,y],[x+10,y+10],[x+20,y+20],[0,0]] # Liste des morceaux du serpent et leurs emplacement

# Position de la pomme
pX = randint(0, 49)*10
pY = randint(0, 49)*10

# Mise en place de la fenêtre Tkinter et du canevas
fen = Tk()
fen.geometry("510x550+50+50")
fen.title("Snake")
can = Canvas(fen, width=500, height=500, bg='black')
can.place(x=5, y=5)

b1 = Button(fen, text='Lancer', command=jeu, bg='white', fg='green')
b1.place(x=10, y=510)

b2 = Button(fen, text='Quitter', command=fen.destroy, bg='white' , fg='green')
b2.place(x=455,y=510)

texte = Label(fen, text="SNAKE", bg='white' , fg='red', font = "Arial 25")
texte.place(x=190, y=510)


# Gestion des flèches du clavier pour changer la direction du serpent
def left(event):
    global direction
    direction = 'gauche'

def right(event):
    global direction
    direction = 'droite'

def up(event):
    global direction
    direction = 'haut'

def down(event):
    global direction
    direction = 'bas'

fen.bind('<Right>', right)
fen.bind('<Left>', left)
fen.bind('<Up>' , up)
fen.bind('<Down>', down)

fen.mainloop()
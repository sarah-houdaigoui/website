from tkinter import *
from random import randint

def jeu():
    ########################
    # Fonction à compléter #
    ########################

    fen.after(70, jeu)


# Initialisation des variables
x = 250 # position initiale du serpent
y = 20 # position initiale du serpent
depl = 10 # nombre de pixels du déplacement du serpent
direction = 'bas'
Serpent=[[x,y],[x+10,y+10],[x+20,y+20],[0,0]]


#Position de la pomme
pX = randint(0, 49)*10
pY = randint(0, 49)*10


# Mise en place de la fenêtre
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


#U Utilisation des flèches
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
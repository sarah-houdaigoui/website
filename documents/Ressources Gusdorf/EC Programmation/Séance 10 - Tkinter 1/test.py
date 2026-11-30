from tkinter import *

def hall() :
    MaFenetre = Tk()
    MaFenetre.title("Ma fenêtre")
    MaFenetre.geometry("1000x500+0+0")
    titre = Label(MaFenetre, text="Hall d’entrée", bg = "blue", fg = "white",
    font = "Arial 30")
    titre.place(x=50,y=10)
    description = Label(MaFenetre, text=
    "Tu es dans le hall d’entrée, Jean-Marc te salue. Tu peux à partir d’ici aller dans le couloir.",
    font = "Arial 15")
    description.place(x=50, y=100)
    couloir = Button(MaFenetre, text = "aller dans le couloir", bg = "grey", fg = "white",
    font = "Arial 15")
    couloir.place(x=10,y=200)

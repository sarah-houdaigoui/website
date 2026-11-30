from tkinter import *

MaFenetre = Tk()
MaFenetre.geometry("700x600")
MonCanevas = Canvas(MaFenetre, width = 700, height = 600, bg = "white")
MonCanevas.place(x=0, y=0)
MonCanevas.create_rectangle(100, 100, 150, 150, outline="black", width=5, fill="purple")
MaFenetre.mainloop()

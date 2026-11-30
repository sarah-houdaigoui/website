from tkinter import *
import random
import time

couleurs = ["red", "blue", "yellow", "green", "pink", "orange", "purple"]

def rond() :
    x,y = random.randint(0,700),random.randint(0,600)
    t = random.randint(20,70)
    i = random.randint(0,len(couleurs)-1)
    MonCanevas.create_oval(x-t,y-t,x+t,y+t, fill=couleurs[i], outline="black", width=2)

MaFenetre = Tk()
MaFenetre.geometry("700x600")
MonCanevas = Canvas(MaFenetre, width = 700, height = 600, bg = "white")
MonCanevas.place(x=0, y=0)

while True :
    t1 = time.time()
    t2 = time.time()
    while t2-t1 < 0.05 :
        t2 = time.time()
    rond()
    MaFenetre.update()



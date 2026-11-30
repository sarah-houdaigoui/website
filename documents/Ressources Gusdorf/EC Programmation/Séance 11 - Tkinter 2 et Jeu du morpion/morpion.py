from tkinter import *

tour = "rond"

def clique(event) :
    global tour
    x,y = event.x, event.y
    zone_x, zone_y = x//100,y//100
    if tour == "rond" :
        MonCanevas.create_oval(zone_x*100 + 25, zone_y*100 + 25,zone_x*100 + 75, zone_y*100 + 75)
        tour = "croix"
    elif tour == "croix" :
        MonCanevas.create_line(zone_x*100 + 25, zone_y*100 + 25,zone_x*100 + 75, zone_y*100 + 75)
        MonCanevas.create_line(zone_x*100 + 25, zone_y*100 + 75,zone_x*100 + 75, zone_y*100 + 25)
        tour = "rond"
    
MaFenetre = Tk()
MaFenetre.geometry("700x600")
MonCanevas = Canvas(MaFenetre, width = 300, height = 300, bg = "white")
MonCanevas.place(x=5, y=5)
MonCanevas.create_line(10, 100, 290, 100)
MonCanevas.create_line(10, 200, 290, 200)
MonCanevas.create_line(100, 10, 100, 290)
MonCanevas.create_line(200, 10, 200, 290)


MonCanevas.bind("<Button>",clique)

MaFenetre.mainloop()

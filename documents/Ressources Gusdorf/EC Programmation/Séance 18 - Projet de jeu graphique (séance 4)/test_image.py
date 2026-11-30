from tkinter import *
from PIL import Image, ImageTk

fenetre = Tk()
fenetre.geometry("500x500+100+100")
canevas = Canvas(fenetre, width=400, height=400, bg="white")
canevas.place(x=0,y=0)


#img = PhotoImage(file='/Users/user/Documents/ENS/5e année/EC Programmation/Séance 18 - Projet de jeu graphique (séance 4)/pygame-logo.gif')
#canevas.create_image(0,0, anchor=NW, image=img)

img = Image.open('/Users/user/Documents/ENS/5e année/EC Programmation/Séance 18 - Projet de jeu graphique (séance 4)/pygame-logo.gif')
resize_img = img.resize((400, 200))
img = ImageTk.PhotoImage(resize_img)
canevas.create_image(0,0, anchor=NW, image=img)


fenetre.mainloop()
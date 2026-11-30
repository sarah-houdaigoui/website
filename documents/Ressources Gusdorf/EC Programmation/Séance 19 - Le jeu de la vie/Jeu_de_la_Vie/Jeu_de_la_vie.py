import numpy as np
from tkinter import *

###############################################################################

def readRLE(filename, Cshape=(50,50), position = (10,10), rH=False,rV=False,tp=False):
    '''Permet de lire un fichier de données et de le transformer en tableau Python
    Les fichiers RLE contiennent chacun une configuration de départ pour le Jeu de la vie'''

    # Open file and cast it into a unique string
    f = open(filename,"r")
    s = ''
    while True:
        l = f.readline()
        if l == '':             # Empty indicates end of file. An empty line would be '\n'
            break
        if l[0] =='#':
            continue
        if l[0] =='x':
            continue
        s = s + l[:-1]   # To remove EOL
    f.close()


    # Create matrix
    SHAPE_MAX = (2500,2500)
    B = np.zeros(SHAPE_MAX).astype(bool)

    # We parse each character and decide accordingly what to do
    # If the character is a digit, we keep going until we reach 'b' or 'o'
    curX, curY = 0, 0
    qs = ''
    for c in s:

        # End of file
        if c=='':
            break

        # Next Line
        if c=='$':
            q = 1 if qs=='' else int(qs)
            curY += q
            curX = 0
            qs = ''

        # Digit (check ascii code for a digit from 0 to 9)
        if ord(c)>47 and ord(c)<58:  #
            qs = qs + c

        # Alive (o) or Dead (b) cell
        if c == 'b' or c=='o':
            q = 1 if qs=='' else int(qs)
            for i in range(q):
                B[curX, curY] = False if c=='b' else True
                curX += 1
            qs = ''





    posX, posY = position
    BshapeY=max(np.where(sum(B)>0)[0])+1
    BshapeX=max(np.where(sum(B.T)>0)[0])+1

    B = B[0:BshapeX,0:BshapeY]

    if rV:
        B=B[:,::-1]
    if rH:
        B=B[::-1,:]
    if tp:
        B=B.T

    C = np.zeros(Cshape)
    C[posX:(posX+B.shape[0]),posY:(posY+B.shape[1])] = np.copy(B)

    return C.astype(bool)

###############################################################################


def evolve(X):
    ''' Fait évoluer la configuration du Jeu de la vie d'un cran
    X = tableau du plateau du Jeu de la vie '''
    # Dead cells as a boundary condition
    # Count neighbours
    # Alive if 3 neighbours or 2 neighbours and already alive

    Xi = X.astype(int)
    neigh = np.zeros(Xi.shape)
    neigh[1:-1,1:-1] = (Xi[:-2,:-2]  + Xi[:-2,1:-1] + Xi[:-2,2:] +
                        Xi[1:-1,:-2] +                Xi[1:-1,2:]  +
                        Xi[2:,:-2]   + Xi[2:,1:-1]  + Xi[2:,2:])

    return np.logical_or(neigh==3,np.logical_and(Xi==1,neigh==2))

###############################################################################

def get_history(B,T):
    '''Donne l'historique de toutes les configurations qui se sont succedées dans le Jeu de la vie
    B = tableau de départ du Jeu de la vie
    T = Nombre de tours qu'on fait effectuer au Jeu de la vie'''
    history = np.zeros((T,B.shape[0], B.shape[1]),dtype=bool)
    for t in range(T):
        history[t,:,:] = B
        B = evolve(B)
        print(t)
    return history

################################

def grille() :
    """Création de la grille (quadrillage sur Tkinter)"""
    c_x = 0
    while c_x <= width:
        canevas.create_line(c_x,0,c_x,height,width=1,fill='grey')
        c_x+=5
    c_y = 0
    while c_y <= height:
        canevas.create_line(0,c_y,width,c_y,width=1,fill='grey')
        c_y+=5


def run_evolution(history) :
    """Affiche sur Tkinter le déroulé du Jeu de la vie
    history = tableau contenant toutes les configurations du Jeu de la vie qui se succèdent"""
    T,m,n = history.shape
    print(m,n)
    t = 0
    while t < T :
        canevas.delete("all")
        grille()
        for i in range(m) :
            for j in range(n) :
                x, y = i*5,j*5
                if history[t,i,j] :
                    canevas.create_rectangle(x, y, x+5, y+5, fill='black')
        fenetre.update()
        t = t+1
        fenetre.after(100)


"""Création de la fenêtre Tkinter"""
width, height = 800, 500

fenetre = Tk()
fenetre.title("Jeu de la vie")
fenetre.geometry("1000x600+50+50")

canevas = Canvas(fenetre, width = width, height = height, bg ='white')
canevas.place(x=0, y=0)

fenetre.update()

################################

def do_it(pattern,shapeY,pos,T, rH=False, rV=False, tp=False):
    global history
    '''Récupère une configuration de départ pour le Jeu de la Vie depuis un fichier RLE et affiche l'évolution dans une fenêtre Tkinter
    Options :
    * pos = où est positionné le motif sur la grille
    * rH, rV et tp pour inverser horizontalement, verticalement ou les deux
    '''
    # 16/9 ratio
    shape = (int(1.78*shapeY),shapeY)

    # Read RLE file in the rle folder
    B = readRLE("rle/"+pattern+".rle", shape, pos,rH=rH,rV=rV, tp=tp)

    # Build history and run it
    history = get_history(B,T)
    fenetre.after(1000)
    run_evolution(history)

################################

'''Ensemble des configurations de départ pour le Jeu de la Vie qui sont montrés dans la vidéo'''
'''Pour visualiser l'évolution d'une des configurations, décommenter le code correspondant (un paquet de 5 lignes : enlever les #)'''

#pattern = "example1"
#shapeY = 10
#pos = (6,4)
#T = 15
#do_it(pattern,shapeY,pos,T)

#pattern = "blinker"
#shapeY = 9
#pos = (6,4)
#T = 30
#do_it(pattern,shapeY,pos,T)

#pattern = "four"
#shapeY = 9
#pos = (6,4)
#T = 10
#do_it(pattern,shapeY,pos,T)

#pattern = "five"
#shapeY = 18
#pos = (13,8)
#T = 20
#do_it(pattern,shapeY,pos,T)

#pattern = "example2"
#shapeY = 10
#pos = (7,4)
#T = 15
#do_it(pattern,shapeY,pos,T)

#pattern = "stills"
#shapeY = 24
#pos = (8,2)
#T = 4
#do_it(pattern,shapeY,pos,T)

#pattern = "oscillos"
#shapeY = 16
#pos = (4,2)
#T = 30
#do_it(pattern,shapeY,pos,T)

#pattern = "beehiveplus"
#shapeY = 20
#pos = (15,7)
#T = 30
#do_it(pattern,shapeY,pos,T)

#pattern = "stairs6"
#shapeY = 28
#pos = (22,13)
#T = 100
#do_it(pattern,shapeY,pos,T)

#pattern = "Rpento"
#shapeY = 100
#pos = (70,55)
#T = 1500
#do_it(pattern,shapeY,pos,T)

#pattern = "cthulhu"
#shapeY = 17
#pos = (9,2)
#T = 10
#do_it(pattern,shapeY,pos,T,rV=True)

#pattern = "exploder"
#shapeY = 20
#pos = (15,7)
#T = 100
#do_it(pattern,shapeY,pos,T)

#pattern = "ten"
#shapeY = 15
#pos = (8,7)
#T = 100
#do_it(pattern,shapeY,pos,T)

#pattern = "104P177"
#shapeY = 70
#pos = (40,12)
#T = 1000
#do_it(pattern,shapeY,pos,T)

#pattern = "spaceships"
#shapeY = 40
#pos = (60,9)
#T = 130
#do_it(pattern,shapeY,pos,T,rH=True)

#pattern = "canadagoose"
#shapeY = 50
#pos = (50,35)
#T = 150
#do_it(pattern,shapeY,pos,T, rH=True)

#pattern = "60P5H2V0"
#shapeY = 50
#pos = (3,16)
#T = 200
#do_it(pattern,shapeY,pos,T,rV=True,rH=True, tp=True)

#pattern = "puffer1"
#shapeY = 150
#pos = (5,65)
#T = 600
#do_it(pattern,shapeY,pos,T,rV=True,tp=True)

#pattern = "backrake3"
#shapeY = 200
#pos = (5,90)
#T = 500
#do_it(pattern,shapeY,pos,T,rV=True,tp=True)

#pattern = "linepuffer"
#shapeY = 300
#pos = (50,65)
#T = 800
#do_it(pattern,shapeY,pos,T,rV=True,tp=True)

#pattern = "gosperglidergun"
#shapeY = 60
#pos = (5,5)
#T = 200
#do_it(pattern,shapeY,pos,T)

#pattern = "10cellinfinitegrowth"
#shapeY = 360
#pos = (200,200)
#T = 4000
#do_it(pattern,shapeY,pos,T)

#pattern = "breeder1"
#shapeY = 1080
#pos = (10,400)
#T = 2500
#do_it(pattern,shapeY,pos,T,rV=True)

#pattern = "max"
#shapeY = 720
#pos = (640,360)
#T = 1000 # 1000
#do_it(pattern,shapeY,pos,T)

#pattern = "p41660p5h2v0gun"
#shapeY = 1200
#pos = (500,100)
#T = 5000 # 1000
#do_it(pattern,shapeY,pos,T)

#pattern = "otcametapixeloff"
#shapeY = 2200
#pos = (800,50)
#T = 100 # 1000
#do_it(pattern,shapeY,pos,T)

########################################

fenetre.mainloop()
# Installation (nécessite Python 3 ou mieux):
# pip install pygame

# Le module pygame nous permet de faire des jeux... mais surtout de jouer des fichiers audio
import pygame

# On initialise le module audio de pygame, appelé mixer
pygame.mixer.init()
# On crée une variable musique qui représente notre fichier audio qu'on charge depuis le disque
musique = pygame.mixer.music.load("/Users/user/Documents/ENS/5e année/EC Programmation/Séance 16 - Projet de jeu graphique (partie 2)/audio pythonmusique.mp3")

# Ici, il faut savoir que pygame ne peut gérer qu'une seule musique à la fois (quand on utilise) pygame.mixer.music
# Cependant, il est possible de jouer plusieurs sons avec pygame.mixer.sound

# On joue le fichier audio. Le paramètre -1 indique a pygame de jouer la musique en boucle, même si celle ci se finit
pygame.mixer.music.play(-1)

# On fait une boucle infini pour que le programme continue son éxécution, ici pour qu'on puisse entendre la musique
while True:
    pass
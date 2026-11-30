from pygame import mixer

mixer.init()
musique = mixer.music.load("/Users/user/Documents/ENS/5e année/EC Programmation/Séance 16 - Projet de jeu graphique (partie 2)/audio python/musique.mp3")
pygame.mixer.music.play(-1)

while True:
    pass
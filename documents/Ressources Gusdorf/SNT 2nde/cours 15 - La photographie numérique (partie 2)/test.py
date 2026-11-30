from PIL import Image
img = Image.open("pomme.jpg")
largeur_image=500
hauteur_image=500
for y in range(hauteur_image):
    for x in range(largeur_image):
        r,v,b=img.getpixel((x,y))
        n_r=255-r
        n_v=255-v
        n_b=255-b
        img.putpixel((x,y),(n_r,n_v,n_b))
img.show()


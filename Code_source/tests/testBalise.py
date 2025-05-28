from BSKRA.controller.Controller_StrategiesMouvements import contientBalise
import cv2

#balise complete
Balise = cv2.imread("./image/balise.png")
if Balise is None:
    print("Erreur : image non trouvée.")
else:
    print("Image chargée ! Dimensions :", Balise.shape)

#image blanche censer renvoyer faux
blanc = cv2.imread("./image/test.jpg")

#image bleu et vert censer renvoyer 204203
bleu_vert = cv2.imread("./image/bleu_vert.png")
if bleu_vert is None:
    print("Erreur : image non trouvée.")
else:
    print("Image chargée ! Dimensions :", bleu_vert.shape)

#image rouge et jaune avec un peu de vert et bleu censer renvoyer un nombre negatif
rouge_jaune = cv2.imread("./image/gauche.png")
if rouge_jaune is None:
    print("Erreur : image non trouvée.")
else:
    print("Image chargée ! Dimensions :", rouge_jaune.shape)


#inverse du précédent
droite = cv2.imread("./image/droite.png")
if droite is None:
    print("Erreur : image non trouvée.")
else:
    print("Image chargée ! Dimensions :", droite.shape)



print(contientBalise(Balise))
print("\n")
print(contientBalise(blanc))
print("\n")
print(contientBalise(bleu_vert))
print("\n")
print(contientBalise(rouge_jaune))
print("\n")
print(contientBalise(droite))

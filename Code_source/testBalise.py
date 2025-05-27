import threading
from BSKRA.simulation import Environment, Obstacle, Horloge, Robot, Simulateur, AdapterSimule
from BSKRA.controller import Controller
from BSKRA.interface.simulation3D import Simulation3D
from BSKRA.controller.Controller_StrategiesMouvements import contientBalise

# Création de l'environnement, du robot et des obstacles
obstacles = [
    Obstacle((500, 600), 35, 'C'),
    Obstacle((570, 300), 40, 'R', 20),
    Obstacle((400, 400), 50, 'O')
]
environnement = Environment(800, 800, obstacles)
robot = Robot(150, 300)
adapter = AdapterSimule(robot,environnement)
horloge = Horloge()
strategies = []

# Création du contrôleur avec la liste de stratégies
controller = Controller(strategies)
simulation = Simulateur(adapter, controller)


import cv2

#balise complete
Balise = cv2.imread("image/balise.png")
if Balise is None:
    print("Erreur : image non trouvée.")
else:
    print("Image chargée ! Dimensions :", Balise.shape)

#image blanche censer renvoyer faux
blanc = cv2.imread("image/test.jpg")

#image bleu et vert censer renvoyer 204203
bleu_vert = cv2.imread("image/bleu_vert.png")
if bleu_vert is None:
    print("Erreur : image non trouvée.")
else:
    print("Image chargée ! Dimensions :", bleu_vert.shape)

#image rouge et jaune avec un peu de vert et bleu censer renvoyer un nombre negatif
rouge_jaune = cv2.imread("image/gauche.png")
if rouge_jaune is None:
    print("Erreur : image non trouvée.")
else:
    print("Image chargée ! Dimensions :", rouge_jaune.shape)


#inverse du précédent
droite = cv2.imread("image/droite.png")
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




# def run_simulation():


#     while True:
#         image = adapter.get_image()
#         if image is not None:
#             resultat, decalage = contientBalise(image)
#             print(f"Balise détectée : {resultat}, décalage : {decalage}")
#         else:
#             print("Aucune image capturée.")
#         time.sleep(0.1)


# # Exécuter la simulation dans un thread séparé
# sim_thread = threading.Thread(target=run_simulation, daemon=True)
# sim_thread.start()
# # Initialisation de Pygame
# simulation_3d = Simulation3D(obstacles, robot, environnement, horloge,adapter)
# simulation_3d.start()

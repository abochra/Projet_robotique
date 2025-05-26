from robot2IN013 import Robot2IN013
from AdapterReel import AdapterReel
from Controller_StrategiesMouvements import Controller, StrategieSuivreBalise, StrategieAvance, StrategieTourne,StrategieMurPlusProche
import time

#Initialisation
from robot2IN013 import Robot2IN013
from AdapterReel import AdapterReel
r = Robot2IN013()
a = AdapterReel(r)
r.start_recording()
# Création des stratégies
strategie1 = StrategieSuivreBalise(a)  # avancer de 200 mm
liste_strategies = [strategie1]
controller = Controller(liste_strategies)

print("\n=== Début des stratégies ===")
controller.lancer_strat()

print("\n=== Fin des stratégies ===")
print("Distance totale parcourue :", a.get_distance_parcourue())
print("Angle total parcouru :", a.get_angle_parcouru())
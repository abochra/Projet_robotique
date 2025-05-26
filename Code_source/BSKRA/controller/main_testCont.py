from robot2IN013 import Robot2IN013
from AdapterReel import AdapterReel
from Controller_StrategiesMouvements import Controller, StrategieAvance, StrategieTourne,StrategieMurPlusProche, StrategieSuivreBalise,StrategieContourneObstacle
import time

#Initialisation
mockup = Robot2IN013()
adapter = AdapterReel(mockup)
mockup.start_recording()
# Création des stratégies
strategie1 = StrategieSuivreBalise(adapter)
liste_strategies = [strategie1]
controller = Controller(liste_strategies)

print("\n=== Début des stratégies ===")
controller.lancer_strat()

print("\n=== Fin des stratégies ===")
print("Distance totale parcourue :", adapter.get_distance_parcourue())
print("Angle total parcouru :", adapter.get_angle_parcouru())
from robot2I013 import Robot2IN013
from AdapterReel import AdapterReel
from Controller_StrategiesMouvements import Controller, StrategieAvance, StrategieTourne,StrategieContourneObstacle
import time

#Initialisation
mockup = Robot2IN013()
adapter = AdapterReel(mockup)

# Création des stratégies
#strategie1 = StrategieAvance(adapter, distance=1000, vitesse=200)  # avancer de 200 mm
#strategie2 = StrategieTourne(adapter, angle=90, v_ang=100)        # tourner de 90°
strategie1 = StrategieContourneObstacle(adapter, distance=1000, vitesse=200)

# Lancer les stratégies via le contrôleur
liste_strategies = [strategie1]
controller = Controller(liste_strategies)

print("\n=== Début des stratégies ===")
while controller.actif:
    controller.update()
    print("Distance actuelle :", adapter.get_distance_parcourue())
    print("Angle actuel :", adapter.get_angle_parcouru())

    time.sleep(0.1)  # Simulation du pas de temps

print("\n=== Fin des stratégies ===")
print("Distance totale parcourue :", adapter.get_distance_parcourue())
print("Angle total parcouru :", adapter.get_angle_parcouru())
from robot2I013 import Robot2IN013
from AdapterReel import AdapterReel
from Controller_StrategiesMouvements import Controller, StrategieAvance, StrategieTourne,StrategieMurPlusProche, StrategieSuivreBalise
import time

#Initialisation
mockup = Robot2IN013()
adapter = AdapterReel(mockup)
mockup.start_recording()
# Création des stratégies
strategie1 = StrategieAvance(adapter, distance=1000, vitesse=200)  # avancer de 200 mm
strategie2 = StrategieTourne(adapter, angle=90, v_ang=100)
strategie3 = StrategieAvance(adapter, distance=100, vitesse=200)  # avancer de 200 mm
strategie4 = StrategieTourne(adapter, angle=90, v_ang=100)
strategie5 = StrategieAvance(adapter, distance=100, vitesse=200)  # avancer de 200 mm
strategie6 = StrategieTourne(adapter, angle=90, v_ang=100)
strategie7 = StrategieAvance(adapter, distance=100, vitesse=200)  # avancer de 200 mm
strategie8 = StrategieTourne(adapter, angle=90, v_ang=100)        # tourner de 90°
strategie9 = StrategieMurPlusProche(adapter)
strategie10=StrategieSuivreBalise(adapter)
# Lancer les stratégies via le contrôleur
#liste_strategies = [strategie1, strategie2]
liste_strategies = [strategie3, strategie10]
controller = Controller(liste_strategies)

print("\n=== Début des stratégies ===")
while controller.actif:
    controller.update()
    # print("Distance actuelle :", adapter.get_distance_parcourue())
    # print("Angle actuel :", adapter.get_angle_parcouru())
    # print("Vitesse actuelle :", strategie1.vitesse)
    time.sleep(0.1)  # Simulation du pas de temps

print("\n=== Fin des stratégies ===")
print("Distance totale parcourue :", adapter.get_distance_parcourue())
print("Angle total parcouru :", adapter.get_angle_parcouru())
from BSKRA.simulation import MockupRobot, AdapterReel
from BSKRA.controller import Controller, StrategieAvance, StrategieTourne
import time

#Initialisation
mockup = MockupRobot()
adapter = AdapterReel(mockup)

# Création des stratégies
strategie1 = StrategieAvance(adapter, distance=10, vitesse=1)  # avancer de 200 mm
strategie2 = StrategieAvance(adapter, distance=10, vitesse=1)        # tourner de 90°

# Lancer les stratégies via le contrôleur
liste_strategies = [strategie1, strategie2]
controller = Controller(liste_strategies)

print("\n=== Début des stratégies ===")
while controller.actif:
    controller.update()
    print("Distance Total :", adapter.distance_parcourue)
    print("Distance actuelle :", adapter.get_distance_parcourue())
    print("Angle actuel :", adapter.get_angle_parcouru())

    time.sleep(0.1)  # Simulation du pas de temps

print("\n=== Fin des stratégies ===")
print("Distance totale parcourue :", adapter.get_distance_parcourue())
print("Angle total parcouru :", adapter.get_angle_parcouru())
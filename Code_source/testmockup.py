import time
from BSKRA.simulation import MockupRobot
from BSKRA.simulation import AdapterReel
from BSKRA.controller import Controller
from BSKRA.controller.Controller_StrategiesMouvements import StrategieAvance, StrategieTourne

# Initialisation
robot = MockupRobot()
adapter = AdapterReel(robot)

# Création des stratégies
strategie1 = StrategieAvance(adapter, distance=200, vitesse=1)  # avancer de 200 mm
strategie2 = StrategieTourne(adapter, angle=15, v_ang=1)        # tourner de 90°

# Lancer les stratégies via le contrôleur
liste_strategies = [strategie1, strategie2]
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

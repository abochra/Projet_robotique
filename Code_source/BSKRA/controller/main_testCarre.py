from robot2IN013 import Robot2IN013
from AdapterReel import AdapterReel
from Controller_StrategiesMouvements import Controller, StrategieAvance, StrategieCondition, StrategieBoucle, StrategieTourne,StrategieMurPlusProche, StrategieSuivreBalise
import time

#Initialisation
mockup = Robot2IN013()
adapter = AdapterReel(mockup)
mockup.start_recording()
# Création des stratégies
strategie1 = StrategieAvance(adapter, distance=250, vitesse=100)  # avancer de 200 mm
strategie2 = StrategieTourne(adapter, angle=90, v_ang=25)
strategie3 = StrategieAvance(adapter, distance=250, vitesse=100)  # avancer de 200 mm
strategie4 = StrategieTourne(adapter, angle=90, v_ang=25)
strategie5 = StrategieAvance(adapter, distance=250, vitesse=100)  # avancer de 200 mm
strategie6 = StrategieTourne(adapter, angle=90, v_ang=25)
strategie7 = StrategieAvance(adapter, distance=250, vitesse=100)  # avancer de 200 mm
strategie8 = StrategieTourne(adapter, angle=90, v_ang=25)        # tourner de 90°
strategie9 = StrategieMurPlusProche(adapter)
strategie10=StrategieSuivreBalise(adapter)
# Lancer les stratégies via le contrôleur
liste_strategies = [strategie1, strategie2]
#liste_strategies = [strategie1,strategie2,strategie3,strategie4,strategie5,strategie6,strategie7,strategie8]
TracerCarre = StrategieBoucle(liste_strategies, 4)
controller = Controller(TracerCarre)

print("\n=== Début des stratégies ===")
controller.lancer_strat()

print("\n=== Fin des stratégies ===")
print("Distance totale parcourue :", adapter.get_distance_parcourue())
print("Angle total parcouru :", adapter.get_angle_parcouru())
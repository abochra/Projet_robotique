from robot2IN013 import Robot2IN013
from AdapterReel import AdapterReel
from Controller_StrategiesMouvements import Controller, StrategieAvance, StrategieCarre, StrategieBoucle, StrategieTourne,StrategieMurPlusProche, StrategieSuivreBalise
import time

#Initialisation
mockup = Robot2IN013()
adapter = AdapterReel(mockup)
carre= StrategieCarre(adapter)
controller = Controller([carre])

print("\n=== Début des stratégies ===")
controller.lancer_strat()

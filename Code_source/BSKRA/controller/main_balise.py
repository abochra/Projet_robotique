import time
from robot2IN013 import Robot2IN013
from AdapterReel import AdapterReel
from Controller_StrategiesMouvements import Controller, StrategieSuivreBalise

#Initialisation
r = Robot2IN013()
a = AdapterReel(r)
r.start_recording()

# Création des stratégies
time.sleep(0.3)
strategie1 = StrategieSuivreBalise(a)  # avancer de 200 mm
liste_strategies = [strategie1]
controller = Controller(liste_strategies)
time.sleep(0.3)
print("\n=== Début des stratégies ===")
controller.lancer_strat()


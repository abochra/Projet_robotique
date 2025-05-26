

#Initialisation
from robot2IN013 import Robot2IN013
from AdapterReel import AdapterReel
r = Robot2IN013()
a = AdapterReel(r)
r.start_recording()
# Création des stratégies
from Controller_StrategiesMouvements import Controller, StrategieSuivreBalise
strategie1 = StrategieSuivreBalise(a)  # avancer de 200 mm
liste_strategies = [strategie1]
controller = Controller(liste_strategies)

print("\n=== Début des stratégies ===")
controller.lancer_strat()


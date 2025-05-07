from robot2I013 import Robot2IN013
from AdapterReel import AdapterReel
from Controller_StrategiesMouvements import Controller, StrategieAvance, StrategieTourne
import time

#Initialisation
mockup = Robot2IN013()
adapter = AdapterReel(mockup)


while True:
    adapter.set_vitesse(200, 200)
    time.sleep(0.2)
    adapter.reset()
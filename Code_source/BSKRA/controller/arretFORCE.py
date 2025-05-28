from robot2IN013 import Robot2IN013
from AdapterReel import AdapterReel


#Initialisation
mockup = Robot2IN013()
adapter = AdapterReel(mockup)

adapter.stop()
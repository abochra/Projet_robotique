from BSKRA.simulation import MockupRobot, AdapterReel
from BSKRA.controller import Controller, StrategieAvance, StrategieTourne
import time

#Initialisation
mockup = MockupRobot()
adapter = AdapterReel(mockup)

# Création des stratégies
strategie1 = StrategieAvance(adapter, distance=200, vitesse=1)  # avancer de 200 mm
strategie2 = StrategieTourne(adapter, angle=90, v_ang=1)        # tourner de 90°


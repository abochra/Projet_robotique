from BSKRA.simulation import MockupRobot, AdapterReel, Simulateur
from BSKRA.controller import Controller

mockup = MockupRobot()
adapter = AdapterReel(mockup)

controller = Controller()
simulation = Simulateur(adapter, controller)
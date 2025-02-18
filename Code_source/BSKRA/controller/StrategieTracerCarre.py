from .StrategieAvance import StrategieAvance
from .StrategieTourne import StrategieTourne
from .StrategieSeq import StrategieSeq

class TracerCarre():
    def __init__(self, robot, distance):
        self.robot = robot
        self.distance = distance
        self.strategies = [
            StrategieAvance(distance, 1, robot),  # avance
            StrategieTourne(90, 30, robot),  # tourne a droite
            StrategieAvance(distance, 1, robot),  # avance
            StrategieTourne(90, 30, robot),  # tourne a droite
            StrategieAvance(distance, 1, robot),  # avance
            StrategieTourne(90, 30, robot),  # tourne a droite
            StrategieAvance(distance, 1, robot),  # avance
            StrategieTourne(90, 30, robot)   # tourne a droite
        ]
        self.strategie_seq = StrategieSeq(self.strategies, robot)

    def mise_a_jour(self):
        self.strategie_seq.mise_a_jour()

    def arret(self):
        return self.strategie_seq.arret()
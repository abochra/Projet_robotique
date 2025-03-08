from ..simulation import Environment, Obstacle
from ..simulation import Robot, CapteurDistance


class StrategieCondition():
    def __init__(self, strategie, condition):
        """
        """
        self.strategie = strategie
        self.condition = condition

    def mise_a_jour(self):
        """
        """
        if self.condition:
            self.strategie.mise_a_jour()
    
    def arret(self):
        """
        """
        return 
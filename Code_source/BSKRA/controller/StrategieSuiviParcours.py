class StrategieSuiviParcours():
    def __init__(self, parcours, robot):
        """
        Initialise la strategie de suivi de parcours.
        
        :parcours: liste de distances a parcourir en ligne droite
        :robot: objet Robot qui sera controle par cette strategie
        :index: indice de notre liste de distance parcours
        """
        self.parcours = parcours
        self.robot = robot
        self.index = 0
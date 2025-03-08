class StrategieCondition():
    def __init__(self, robot, strategie, condition):
        """Constructeur de la strategie condition
        Elle permet d'exécuter la stratégie seulement si la condition est remplie (= True)
        :strategie: stratégie à exécuter si la condition est remplie
        :condition: condition à remplir
        """
        self.robot = robot
        self.strategie = strategie
        self.condition = condition

    def mise_a_jour(self):
        """Met à jour la stratégie si la condition est remplie
        """
        if self.condition:  #si la condition est remplie
            self.strategie.mise_a_jour()  #on met à jour la stratégie à exécuter
    
    def arret(self):
        """Vérifie si la stratégie doit s'arrêter
        """
        return not self.condition or self.strategie.arret()   #on s'arrête si notre condition est fausse ou si la stratégie est finie
    


#Pour implémenter StrategieArretObs : 
# strategie_avance = StrategieAvance(robot, vitesse)
# strategie_arret_obs = StrategieCondition(robot, strategie_avance, robot.capteur.detecter_obstacle(robot.environnement) > 3 * robot.rayon_roue)
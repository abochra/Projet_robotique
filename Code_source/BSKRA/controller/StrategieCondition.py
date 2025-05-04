class StrategieCondition():
    def __init__(self, robot, strategie, fonction_test):
        """Constructeur de la strategie condition
        Elle permet d'exécuter la stratégie seulement si la condition est remplie (= True)
        :strategie: stratégie à exécuter si la condition est remplie
        :condition: condition à remplir
        """
        self.robot = robot
        self.strategie = strategie
        self.fonction_test = fonction_test

    def mise_a_jour(self):
        """Met à jour la stratégie si la condition est remplie
        """
        if self.fonction_test():               #si toutes les conditions sont verifiees, on met a jour la strategie
           self.strategie.mise_a_jour()
    
    def arret(self):
        """Vérifie si la stratégie doit s'arrêter
        """
        if not self.fonction_test():  # Si la condition est fausse, on arrête tout
            self.strategie.arret()
            return True
        return False

    def start(self):
        """Démarre la stratégie si la condition est remplie"""
        if self.fonction_test():               #si toutes les conditions sont verifiees, commence la strategie
            self.strategie.start()  # Démarre la stratégie sous condition


#Pour implémenter StrategieContournerObstacle : 
# def eviter_obstacle(self):
#     if self.adapter.get_dist_obstacle() < 45:
#         self.adapter.set_vitesse(0,0)
#         self.adapter.tourner(30)
#     else:
#         self.adapter.set_vitesse(10,10)


# strategie_avance = StrategieAvance(robot, vitesse)
# strategie_contourner_obs = StrategieCondition(adapter, strategie_avance, eviter_obstacle)
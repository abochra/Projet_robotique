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
        self.actif = False
        self.verif = True

    def verifier_conditions(self):
        """Vérifie si toutes les conditions sont vérifiées
        """
        for cond in self.condition:  #on parcourt toutes les conditions pour voir si elles sont TOUTES verifiees
            if not cond :       #si il y en a une qui n'est pas verifiee alors, la verification a echoue
               self.verif = False

    def mise_a_jour(self):
        """Met à jour la stratégie si la condition est remplie
        """
        self.verifier_conditions()
        if self.verif:               #si toutes les conditions sont verifiees, on met a jour la strategie
           self.strategie.mise_a_jour()
    
    def arret(self):
        """Vérifie si la stratégie doit s'arrêter
        """
        self.verifier_conditions()
        if not self.verif:  # Si la condition est fausse, on arrête tout
            self.actif = False
            self.strategie.arret()
            return True
        return False

    def start(self):
        """Démarre la stratégie si la condition est remplie"""
        self.verifier_conditions()
        if self.verif:               #si toutes les conditions sont verifiees, commence la strategie
            self.actif = True
            self.strategie.start()  # Démarre la stratégie sous condition


#Pour implémenter StrategieArretObs : 
# strategie_avance = StrategieAvance(robot, vitesse)
# strategie_arret_obs = StrategieCondition(robot, strategie_avance, robot.capteur.detecter_obstacle(robot.environnement) > 3 * robot.rayon_roue)
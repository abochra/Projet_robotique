from ..simulation import Robot

class StrategieSuiviParcours():
    def __init__(self, parcours, vitesse,robot):
        """
        Initialise la strategie de suivi de parcours.
        
        :parcours: liste de distances a parcourir en ligne droite
        :vitesse: vitesse de robot
        :robot: objet Robot qui sera controle par cette strategie
        :index: indice de notre liste de distance parcours
        """
        self.parcours = parcours
        self.vitesse = vitesse
        self.robot = robot
        self.index = 0
        self.actif = False 

    def mise_a_jour(self):
        """
        Met a jour la strategie en fonction de l'etape actuelle du parcours   
        """
        if self.index < len(self.parcours):
            distance_a_parcourir = self.parcours[self.index]
            self.robot.set_vitesse_roues(self.vitesse, self.vitesse)  
            self.robot.distance_parcourue += self.vitesse * 0.1  # mettre a jour la distance parcourue
            if self.robot.distance_parcourue >= distance_a_parcourir:
                self.robot.distance_parcourue = 0
                self.index += 1

    def arret(self):
        """
        Verifie si le parcours est termine
        """
        if self.index >= len(self.parcours):
            self.actif = False  # Désactive la stratégie une fois terminée
            return True
        return False

                #if not self.actif or self.index >= len(self.parcours):
                #           return  # Ne rien faire si la stratégie est arrêtée ou si le parcours est terminé
                        
                #      distance_a_parcourir = self.parcours[self.index]
                #     self.robot.set_vitesse_roues(self.vitesse, self.vitesse)  
                    #    self.robot.distance_parcourue += self.vitesse * 0....  # Mettre à jour la distance parcourue
                        
                    #   if self.robot.distance_parcourue >= distance_a_parcourir:
                    #      self.robot.distance_parcourue = 0
                    #     self.index += 1
    def start(self):
        """
        Démarre le suivi du parcours
        """
        self.index = 0  
        self.robot.distance_parcourue = 0 
        self.actif = True  # Active la stratégie



class StrategieBoucle():
    def __init__(self, robot, strategies, repetitions):
        """Constructeur de la stratégie boucle
        Elle permet d'exécuter plusieurs fois une strategie ou une sequence de stratégies
        :strategies: la séquence de stratégies à exécuter en boucle
        :robot: le robot associé 
        :repetitions: le nombre de fois qu'on veut exécuter les stratégies
        """
        self.strategies = strategies
        self.robot = robot
        self.repetitions = repetitions
        self.compteur = 0   #compte le nombre de fois qu'on exécute les stratégies

    def mise_a_jour(self):
        """Met à jour la stratégie actuelle et passe à la suivante
        """
        if self.compteur < self.repetitions:
            return 0

    
    def arret(self):
        """Vérifie si on a fini d'exécuter le nombre de répétitions demandé
        """
        return self.compteur >= self.repetitions
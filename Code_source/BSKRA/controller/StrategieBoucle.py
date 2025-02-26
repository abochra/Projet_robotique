from .StrategieSeq import StrategieSeq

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
        self.ind = 0        #indice de la stratégie qu'on est entrain d'exécuter

    def mise_a_jour(self):
        """Met à jour la stratégie actuelle et passe à la suivante et si on a fini de faire la séquence on vérifie si on a bien exécuter la séquence self.repetitions fois
        """
        if self.compteur < self.repetitions:   #si on a toujours pas atteint notre nombre d'exécutions de la boucle souhaité
            self.strategies[self.ind].mise_a_jour()   #appel de la méthode mise a jour pour chaque stratégie de la séquence
            if self.strategies[self.ind].arret(): #si on a fini d'exécuter la stratégie actuelle on passe à la suivante
                self.ind += 1
                if self.ind >= len(self.strategies):   #si on a fini de parcourir la séquence de stratégies
                    self.ind = 0                       #on revient à la premiere stratégie de la séquence
                    self.compteur += 1                 #on incrémente notre variable compteur car on a effectué la séquence 1 fois de plus   
    
    def arret(self):
        """Vérifie si on a fini d'exécuter le nombre de répétitions demandé
        """
        return self.compteur >= self.repetitions
from .StrategieSeq import StrategieSeq

class StrategieBoucle():
    def __init__(self, strategies, repetitions):
        """Constructeur de la stratégie boucle
        Elle permet d'exécuter plusieurs fois une strategie ou une sequence de stratégies
        :strategies: la séquence de stratégies à exécuter en boucle
        :repetitions: le nombre de fois qu'on veut exécuter les stratégies
        """
        self.actif = False
        #Pas besoin d'un robot car on va déjà mettre en argument le robot quand on appellera le constructeur de la StrategieSeq
        self.strategies = strategies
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
    
    def start(self):
        """Démarre l'exécution de la stratégie en boucle."""
        self.actif = True
        self.compteur = 0
        self.ind = 0
        for strat in self.strategies:
            strat.start()  # Démarrer chaque stratégie de la séquence

#Pour tracer un carré, on peut maintenant faire : StrategieBoucle(StrategieSeq([StrategieAvance(distance, 1, robot), StrategieTourne(90, 30, robot)], robot), 4)
# Strategies pour le controller de sequences de commandes 

class StrategieSeq():
    def __init__(self, liste, robot):
        """Constructeur de la strategie séquentielles des actions
        :liste: liste des strats a execute sequentiellement
        :robot: obj associe
        """
        self.liste = liste
        self.ind = 0 # indice courant de la liste des seq
        self.robot = robot

    def mise_a_jour(self):
        """Met à jour la stratégie actuelle dans la liste
        Si la stratégie actuelle est terminée, passe à la suivante
        """
        if self.ind < len(self.liste):  #si on a tjrs pas fini d'executer toutes les stratégies de la liste
            self.liste[self.ind].mise_a_jour()
            if self.liste[self.ind].arret(): # si fini
                self.ind += 1 # passe a la suivante

    def arret(self):
        """Vérifie si toutes les stratégies de la liste ont été exécutées
        Si c'est le cas : retourne True
        """
        return self.ind >= len(self.liste)  #s'arrete lorsqu'on a executer toutes les stratégies de la liste

    def start(self):
        """Démarre la séquence de stratégies"""
        self.ind = 0  # Réinitialise l'index
        if self.liste:
            self.liste[self.ind].start()  # Démarre la première stratégie


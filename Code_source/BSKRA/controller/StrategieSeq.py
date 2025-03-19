from ..simulation import Robot

from threading import Thread # gere les actions du robot de maniere concurrente
# le controller recoit les actions: cerveau derriere les interactions utilisateur, permet
# communication efficace et fluide entre les donnees et l'interface 

# Strategies pour le controller de sequences de commandes 

class StrategieSeq():
    def __init__(self, liste, adapter):
        """Constructeur de la stratégie séquentielle des actions
        :liste: liste des stratégies à exécuter séquentiellement
        :adapter: objet associé
        """
        self.liste = liste
        self.ind = 0  # indice courant de la liste des séquences
        self.adapter = adapter
        self.actif = False

    def mise_a_jour(self):
        """Met à jour la stratégie actuelle dans la liste.
        Si la stratégie actuelle est terminée, passe à la suivante.
        """
        if not self.actif or self.ind >= len(self.liste):
            return  # Arrêter si non actif ou si toutes les stratégies sont terminées

        self.liste[self.ind].mise_a_jour()

        if self.liste[self.ind].arret():  # Si la stratégie actuelle est terminée
            self.ind += 1  # Passe à la suivante
            if self.ind < len(self.liste):
                self.liste[self.ind].start()  # Démarre la stratégie suivante
            else:
                self.actif = False  # Désactiver une fois toutes les stratégies terminées

    def arret(self):
        """Vérifie si toutes les stratégies de la liste ont été exécutées
        Si c'est le cas : retourne True
        """
        if self.ind >= len(self.liste):
            self.actif = False  # Désactiver une fois la séquence terminée
            return True
        return False


    def start(self):
        """Démarre la séquence de stratégies"""
        self.ind = 0  # Réinitialise l'index
        self.actif = True  # Active la stratégie
        if self.liste:
            self.liste[self.ind].start()  # Démarre la première stratégie


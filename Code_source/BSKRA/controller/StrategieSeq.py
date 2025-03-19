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
        self.ind = 0  # Indice courant de la liste des séquences
        self.adapter = adapter
        self.actif = False

    def mise_a_jour(self):
        if not self.actif or self.ind >= len(self.liste):
            return

        print(f"[DEBUG] StrategieSeq: Executing strategy {self.ind}")
        self.liste[self.ind].mise_a_jour()

        if self.liste[self.ind].arret():
            print(f"[DEBUG] StrategieSeq: Strategy {self.ind} completed")
            self.ind += 1
            if self.ind < len(self.liste):
                print(f"[DEBUG] StrategieSeq: Starting strategy {self.ind}")
                self.liste[self.ind].start()
            else:
                print(f"[DEBUG] StrategieSeq: All strategies completed")
                self.actif = False

    def arret(self):
        """Vérifie si toutes les stratégies de la liste ont été exécutées."""
        return self.ind >= len(self.liste)

    def start(self):
        """Démarre la séquence de stratégies."""
        self.ind = 0  # Réinitialise l'indice
        self.actif = True  # Active la stratégie
        if self.liste:
            self.liste[self.ind].start()  # Démarre la première stratégie


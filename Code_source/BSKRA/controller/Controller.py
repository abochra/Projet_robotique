import time
import math

from ..simulation import Environment, Obstacle, Horloge
from ..simulation import Robot, CapteurDistance

from threading import Thread # gere les actions du robot de maniere concurrente

# le controller recoit les actions: cerveau derriere les interactions utilisateur, permet
# communication efficace et fluide entre les donnees et l'interface 
# Le contrôleur ne doit pas effectuer de calculs complexes ni de logique métier détaillée.
#  Il doit plutôt déléguer ces responsabilités à d'autres classes.

# pas de robot c l'adapter qui ft le lien entre les 2

class Controller():
        # constructeur du controller
        # Gère l'implémentation active du robot
    def __init__(self, strats):
        """ Initialise le controller 
        :strats: liste de commandes que le controller va realiser
        """
        self.actif = True # etat actif et fonctionne
        self.strategie = strats
        self.comd_cour = 0 # commande courante que le controller est en train de realiser

    def update(self,dt):
        """ Parcours liste de commandes + exec une par une """

        if len(self.strategie) == 0:
            self.actif = False # plus rien a faire 
            return
            
        if self.stop():
            self.status = False
            return
            
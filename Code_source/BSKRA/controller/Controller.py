import time
import math

from ..simulation import Environment, Obstacle, Horloge
from ..simulation import Robot, CapteurDistance

# Import des strat
from .StrategieAvance import *
from .StrategieTourne import *
from .StrategieArretOb import *
from .StrategieSeq import *
from .StrategieBoucle import *
from .StrategieSuiviParcours import *
from .StrategieCondition import *

from threading import Thread # gere les actions du robot de maniere concurrente

# le controller recoit les actions: cerveau derriere les interactions utilisateur, permet
# communication efficace et fluide entre les donnees et l'interface 
# Le contrôleur ne doit pas effectuer de calculs complexes ni de logique métier détaillée.
#  Il doit plutôt déléguer ces responsabilités à d'autres classes.

# pas de robot c l'adapter qui ft le lien entre les 2

class Controller(Thread):
        # constructeur du controller
        # Gère l'implémentation active du robot
    def __init__(self, strats):
        """ Initialise le controller 
        :strats: liste de commandes que le controller va realiser
        """
        super().__init__() # herite de thread pour exec les strat en continu 
        self.actif = True # etat actif et fonctionne
        self.strategie = strats # liste strats
        self.comd_cour = 0 # indice commande courante que le controller est en train de realiser 

    def update(self):
        """ Parcourt liste de commandes + exec une par une """

        if not self.strategie or self.arret():  # Si aucune commande ou si c la fin des commandes
            self.actif = False
            return
        
        if self.comd_cour < len(self.strategie):
            print(f"Commande {self.comd_cour}: Actif = {self.strategie[self.comd_cour].actif}")
            if not self.strategie[self.comd_cour].actif:
                print(f"Démarrage de la stratégie {self.comd_cour}")
                self.strategie[self.comd_cour].start()


        if self.comd_cour < len(self.strategie):  # Vérifie pour éviter les erreurs d'index
            self.strategie[self.comd_cour].mise_a_jour()
            if not self.strategie[self.comd_cour].actif:
                self.strategie[self.comd_cour].arret()
                self.comd_cour += 1 
    
    def run(self):
        """  execute les commandes en boucle 
        """
        while self.actif:
            self.update()
            time.sleep(0.1) 

    def arret(self):
        """ Vérifie si toutes les stratégies sont terminées """
        return not self.strategie[self.comd_cour].actif and self.comd_cour >= len(self.strategie) 

    def ajout_commandes(self,cmd):
        """ Ajout d'une commande à la liste strategies"""
        self.strategie.append(cmd)

        
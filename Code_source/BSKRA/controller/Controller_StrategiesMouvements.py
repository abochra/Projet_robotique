import time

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

    def arret(self):
        """ Vérifie si toutes les stratégies sont terminées """
        if self.comd_cour >= len(self.strategie) : 
            self.actif = False 
            return True #est arrete
        else: 
            return False 

    def main(self):
        """ le main du controleur """
        if self.actif : 
            while not self.arret():
                if not self.strategie[self.comd_cour].arret():
                    self.strategie[self.comd_cour].mise_a_jour()
                else:
                    self.comd_cour += 1
                    self.strategie[self.comd_cour].adapter.set_vitesse(0, 0)
                    self.strategie[self.comd_cour].adapter.actif = False

    def ajout_commandes(self,cmd):
        """ Ajout d'une commande à la liste strategies"""
        self.strategie.append(cmd)

    def run(self): 
        """lance une strategie de la liste"""
        #mettre un while avec sleep sou un if ?? 
        if not self.strategie[self.comd_cour].adapter.actif : # si ul'adapter est deja run avec une strategie on ne peut pas run encore une fois 
            self.strategie[self.comd_cour].start()
            






    #enlever ? 
    def update(self):
        """ Parcourt liste de commandes + exec une par une """

        if not self.strategie or self.arret():  # Si aucune commande ou si c la fin des commandes
            self.actif = False
            return
        
        if self.comd_cour < len(self.strategie):
            print(f"commande {self.comd_cour}: actif = {self.strategie[self.comd_cour].actif}")
            if not self.strategie[self.comd_cour].actif:
                print(f"demarrage de la strategie {self.comd_cour}")
                self.strategie[self.comd_cour].start()


        if self.comd_cour < len(self.strategie):  # Vérifie pour éviter les erreurs d'index
            self.strategie[self.comd_cour].mise_a_jour()
            if not self.strategie[self.comd_cour].actif:
                self.strategie[self.comd_cour].arret()
                self.comd_cour += 1 
    
     


        

# Strategies pour le controller de gestion des taches + complexes 
class StrategieAvance():
    def __init__(self, distance, vitesse, adapter): # enlever la vitesse ? Constante ? 
        """Constructeur de la strategie pour avance
        Initialise la distance à parcourir, la vitesse des roues, et l'objet Robot 
        :distance: distance à parcourir
        :vitesse: des roues
        :robot: objet associé
        """
        #self.actif = False
        self.distance = distance
        self.d_parcouru = 0
        self.adapter = adapter

        self.d_arret = 45  # a enlever ?
        self.vitesse = vitesse

    def start(self):
        """Lance la stratégie."""
        self.adapter.robot.control = True # le robot est gere par le controleur pour faire les strategies 

        self.d_parcouru = 0
        self.adapter.set_vitesse(self.vitesse, self.vitesse)
        self.adapter.reinit()

    def mise_a_jour(self):
        """Met à jour la position du robot en avançant."""
        if not self.arret():
            self.adapter.set_vitesse(self.vitesse, self.vitesse)
            #print(f"distance {self.adapter.distance_parcourue } seuil {self.distance}")
            self.adapter.avancer()
            #self.adapter.maj_dist()
            if self.adapter.distance_parcourue >= self.distance or self.adapter.environment.detecter_approche_obstacle(self.adapter.robot,self.d_arret) :
                self.arret()


    def arret(self):
        """Vérifie si la distance parcourue a atteint la distance cible et arrête le robot."""
        print(f"distane {self.adapter.distance_parcourue } seuil {self.distance}")
        if self.adapter.distance_parcourue >= self.distance or self.adapter.environment.detecter_approche_obstacle(self.adapter.robot,self.d_arret):
            self.adapter.stop()
            self.adapter.reinit_dist()
            self.actif = False
            return True
        return False
    




class StrategieArretOb():
    def __init__(self, dist, vitesse, adapter):
        """Constructeur de la strategie pour s'arreter a un obstacle/mur
        Initialise la distance, la vitesse et le robot
        :dist: distance a parcourir au max
        :vitesse: vitesse des roues 
        :robot: objet associe
        """
        self.actif = False 
        self.dist = dist
        self.vitesse = vitesse
        self.adapter = adapter
        self.d_arret = 45  # distance du robot a l'obstacle a lql  le robot doit s'arrêter
           
    def mise_a_jour(self):
        """Mise a jour de la strategie pour que le robot avance 
        """
        self.adapter.set_vitesse(self.vitesse, self.vitesse)
        print(f"distane {self.adapter.distance_parcourue } seuil {self.dist}")
        self.adapter.avancer()
        if self.adapter.environment.detecter_approche_obstacle(self.adapter.robot,self.d_arret):
            self.arret()

    def arret(self):
        """Vérifie si la distance parcourue par le robot a atteint ou dépassé la distance 
        voulue ou bien
        si le capteur de distance du robot a détecté un obstacle à une distance inférieure à 3
        fois le rayon de la roue. 
        Si l'une de ces conditions : arrête le robot et retourne True
        """
        if self.adapter.environment.detecter_approche_obstacle(self.adapter.robot,self.d_arret):
            self.adapter.stop()
            self.adapter.reinit()
            self.actif = False
            return True
        return False


    def start(self): 
        """Démarre la stratégie en réinitialisant le robot et en activant la stratégie."""
        self.adapter.reinit()
        self.adapter.set_vitesse(self.vitesse, self.vitesse)  # Redémarrer le robot avec la vitesse donnée
        self.actif = True  # La stratégie est maintenant active

    

class StrategieTourne():
    def __init__(self, angle, dps, adapter):
        """Constructeur de la strategie pour tourner
        Initialise l'angle pr tourner, la vitesse angulaire,et l'objet Robot associé.
        :angle: angle en degre souhaite
        :dps: vitesse angulaire en degre par seconde (dps)
        :robot: objet associe
        """
        self.angle = angle
        self.dps = dps
        self.adapter = adapter
        self.adapter.angle_parcouru = 0 
        self.actif = False  # Ajout d'un indicateur d'activite


    def mise_a_jour(self):
        """Met à jour la vitesse des roues du robot pour qu'il tourne sur place
        et ajoute l'angle parcouru à chaque itération."""
        if self.actif:
            self.adapter.tourner(self.dps)
            #self.adapter.maj_angle()
            print(f"Angle parcouru : {self.adapter.angle_parcouru}, Angle cible : {self.angle}")
            if abs(self.adapter.angle_parcouru) >= abs(self.angle):
                self.arret()



    def arret(self):
        """Vérifie si l'angle parcouru par le robot a atteint ou dépassé l'angle voulu.
        Si c'est le cas, arrête le robot et retourne True."""
        if abs(self.adapter.angle_parcouru) >= abs(self.angle):
            self.adapter.stop()
            self.adapter.robot.orientation += self.adapter.angle_parcouru
            self.adapter.reinit_angle()
            self.actif = False
            return True
        return False
    
    def start(self):
        """Démarre la stratégie."""
        print(f"Démarrage de la stratégie de rotation de {self.angle}.")
        self.adapter.reinit_angle()
        self.actif = True



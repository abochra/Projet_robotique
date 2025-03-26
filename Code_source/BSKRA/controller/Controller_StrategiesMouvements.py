#from threading import Thread # gere les actions du robot de maniere concurrente

# le controller recoit les actions: cerveau derriere les interactions utilisateur, permet
# communication efficace et fluide entre les donnees et l'interface 
# Le contrôleur ne doit pas effectuer de calculs complexes ni de logique métier détaillée.
#  Il doit plutôt déléguer ces responsabilités à d'autres classes.

# pas de robot c l'adapter qui ft le lien entre les 2
import time
class Controller():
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

    def update(self):
        """ le main du controleur """
        if self.actif : 
            while not self.arret():
                if not self.strategie[self.comd_cour].arret():
                    self.strategie[self.comd_cour].mise_a_jour()
                    #current_strategy = self.strategie[self.comd_cour]
                    # if current_strategy.mise_a_jour():  # Si la stratégie est terminée
                    #     self.comd_cour += 1  # Passe à la stratégie suivante
                else:
                    self.comd_cour += 1
                    if self.comd_cour < len(self.strategie):
                        self.strategie[self.comd_cour].adapter.set_vitesse(0, 0)
                        self.strategie[self.comd_cour].adapter.actif = False

    def ajout_commandes(self,cmd):
        """ Ajout d'une commande à la liste strategies"""
        self.strategie.append(cmd)
        
       

# Strategies pour le controller de gestion des taches + complexes 
class StrategieAvance():
    def __init__(self, adapter, distance, vitesse, d_arret = 45): # enlever la vitesse ? Constante ? 
        """Constructeur de la strategie pour avance
        Initialise la distance à parcourir, la vitesse des roues, et l'objet Robot 
        :distance: distance à parcourir
        :vitesse: des roues
        :robot: objet associé
        """
        self.actif = False
        self.distance = distance
        self.d_parcouru = 0
        self.adapter = adapter
        self.vitesse = vitesse
        self.d_arret = d_arret


    def start(self):
        """Lance la stratégie."""
        self.adapter.robot.control = True # le robot est gere par le controleur pour faire les strategies 

        self.d_parcouru = 0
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
        if self.adapter.distance_parcourue >= self.distance or self.adapter.environment.detecter_approche_obstacle(self.adapter.robot, self.d_arret):
            self.adapter.stop()
            self.adapter.reinit_dist()
            self.adapter.robot.control = False
            return True
        return False
    


class StrategieArretOb():
    def __init__(self, adapter, d_arret = 45, distob = 0):
        """Constructeur de la strategie pour s'arreter a un obstacle/mur
        Initialise la distance, la vitesse et le robot
        :distob: distance a avoir entre le robot et l'obstacle 
        :vitesse: vitesse des roues 
        :robot: objet associe
        """
        #self.actif = False 
        self.distob = distob # au debut grand espace entre les deux et a mesur qu'on avance diminue et il faut qu'il soit inf ou eg a d_arret
    
        self.adapter = adapter
        self.d_arret = d_arret  # distance du robot a l'obstacle a lql  le robot doit s'arrêter
           
    def start(self): 
        """Démarre la stratégie en réinitialisant le robot et en activant la stratégie."""
        self.adapter.robot.control = True # le robot est gere par le controleur pour faire les strategies
        self.distob = self.adapter.environment.detecter_approche_obstacle(self.adapter.robot, self.d_arret) #important
        self.adapter.reinit()
        #self.actif = True  # La stratégie est maintenant active

    def mise_a_jour(self):
        """Mise a jour de la strategie pour que le robot avance 
        """
        if not self.arret(): 
            self.distob = self.adapter.environment.detecter_approche_obstacle(self.adapter.robot,self.d_arret)
        else : 
            self.adapter.set_vitesse(0,0)

    def arret(self):
        """Vérifie si la distance parcourue par le robot a atteint ou dépassé la distance 
        voulue ou bien
        si le capteur de distance du robot a détecté un obstacle à une distance inférieure à 3
        fois le rayon de la roue. 
        Si l'une de ces conditions : arrête le robot et retourne True
        """
        if self.distob <= self.d_arret:
            self.adapter.stop()
            self.adapter.reinit()
            #self.actif = False
            self.adapter.robot.control = False 
            return True
        return False



class StrategieTourne():
    def __init__(self, adapter, angle, v_angD=12, v_angG=10, precision=2):
        """
        Constructeur de la stratégie pour tourner.
        Initialise l'angle à tourner, la vitesse angulaire, et l'objet associé.
        :angle: angle en degrés souhaité
        :adapter: objet associé
        :v_angD: vitesse angulaire de la roue droite
        :v_angG: vitesse angulaire de la roue gauche
        :precision: nombre de décimales pour arrondir l'angle parcouru
        """
        self.angle = angle
        self.adapter = adapter
        self.v_angD = v_angD
        self.v_angG = v_angG
        self.precision = precision  # Précision pour l'arrondi
        self.actif = False  # Indicateur pour savoir si la stratégie est active

    def start(self):
        """Démarre la stratégie."""
        print(f"Démarrage de la stratégie de rotation de {self.angle}°.")
        self.adapter.robot.control = True
        self.adapter.reinit()  # Réinitialise les compteurs de l'adapter
        self.adapter.set_vitesse(self.v_angD, -self.v_angG)  # Configure les roues pour tourner sur place
        self.actif = True  # Active la stratégie

    def mise_a_jour(self):
        """
        Met à jour la vitesse des roues du robot pour qu'il tourne sur place
        et ajoute l'angle parcouru à chaque itération.
        """
        if not self.actif:  # Si la stratégie n'est pas active, ne rien faire
            return

        self.adapter.get_angle_parcouru()  # Met à jour l'angle parcouru
        print(f"Angle parcouru : {self.adapter.angle_parcouru}, Angle cible : {self.angle}")
        if self.arret():  # Vérifie si l'angle cible est atteint
            self.adapter.set_vitesse(0, 0)  # Arrête les roues
            self.adapter.robot.control = False
            self.adapter.stop()
            self.actif = False  # Désactive la stratégie

    def arret(self):
        """
        Vérifie si l'angle parcouru par le robot a atteint ou dépassé l'angle voulu.
        Si c'est le cas, retourne True.
        """
        # Arrondir l'angle parcouru et l'angle cible à la précision définie
        angle_parcouru_arrondi = round(self.adapter.angle_parcouru, self.precision)
        angle_cible_arrondi = round(self.angle, self.precision)

        if abs(angle_parcouru_arrondi) >= abs(angle_cible_arrondi):
            self.adapter.robot.orientation += angle_parcouru_arrondi  # Met à jour l'orientation du robot
            self.adapter.reinit_angle()  # Réinitialise l'angle parcouru
            print(f"Arrêt : Angle atteint avec précision ({self.precision} décimales).")
            return True
        return False





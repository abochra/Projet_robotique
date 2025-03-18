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
    
    def run(self):
        """  execute les commandes en boucle 
        """
        while self.actif:
            self.update()
            time.sleep(0.1) 

    def arret(self):
        """ Vérifie si toutes les stratégies sont terminées """
        return self.comd_cour >= len(self.strategie) 

    def ajout_commandes(self,cmd):
        """ Ajout d'une commande à la liste strategies"""
        self.strategie.append(cmd)

        

# Strategies pour le controller de gestion des taches + complexes 
class StrategieAvance():
    def __init__(self, distance, vitesse,robot,environnement):
        """Constructeur de la strategie pour avance
        Initialise la distance à parcourir, la vitesse des roues, et l'objet Robot 
        :distance: distance à parcourir
        :vitesse: des roues
        :robot: objet associé
        """
        self.actif = False
        self.distance = distance
        self.d_arret = 30
        self.vitesse = vitesse
        self.robot = robot
        self.environnement = environnement

    def mise_a_jour(self):
        """Met à jour la position du robot en avançant."""
        if self.actif:
            self.robot.set_vitesse_roues(self.vitesse, self.vitesse)
            (vitesseLin,_) = self.robot.calculer_vitesse()
            self.robot.distance_parcourue += vitesseLin * 0.1
            print(f"distane {self.robot.distance_parcourue } seuil {self.distance}")
            self.robot.aller_en_avant()
            if self.robot.distance_parcourue >= self.distance or self.environnement.detecter_approche_obstacle(self.robot,self.d_arret) :
                self.arret()


    def arret(self):
        """Vérifie si la distance parcourue a atteint la distance cible et arrête le robot."""
        print(f"distane {self.robot.distance_parcourue } seuil {self.distance}")
        if self.robot.distance_parcourue >= self.distance or self.environnement.detecter_approche_obstacle(self.robot,self.d_arret):
            self.robot.set_vitesse_roues(0, 0)
            self.robot.distance_parcourue = 0
            self.actif = False
            return True
        return False
    
    def start(self):
        """Lance la stratégie."""
        self.robot.distance_parcourue = 0
        self.robot.angle_parcouru = 0
        self.robot.set_vitesse_roues(self.vitesse, self.vitesse)
        self.actif = True



class StrategieArretOb():
    def __init__(self, dist, vitesse, robot,environnement):
        """Constructeur de la strategie pour s'arreter a un obstacle/mur
        Initialise la distance, la vitesse et le robot
        :dist: distance a parcourir au max
        :vitesse: vitesse des roues 
        :robot: objet associe
        """
        self.actif = False ##
        self.dist = dist
        self.vitesse = vitesse
        self.robot = robot
        self.environnement = environnement
        self.robot.set_vitesse_roues(self.vitesse, self.vitesse)
        self.d_arret = 30  # distance du robot a l'obstacle a lql  le robot doit s'arrêter
           
    def mise_a_jour(self):
        """Mise a jour de la strategie pour que le robot avance 
        """
        self.robot.set_vitesse_roues(self.vitesse, self.vitesse)
        (vitesseLin,_) = self.robot.calculer_vitesse()
        self.robot.distance_parcourue += vitesseLin * 0.1
        print(f"distane {self.robot.distance_parcourue } seuil {self.dist}")
        self.robot.aller_en_avant()
        if self.environnement.detecter_approche_obstacle(self.robot,self.d_arret):
            self.arret()

    def arret(self):
        """Vérifie si la distance parcourue par le robot a atteint ou dépassé la distance 
        voulue ou bien
        si le capteur de distance du robot a détecté un obstacle à une distance inférieure à 3
        fois le rayon de la roue. 
        Si l'une de ces conditions : arrête le robot et retourne True
        """
        if self.environnement.detecter_approche_obstacle(self.robot,self.d_arret):
            self.robot.distance_parcourue = 0
            self.robot.angle_parcouru = 0
            self.robot.set_vitesse_roues(0, 0)
            self.actif = False
            return True
        return False


    def start(self): 
        """Démarre la stratégie en réinitialisant le robot et en activant la stratégie."""
        self.robot.distance_parcourue = 0
        self.robot.angle_parcouru = 0
        self.robot.set_vitesse_roues(self.vitesse, self.vitesse)  # Redémarrer le robot avec la vitesse donnée
        self.actif = True  # La stratégie est maintenant active

    

class StrategieTourne():
    def __init__(self, angle, dps, robot):
        """Constructeur de la strategie pour tourner
        Initialise l'angle pr tourner, la vitesse angulaire,et l'objet Robot associé.
        :angle: angle en degre souhaite
        :dps: vitesse angulaire en degre par seconde (dps)
        :robot: objet associe
        """
        self.angle = angle
        self.dps = dps
        self.robot = robot
        self.robot.angle_parcouru = 0 
        self.actif = False  # Ajout d'un indicateur d'activite


    def mise_a_jour(self):
        """Met à jour la vitesse des roues du robot pour qu'il tourne sur place
        et ajoute l'angle parcouru à chaque itération."""
        if self.actif:
            if (self.angle >= 0):
                self.robot.set_vitesse_roues(-self.dps, self.dps) #tourner en sens direct 
            else:
                self.robot.set_vitesse_roues(self.dps, -self.dps) #tourner en sens inverse
            (_,vitesseAng) = self.robot.calculer_vitesse()
            self.robot.angle_parcouru += vitesseAng * 0.1
            print(f"Angle parcouru : {self.robot.angle_parcouru}, Angle cible : {self.angle}, Vitesse angulaire : {vitesseAng}")
            if abs(self.robot.angle_parcouru) >= abs(self.angle):
                self.arret()



    def arret(self):
        """Vérifie si l'angle parcouru par le robot a atteint ou dépassé l'angle voulu.
        Si c'est le cas, arrête le robot et retourne True."""
        if abs(self.robot.angle_parcouru) >= abs(self.angle):
            self.robot.set_vitesse_roues(0, 0)
            self.robot.orientation += self.robot.angle_parcouru
            self.robot.angle_parcouru = 0
            self.actif = False
            return True
        return False
    
    def start(self):
        """Démarre la stratégie."""
        print(f"Démarrage de la stratégie de rotation de {self.angle}.")
        self.robot.angle_parcouru = 0
        self.actif = True



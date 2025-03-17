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
        """
        Constructeur de la stratégie pour tourner.
        :param angle: Angle en degrés à tourner (valeur absolue souhaitée)
        :param dps: Vitesse angulaire en degrés par seconde.
        :param robot: Instance du robot associé.
        """
        self.angle = abs(angle)
        self.dps = abs(dps)
        self.robot = robot
        self.actif = False

    def mise_a_jour(self):
        """
        Met à jour la vitesse des roues pour faire tourner le robot et incrémente l'angle parcouru.
        Supposé être appelé toutes les 0.1 secondes.
        """
        if self.actif:
            # Appliquer une rotation sur place : roue gauche à dps, roue droite à -dps.
            self.robot.set_vitesse_roues(self.dps, -self.dps)
            # Estimer l'incrément de l'angle parcouru : 
            # delta_angle = dps * delta_t (avec delta_t = 0.1 s)
            delta_angle = self.dps * 0.1
            self.robot.angle_parcouru += delta_angle
            print(f"Angle parcouru : {self.robot.angle_parcouru}° (cible : {self.angle}°)")
            # Vérifier si l'angle souhaité est atteint.
            if self.robot.angle_parcouru >= self.angle:
                self.arret()

    def arret(self):
        """
        Arrête la rotation et réinitialise l'angle parcouru.
        """
        self.robot.set_vitesse_roues(0, 0)
        self.robot.angle_parcouru = 0
        self.actif = False
        print("Rotation terminée.")
        return True

    def start(self):
        """
        Démarre la stratégie de rotation.
        """
        print(f"Démarrage de la stratégie de rotation de {self.angle}°.")
        self.robot.angle_parcouru = 0
        self.actif = True


class StrategieTraceCarre():
    """
    Stratégie composite pour faire tracer un carré au robot.
    
    Le robot effectue 4 phases d’avancée puis de rotation :
      - Avance d'une distance donnée avec une certaine vitesse.
      - Rotation de 90°.
      
    La séquence se répète 4 fois et s'interrompt si un obstacle est rencontré.
    """
    def __init__(self, distance, vitesse, robot, environnement, dps_rotation=10):
        """
        Constructeur de la stratégie trace carré.
        
        :param distance: distance à parcourir pour chaque côté du carré.
        :param vitesse: vitesse linéaire pour avancer.
        :param robot: instance du robot.
        :param environnement: instance de l'environnement (nécessaire pour détecter les obstacles).
        :param dps_rotation: vitesse angulaire pour tourner (degrés par seconde).
        """
        self.robot = robot
        self.environnement = environnement
        self.distance = distance
        self.vitesse = vitesse
        self.dps_rotation = dps_rotation
        self.actif = False
        self.index = 0
        self.sequence = []
        # Création de la séquence : répéter 4 fois (avancer, tourner)
        for _ in range(4):
            # Avancer : on utilise la stratégie existante avec contrôle d'obstacle
            self.sequence.append(StrategieAvance(distance, vitesse, robot, environnement))
            # Tourner : rotation de 90°
            self.sequence.append(StrategieTourne(90, dps_rotation, robot))
            
    def start(self):
        """
        Démarre la stratégie trace carré.
        """
        self.index = 0
        if self.sequence:
            self.sequence[0].start()
        self.actif = True
        print("Stratégie TraceCarré démarrée.")
        
    def mise_a_jour(self):
        """
        Met à jour la stratégie composite en déléguant à la sous-stratégie courante.
        Une fois la sous-stratégie terminée, passe à la suivante.
        """
        if not self.actif:
            return
        
        if self.index < len(self.sequence):
            current = self.sequence[self.index]
            current.mise_a_jour()
            if not current.actif:  # Si la sous-stratégie est terminée
                self.index += 1
                if self.index < len(self.sequence):
                    self.sequence[self.index].start()
                else:
                    self.actif = False
                    print("Stratégie TraceCarré terminée.")
        else:
            self.actif = False

    def arret(self):
        """
        Arrête la stratégie en arrêtant la sous-stratégie courante.
        """
        if self.index < len(self.sequence):
            self.sequence[self.index].arret()
        self.actif = False
        print("Stratégie TraceCarré arrêtée.")



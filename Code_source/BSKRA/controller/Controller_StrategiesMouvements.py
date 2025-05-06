#from threading import Thread # gere les actions du robot de maniere concurrente

# le controller recoit les actions: cerveau derriere les interactions utilisateur, permet
# communication efficace et fluide entre les donnees et l'interface 
# Le contrôleur ne doit pas effectuer de calculs complexes ni de logique métier détaillée.
#  Il doit plutôt déléguer ces responsabilités à d'autres classes.

# pas de robot c l'adapter qui ft le lien entre les 2
import numpy as np               
import cv2         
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
        if self.strategie:  # Démarrer la première stratégie
            self.strategie[0].start()

    def arret(self):
        """ Vérifie si toutes les stratégies sont terminées """
        if self.comd_cour >= len(self.strategie) : 
            self.actif = False 
            return True #est arrete
        else: 
            return False 

    def update(self):
        """Le main du contrôleur."""
        if self.actif:
            if not self.arret():
                current_strategy = self.strategie[self.comd_cour]
                if not current_strategy.arret():  # Si la stratégie actuelle n'est pas terminée
                    current_strategy.mise_a_jour()  # Met à jour la stratégie
                else:
                    self.comd_cour += 1  # Passe à la stratégie suivante
                    if self.comd_cour < len(self.strategie):  # Si une stratégie suivante existe
                        self.strategie[self.comd_cour].start()  # Démarre la stratégie suivante

    def ajout_commandes(self,cmd):
        """ Ajout d'une commande à la liste strategies"""
        self.strategie.append(cmd)
        
       

# Strategies pour le controller de gestion des taches + complexes 
class StrategieAvance():
    def __init__(self, adapter, distance, vitesse, d_arret = 200): # enlever la vitesse ? Constante ? 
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
        self.d_parcouru = 0
        self.adapter.set_vitesse(self.vitesse, self.vitesse)  # Définit la vitesse des roues
        self.adapter.reinit_dist()

    def mise_a_jour(self):
        """Met à jour la position du robot en avançant."""
        if not self.arret():  # Vérifie si la stratégie doit continuer
            self.d_parcouru+=self.adapter.get_distance_parcourue() # Fait avancer le robot
            print(f"Distance parcouru : {self.d_parcouru}, Distance cible : {self.distance}")
        else:
            print("JE SUIS LA BOCHRA")
            self.adapter.set_vitesse(0, 0)  # Arrête le robot si la stratégie est terminée

    def arret(self):
        """Vérifie si la distance parcourue a atteint la distance cible ou si un obstacle est détecté."""
        if self.d_parcouru >= self.distance or \
           self.adapter.get_dist_obstacle() < self.d_arret:
            self.adapter.stop()  # Arrête le robot
            return True
        return False
    
class StrategieTourne():
    def __init__(self, adapter, angle, v_ang=100, precision=2):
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
        self.v_ang = v_ang
        self.a_parcouru = 0
        self.precision = precision  # Précision pour l'arrondi
        self.actif = False  # Indicateur pour savoir si la stratégie est active

    def start(self):
        """Démarre la stratégie."""
        print(f"Démarrage de la stratégie de rotation de {self.angle}°.")
        self.adapter.reinit_angle()  # Réinitialise les compteurs de l'adapter
        if self.angle >= 0:
            self.adapter.set_vitesse(self.v_ang, -self.v_ang)
        else:
            self.adapter.set_vitesse(-self.v_ang, self.v_ang)
        self.actif = True  # Active la stratégie

    def mise_a_jour(self):
        """
        Met à jour la vitesse des roues du robot pour qu'il tourne sur place
        et ajoute l'angle parcouru à chaque itération.
        """
        if not self.actif:  # Si la stratégie n'est pas active, ne rien faire
            return
        if not self.arret():
            self.a_parcouru += self.adapter.get_angle_parcouru()  # Met à jour l'angle parcouru
            print(f"Angle parcouru : {self.a_parcouru}, Angle cible : {self.angle}")
        else:  # Vérifie si l'angle cible est atteint
            print("JE SUIS LA KENZI")
            self.adapter.set_vitesse(0, 0)  # Arrête les roues
            self.adapter.stop()
            self.adapter.reinit_angle()  # réinitialise pour la prochaine stratégie
            self.actif = False  # Désactive la stratégie

    def arret(self):
        """
        Vérifie si l'angle parcouru par le robot a atteint ou dépassé l'angle voulu.
        Si c'est le cas, retourne True.
        """
        # Arrondir l'angle parcouru et l'angle cible à la précision définie
        angle_parcouru_arrondi = round(self.a_parcouru, self.precision)
        angle_cible_arrondi = round(self.angle, self.precision)

        if abs(angle_parcouru_arrondi) >= abs(angle_cible_arrondi):
            print(f"Arrêt : Angle atteint avec précision ({self.precision} décimales).")
            self.adapter.stop()
            return True
        return False

#class StrategieSuivreBalise():
    
def limiteCouleur(couleur):
    """ Donne les nuances max et min de la couleur en paramètre """
    if "bleu" == couleur: 
        limiteMin = np.array([100,84,46])
        limiteMax = np.array([110,255,255])
    elif "rouge" == couleur:
        limiteMin = np.array([0,150,100])
        limiteMax = np.array([10,255,255])
    elif "vert" == couleur:
        limiteMin = np.array([59,57,57])
        limiteMax = np.array([70,255,255])
    elif "jaune" == couleur:
        limiteMin = np.array([20,128,93])
        limiteMax = np.array([39,255,255])

    return limiteMin, limiteMax

def contientBalise(image):
    """Détecte la balise en fonction des 4 couleurs. Retourne une estimation de son décalage ou de son côté."""
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    x, y = 0, 0
    nb_detectees = 0
    couleurs_detectees = []

    for couleur in ["rouge", "bleu", "vert", "jaune"]:
        min, max = limiteCouleur(couleur)
        mask = cv2.inRange(hsv, min, max)
        moments = cv2.moments(mask)

        if moments["m00"] != 0:
            cX = int(moments["m10"] / moments["m00"])
            cY = int(moments["m01"] / moments["m00"])
            x += cX
            y += cY
            nb_detectees += 1
            couleurs_detectees.append(couleur)

    if nb_detectees <= 1:
        return (False, 0)

    if nb_detectees == 4:
        x = int(x / 4)
        return (True, x - image.shape[1] / 2)

    # Cas partiel : on interprète
    if "rouge" in couleurs_detectees or "jaune" in couleurs_detectees:
        return (True, "gauche")

    if "bleu" in couleurs_detectees or "vert" in couleurs_detectees:
        return (True, "droite")

    return (False, 0)

    
class StrategieContourneObstacle():
    def __init__(self, adapter, distance, vitesse, d_arret = 200, nb_tour=3):
        self.adapter = adapter
        self.distance = distance
        self.vitesse = vitesse
        self.d_arret = d_arret
        self.nb_tour=nb_tour
        self.d_parcouru = 0
        self.actif = False

        self.en_contournement = False
        self.controller_contournement = None

    def start(self):
        self.adapter.reinit_dist()
        self.d_parcouru = 0
        self.actif = True

    def mise_a_jour(self):
        # Si on est en train de contourner un obstacle
        if self.en_contournement:
            if self.controller_contournement and self.controller_contournement.actif:
                self.controller_contournement.update()
                time.sleep(0.1)
                return
            else:
                # Fin du contournement, on repasse en mode normal
                self.en_contournement = False
                self.controller_contournement = None

        # Si un obstacle est détecté devant
        if self.nb_tour>0:
            if self.adapter.get_dist_obstacle() < self.d_arret:
                print("Obstacle détecté ! Démarrage du contournement.")
                self.adapter.set_vitesse(0, 0)

                listeStrat = [
                    StrategieTourne(self.adapter, angle=45, v_ang=100),
                    StrategieAvance(self.adapter, 200, self.vitesse),
                    #StrategieContourneObstacle(self.adapter, 100, self.vitesse),
                    StrategieTourne(self.adapter, -45)
                ]
                self.controller_contournement = Controller(listeStrat)
                self.en_contournement = True
                self.nb_tour-=1
                return

        # Si la stratégie n’est pas terminée : avancer
        if not self.arret():
            self.adapter.set_vitesse(self.vitesse, self.vitesse)
            self.d_parcouru += self.adapter.get_distance_parcourue()
            print(f"Distance parcouru (contourne) : {self.d_parcouru}, Distance cible : {self.distance}")

        else:
            self.adapter.set_vitesse(0, 0)

    def arret(self):
        if self.d_parcouru >= self.distance or self.nb_tour==0:
            self.adapter.stop()
            self.actif = False
            return True
        return False

    

class StrategieMurPlusProche():
    def __init__(self, adapter, d_arret=45):
        """Constructeur de la stratégie pour s'arrêter à un mur ou obstacle le plus proche.
        :adapter: objet associé
        :d_arret: distance à laquelle le robot doit s'arrêter par rapport au mur
        """
        self.adapter = adapter
        self.d_arret = d_arret  # Distance d'arrêt
        self.actif = False  # Indicateur pour savoir si la stratégie est active
        self.distances = []  # Liste pour stocker les distances mesurées
        self.angle_optimal = None  # Angle vers l'obstacle le plus proche
        self.tour_complet = False  # Indique si le tour complet est terminé

    def start(self):
        """Démarre la stratégie."""
        self.adapter.reinit()  # Réinitialise les compteurs de distance
        self.distances = []  # Réinitialise les distances mesurées
        self.tour_complet = False  # Réinitialise l'état du tour complet
        self.actif = True  # Active la stratégie
        # Démarre un tour complet sur lui-même
        self.tourner = StrategieTourne(self.adapter, 360)
        self.tourner.start()

    def mise_a_jour(self):
        """Met à jour la stratégie."""
        if not self.actif:
            return

        if not self.tour_complet:
            # Pendant le tour complet, mesure les distances
            self.tourner.mise_a_jour()
            self.detecter_distance()  # Mesure la distance actuelle et l'angle
            if self.tourner.arret():
                self.tour_complet = True
                if not self.distances:
                    print("Aucune distance détectée pendant le tour complet.")
                    self.actif = False
                    return
                self.angle_optimal = self.calculer_angle_optimal()
                print(f"Angle optimal trouvé : {self.angle_optimal-19}°")
                # Tourne vers l'angle optimal
                self.retourner = StrategieTourne(self.adapter, self.angle_optimal-19)
                self.retourner.start()
        elif self.angle_optimal is not None:
            # Retourne vers l'angle optimal
            self.retourner.mise_a_jour()
            if self.retourner.arret():
                # Avance vers l'obstacle le plus proche
                distance_min = min(self.distances, key=lambda x: x[0])[0]
                print(f"Distance minimale : {distance_min} cm")
                self.avancer = StrategieAvance(self.adapter, distance_min, 10)
                self.avancer.start()
                self.angle_optimal = None
        else:
            # Avance vers l'obstacle
            self.avancer.mise_a_jour()
            if self.avancer.arret():
                self.adapter.set_vitesse(0, 0)
                self.actif = False  # Désactive la stratégie

    def calculer_angle_optimal(self):
        """Calcule l'angle vers l'obstacle le plus proche."""
        if not self.distances:
            return 0
        _, angle = min(self.distances, key=lambda x: x[0])  # Trouve la distance minimale
        return angle

    def detecter_distance(self):
        """Mesure la distance actuelle et l'angle."""
        distance = self.adapter.robot.capteur.detecter_obstacle(
            self.adapter.environment, max_distance=200, step=5
        )[2]  # On récupère uniquement la distance détectée
        angle = self.adapter.robot.orientation % 360  # Angle actuel du robot
        if distance is not None:
            self.distances.append((distance, angle))

    def arret(self):
        """Vérifie si la stratégie est terminée."""
        return not self.actif
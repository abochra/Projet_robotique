#from threading import Thread # gere les actions du robot de maniere concurrente

# le controller recoit les actions: cerveau derriere les interactions utilisateur, permet
# communication efficace et fluide entre les donnees et l'interface 
# Le contrôleur ne doit pas effectuer de calculs complexes ni de logique métier détaillée.
#  Il doit plutôt déléguer ces responsabilités à d'autres classes.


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
        

    def arret(self):
        """ Vérifie si toutes les stratégies sont terminées """
        if self.comd_cour >= len(self.strategie) : 
            self.actif = False
            self.comd_cour=0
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
    def lancer_strat(self):
        if self.strategie and self.comd_cour == 0:  # Démarrer la première stratégie
            self.strategie[0].start()
        while self.actif:
            print("Mise à jour...")
            # print("Distance actuelle :", adapter.get_distance_parcourue())
            # print("Angle actuel :", adapter.get_angle_parcouru())
            # print("Vitesse actuelle :", strategie1.vitesse)
            self.update()
            time.sleep(0.1)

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
        self.adapter.reset()

    def mise_a_jour(self):
        """Met à jour la position du robot en avançant."""
        if not self.arret():  # Vérifie si la stratégie doit continuer
            test=self.adapter.get_distance_parcourue()
            self.d_parcouru+=test # Fait avancer le robot
            print(f"Distance parcourue mtn : {test},Distance total : {self.d_parcouru}, Distance cible : {self.distance}")

    def arret(self):
        """Vérifie si la distance parcourue a atteint la distance cible ou si un obstacle est détecté."""
        if self.d_parcouru >= self.distance or \
           self.adapter.get_dist_obstacle() < self.d_arret:
            self.adapter.stop()  # Arrête le robot
            self.adapter.reset()
            return True
        return False
    
class StrategieTourne():
    def __init__(self, adapter, angle, v_ang=25, precision=2):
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
        self.adapter.reset()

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
            self.adapter.reset()
            return True
        return False

class StrategieSuivreBalise():
    def __init__(self, adapter, vitesse=65, seuil_decale=125,test=50):
        """Stratégie permettant au robot de suivre une balise colorée.
        :param adapter: l'adaptateur simulé
        :param vitesse: vitesse moyenne des roues
        :param seuil_decale: seuil de tolérance du décalage gauche/droite
        """
        self.adapter = adapter
        self.vitesse = vitesse
        self.seuil_decale = seuil_decale
        self.nb_false = 0
        self.balise_vue = False
        self.ecart = 0
        self.actif = False
        self.test=test
        self.image=None
        self.roueG= vitesse
        self.roueD= vitesse
        
    def start(self):
        """Initialise la stratégie"""
        self.nb_false = 0
        self.image=self.adapter.get_image()
        print(f"KENZI BOCH SHY: {self.image}")
        self.balise_vue, self.ecart = contientBalise(self.image)
        self.actif = True
        print("strat commence")

    def mise_a_jour(self):
        """Met à jour les commandes du robot pour suivre la balise"""
        if not self.arret():
            self.image=self.adapter.get_image()
            self.balise_vue, self.ecart = contientBalise(self.image)
            print(f"Balise vue: {self.balise_vue}, écart: {self.ecart}")

            if self.balise_vue:
                if abs(self.ecart) < self.seuil_decale:
                    # Avancer tout droit
                    self.roueG=self.vitesse
                    self.roueD=self.vitesse
                    print("AAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAAA")
                    self.adapter.set_vitesse(self.roueG, self.roueD)
                elif self.ecart > 0 or self.ecart == 204203:
                    # Balise à droite tourner légèrement à droite
                    print("DROITEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEEE")
                    self.roueG=self.vitesse
                    self.roueD=self.roueD -5
                    self.adapter.set_vitesse(self.roueG , self.roueD)
                elif self.ecart < 0 or self.ecart == -302402:
                    # Balise à droite tourner légèrement à droite
                    print("GGGGGGGGGGGGGGGGGGGGGGGGGGGAUCHE")
                    self.roueG=self.roueG - 5
                    self.roueD=self.vitesse
                    self.adapter.set_vitesse(self.roueG, self.roueD)

                self.nb_false = 0  # On reset le compteur
            else:
                # Si pas de balise, on s'arrete
                self.nb_false += 1
                print(self.nb_false)
                print("+1")
                self.adapter.stop()

    def arret(self):
        """Détermine si la stratégie doit s'arrêter (trop d'échecs de détection)"""
        if self.nb_false > self.test:
            self.adapter.stop()
            self.actif = False
            print("Balise perdue, arrêt de la stratégie.")
            return True
        return False

    
def limiteCouleur(couleur):
    """ Donne les nuances max et min de la couleur en paramètre (HSV OpenCV) """
    if couleur == "bleu":
        limiteMin = np.array([100, 150, 50])
        limiteMax = np.array([140, 255, 255])
    elif couleur == "rouge":
        limiteMin = np.array([0, 120, 70])
        limiteMax = np.array([10, 255, 255])
        # Pour le rouge, il faut aussi gérer la plage [170, 120, 70] à [180, 255, 255] dans le code appelant
    elif couleur == "vert":
        limiteMin = np.array([40, 70, 70])
        limiteMax = np.array([80, 255, 255])
    elif couleur == "jaune":
        limiteMin = np.array([20, 100, 100])
        limiteMax = np.array([30, 255, 255])
    else:
        limiteMin = np.array([0, 0, 0])
        limiteMax = np.array([0, 0, 0])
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
        return (True, x - image.shape[0] / 2)

    # Cas partiel : on interprète
    if "rouge" in couleurs_detectees and "jaune" in couleurs_detectees:
        return (True, -302402)

    if "bleu" in couleurs_detectees and "vert" in couleurs_detectees:
        return (True, 204203)

    return (False, 0)

def StrategieCarre(adapter,distance=20,vitesse=70):
    strategie1 = StrategieAvance(adapter, distance, vitesse)  # avancer de 200 mm
    strategie2 = StrategieTourne(adapter, angle=90, v_ang=25)
    strategie3 = StrategieAvance(adapter, distance, vitesse)  # avancer de 200 mm
    strategie4 = StrategieTourne(adapter, angle=90, v_ang=25)
    strategie5 = StrategieAvance(adapter, distance, vitesse)  # avancer de 200 mm
    strategie6 = StrategieTourne(adapter, angle=90, v_ang=25)
    strategie7 = StrategieAvance(adapter, distance, vitesse)  # avancer de 200 mm
    strategie8 = StrategieTourne(adapter, angle=90, v_ang=25) 
    strat= StrategieSeq([strategie1,strategie2,strategie3,strategie4,strategie5,strategie6,strategie7,strategie8])
    return strat

class StrategieTourneOBS():
    def __init__(self, adapter, distance=500, vitesse=50, d_arret=500, v_ang=25):
        self.adapter = adapter
        self.distance = distance
        self.vitesse = vitesse
        self.v_ang = v_ang
        self.d_arret = d_arret
        self.d_parcouru = 0
        self.actif = False
        self.seq = None
        self.cond = None
        self.contournement_en_cours = False

    def start(self):
        self.adapter.reinit_dist()
        self.d_parcouru = 0
        self.actif = True
        self.adapter.set_vitesse(self.vitesse, self.vitesse)
        self.contournement_en_cours = False

    def _init_seq_cond(self):
        # Séquence de contournement
        seq = StrategieSeq([
            StrategieTourne(self.adapter, -90, self.v_ang),
            StrategieAvance(self.adapter, 80 + 120, self.vitesse),
            StrategieTourne(self.adapter, 90, self.v_ang)
        ], self.adapter)
        # Condition d'obstacle
        cond = StrategieCondition(
            self.adapter,
            seq,
            lambda: self.adapter.get_dist_obstacle() < self.d_arret
        )
        self.seq = seq
        self.cond = cond

    def mise_a_jour(self):
        if not self.actif:
            return

        # Déclenche le contournement si nécessaire
        if not self.contournement_en_cours and self.adapter.get_dist_obstacle() < self.d_arret:
            print("Obstacle détecté ! Démarrage du contournement.")
            self.adapter.set_vitesse(0, 0)
            self._init_seq_cond()
            self.contournement_en_cours = True
            # Ne pas appeler self.cond.start() ici

        if self.contournement_en_cours:
            self.cond.mise_a_jour()
            if self.cond.arret():
                self.adapter.set_vitesse(self.vitesse, self.vitesse)
                self.contournement_en_cours = False
            return

        # Pas de contournement en cours, on avance normalement
        self.d_parcouru += self.adapter.get_distance_parcourue()
        print(f"Distance parcourue (contourne) : {self.d_parcouru}, Distance cible : {self.distance}")

    def arret(self):
        if self.d_parcouru >= self.distance:
            self.adapter.stop()
            self.actif = False
            return True
        return False

class StrategieContourneObstacle():
    def __init__(self, adapter, distance, vitesse, d_arret = 250, nb_tour=3, v_ang=25):
        self.adapter = adapter
        self.distance = distance
        self.vitesse = vitesse
        self.v_ang = v_ang
        self.d_arret = d_arret
        self.nb_tour=nb_tour
        self.d_parcouru = 0
        self.actif = False


    def start(self):
        self.adapter.reinit_dist()
        self.d_parcouru = 0
        self.actif = True
        self.adapter.set_vitesse(self.vitesse,self.vitesse)

    def mise_a_jour(self):

        if self.adapter.get_dist_obstacle() < self.d_arret:
            print("Obstacle détecté ! Démarrage du contournement.")
            self.adapter.set_vitesse(0, 0)

            listeStrat = [
                StrategieTourne(self.adapter, -90, self.v_ang),
                StrategieAvance(self.adapter, 80 + 120/self.nb_tour, self.vitesse),
                StrategieTourne(self.adapter, 90,self.v_ang)
            ]
            controller_contournement = Controller(listeStrat)
            controller_contournement.lancer_strat()
            self.nb_tour-=1
            self.adapter.set_vitesse(self.vitesse,self.vitesse)
            return

        else:
            self.d_parcouru += self.adapter.get_distance_parcourue()
            print(f"Distance parcouru (contourne) : {self.d_parcouru}, Distance cible : {self.distance}")


    def arret(self):
        if self.d_parcouru >= self.distance or self.nb_tour==0:
            self.adapter.stop()
            self.actif = False
            return True
        return False

class StrategieBoucle():
    def __init__(self, strategies, repetitions):
        """Constructeur de la stratégie boucle
        Elle permet d'exécuter plusieurs fois une strategie ou une sequence de stratégies
        :strategies: la séquence de stratégies à exécuter en boucle
        :repetitions: le nombre de fois qu'on veut exécuter les stratégies
        """
        #Pas besoin d'un robot car on va déjà mettre en argument le robot quand on appellera le constructeur de la StrategieSeq
        self.strategies = strategies
        self.repetitions = repetitions
        self.compteur = 0   #compte le nombre de fois qu'on exécute les stratégies
        self.ind = 0        #indice de la stratégie qu'on est entrain d'exécuter

    def mise_a_jour(self):
        """Met à jour la stratégie actuelle et passe à la suivante et si on a fini de faire la séquence on vérifie si on a bien exécuter la séquence self.repetitions fois
        """
        if self.compteur < self.repetitions:   #si on a toujours pas atteint notre nombre d'exécutions de la boucle souhaité
            self.strategies[self.ind].mise_a_jour()   #appel de la méthode mise a jour pour chaque stratégie de la séquence
            if self.strategies[self.ind].arret(): #si on a fini d'exécuter la stratégie actuelle on passe à la suivante
                self.ind += 1
                if self.ind >= len(self.strategies):   #si on a fini de parcourir la séquence de stratégies
                    self.ind = 0                       #on revient à la premiere stratégie de la séquence
                    self.compteur += 1                 #on incrémente notre variable compteur car on a effectué la séquence 1 fois de plus   
    
    def arret(self):
        """Vérifie si on a fini d'exécuter le nombre de répétitions demandé
        """
        return self.compteur >= self.repetitions
    
    def start(self):
        """Démarre l'exécution de la stratégie en boucle."""
        self.compteur = 0
        self.ind = 0
        for strat in self.strategies:
            strat.start()  # Démarrer chaque stratégie de la séquence


#Pour tracer un carré, on peut maintenant faire : StrategieBoucle(StrategieSeq([StrategieAvance(distance, 1, robot), StrategieTourne(90, 30, robot)], robot), 4)

class StrategieCondition():
    def __init__(self, robot, strategie, fonction_test):
        """Constructeur de la strategie condition
        Elle permet d'exécuter la stratégie seulement si la condition est remplie (= True)
        :strategie: stratégie à exécuter si la condition est remplie
        :fonction_test: fonction qui retourne True si la condition est remplie
        """
        self.robot = robot
        self.strategie = strategie
        self.fonction_test = fonction_test
        self.active = False

    def mise_a_jour(self):
        """Met à jour la stratégie si la condition est remplie"""
        if self.fonction_test():
            if not self.active:
                self.strategie.start()
                self.active = True
            self.strategie.mise_a_jour()
        else:
            self.active = False  # On désactive si la condition n'est plus vraie

    def arret(self):
        """Vérifie si la stratégie doit s'arrêter"""
        # On s'arrête si la condition n'est plus vraie OU si la stratégie interne est terminée
        if not self.fonction_test() or (self.active and self.strategie.arret()):
            self.active = False
            return True
        return False

    def start(self):
        """Démarre la stratégie si la condition est remplie"""
        self.active = False
        # On ne démarre pas tout de suite, on attend que la condition soit vraie dans mise_a_jour()


#Pour implémenter StrategieContournerObstacle : 
# def eviter_obstacle(self):
#     if self.adapter.get_dist_obstacle() < 45:
#         self.adapter.set_vitesse(0,0)
#         self.adapter.tourner(30)
#     else:
#         self.adapter.set_vitesse(10,10)


# strategie_avance = StrategieAvance(robot, vitesse)
# strategie_contourner_obs = StrategieCondition(adapter, strategie_avance, eviter_obstacle)


# Strategies pour le controller de sequences de commandes 

class StrategieSeq():
    def __init__(self, liste):
        """Constructeur de la stratégie séquentielle des actions
        :liste: liste des strats à exécuter séquentiellement
        :robot: objet associé (non utilisé ici, mais gardé pour compatibilité)
        """
        self.liste = liste
        self.ind = 0  # indice courant de la liste des stratégies

    def mise_a_jour(self):
        """Met à jour la stratégie actuelle dans la liste.
        Si la stratégie actuelle est terminée, passe à la suivante et la démarre.
        """
        if self.ind < len(self.liste):
            self.liste[self.ind].mise_a_jour()
            if self.liste[self.ind].arret():
                self.ind += 1
                if self.ind < len(self.liste):
                    self.liste[self.ind].start()

    def arret(self):
        """Vérifie si toutes les stratégies de la liste ont été exécutées.
        Si c'est le cas : retourne True.
        """
        return self.ind >= len(self.liste)

    def start(self):
        """Démarre la séquence de stratégies."""
        self.ind = 0  # Réinitialise l'index
        if self.liste:
            self.liste[self.ind].start()  # Démarre la première stratégie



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
                self.avancer = StrategieAvance(self.adapter, distance_min, 20)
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
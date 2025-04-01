import math
import time

class Robot:
    def __init__(self, x, y, orientation=0): # Quand on met un égal dans les paramètres on initialise directement : on peut donc appeler le constructeur sans préciser l'orientation
        """Initialise le robot avec une position, une orientation et une vitesse.
            :x: position x
            :y: position y
            :orientation: angle en degrés
            :vitesse_roue_droite: vitesse de déplacement de la roue droite 
            :vitesse_roue_gauche: vitesse de déplacement de la roue gauche
            :ecart_roue: ecart entre les roues
            :rayon_roue: Rayon des roues (cm)
            :capteur: Capteur de distance
        """

        self.control = False # Pour savoir si le robot est gere par le controlleur TEST 
        
        self.x = x
        self.y = y 
        self.orientation = orientation  
        self.vitesse_roue_gauche = 0  # angulaire deg/s (dps)
        self.vitesse_roue_droite = 0   # angulaire deg/s (dps)

        self.ecart_roue = 11.7  # distance entre les roues (cm)
        self.rayon_roue = 6.6 # rayon des roues : elles ont le meme

        self.capteur = CapteurDistance(self)  # Association avec un capteur de distance

        self._last_time = time.time()
        self.angle_gauche = 0  # encodeur gauche (en degrés cumulés)
        self.angle_droit = 0   # encodeur droit (en degrés cumulés)
        

    def set_vitesse_roues(self, vitesse_gauche, vitesse_droite):
        """Change / Met à jour les vitesses de rotation des roues.
        :vitesse_gauche: nouvelle vitesse de la roue gauche
        :vitesse_droite: nouvelle vitesse de la roue droite """
        self.vitesse_roue_gauche = vitesse_gauche
        self.vitesse_roue_droite = vitesse_droite
        
    def mettre_a_jour_etat(self):
        """Calcule la vitesse linéaire et angulaire du robot."""
        t_actuel = time.time()
        delta_t = t_actuel - self._last_time
        self._last_time = t_actuel

        AngleG = self.vitesse_roue_gauche * delta_t * 360  # degre/s * temps *s = degre
        AngleD = self.vitesse_roue_droite * delta_t * 360

        # Avancement des encodeurs
        self.angle_gauche += AngleG  # degre/s * temps *s = degre
        self.angle_droit += AngleD
        
        v_gauche = (self.angle_gauche / 360) * (2 * math.pi * self.rayon_roue)  # v = r * ω (physique...)
        v_droite = (self.angle_droit / 360) * (2 * math.pi * self.rayon_roue)

        # Vitesse linéaire (moyenne des deux)
            # positive : Le robot se déplace en avant
            # négative : Le robot se déplace en arrière
        distance = (v_gauche + v_droite) / 2
        
        # Vitesse angulaire (différence entre les vitesses des roues) direction de rotation du robot
            # positive :  le robot tourne dans le sens horaire (vers la droite)
            # negative :  Le robot tourne dans le sens antihoraire (vers la gauche)
        vitesse_angle = (v_droite - v_gauche) / self.ecart_roue # radians

        # Mise à jour de l'orientation
        self.orientation += math.degrees(vitesse_angle)
        

        new_x = self.x + distance * math.cos(math.radians(self.orientation))
        new_y = self.y - distance * math.sin(math.radians(self.orientation))
        return new_x, new_y

    def aller_en_avant(self):
        new_x, new_y = self.mettre_a_jour_etat()
        self.x = new_x
        self.y = new_y
    def get_motor_position(self):
        return self.angle_gauche,self.angle_droit
    def reset_encoder(self):
        """
        Fixe l'offset des moteurs à 0 (en degres)
        """
        self.angle_gauche = 0
        self.angle_droit = 0
        
    def compteur_de_vitesse(self, ancienne_position, ancien_temps):
        """Calculer la vitesse du robot.
        :robot: l'objet dont on étudie la vitesse
        :ancienne_position: coordonnées (x,y) de la position antérieure du robot
        :ancien_temps: temps associé à l'ancienne position du robot 
        """
        #affichage
        # Calculer la distance parcourue

        distance = math.sqrt((self.x - ancienne_position[0]) ** 2 + (self.y - ancienne_position[1]) ** 2)
        temps_actuel = time.time() / 1000 
        delta = temps_actuel - ancien_temps
        if delta > 0:
            return distance / delta
        return 0
    

class CapteurDistance:
    def __init__(self, robot):
        """
        Initialise un capteur de distance associe a un robot.
        :robot: instance du robot auquel le capteur est attache
        """
        self.robot = robot

    def detecter_obstacle(self, environnement, max_distance=200, step=5):
        """
        Simule un capteur de distance en avançant par pas de 'step' dans la direction
        du robot. Retourne le point d'intersection et la distance parcourue.
        """
        for d in range(0, max_distance + 1, step):
            # Calcul des coordonnées à vérifier
            check_x = self.robot.x + d * math.cos(math.radians(self.robot.orientation))
            check_y = self.robot.y - d * math.sin(math.radians(self.robot.orientation))
            
            # Debugging pour vérifier les coordonnées
            #print(f"Checking position: ({check_x}, {check_y}), distance: {d}")
            
            # Vérification des limites et des obstacles
            if environnement.hors_limite(check_x, check_y):
                print(f"Hors limite détecté à ({check_x}, {check_y})")
                return check_x, check_y, d
            if environnement.obstacle_trouve(check_x, check_y):
                print(f"Obstacle détecté à ({check_x}, {check_y})")
                return check_x, check_y, d
        
        # Si aucun obstacle n'est détecté, retourne la distance maximale
        return check_x, check_y, max_distance
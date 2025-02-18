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

        self.x = x
        self.y = y 
        self.orientation = orientation  
        self.vitesse_roue_gauche = 300 * (1/60)  # en cm/frame
        self.vitesse_roue_droite = 300 * (1/60)   # en cm/frame
        self.ecart_roue = 0.5  # distance entre les roues (cm)
        self.rayon_roue = 1 # rayon des roues : elles ont le meme
        self.capteur = CapteurDistance(self)  # Association avec un capteur de distance
        self.distance_parcourue = 0
        self.angle_parcouru = 0

    def set_vitesse_roues(self, vitesse_gauche, vitesse_droite):
        """Change / Met à jour les vitesses de rotation des roues.
        :vitesse_gauche: nouvelle vitesse de la roue gauche
        :vitesse_droite: nouvelle vitesse de la roue droite """
        self.vitesse_roue_gauche = vitesse_gauche
        self.vitesse_roue_droite = vitesse_droite
        
    def calculer_vitesse(self):
        """Calcule la vitesse linéaire et angulaire du robot."""
        v_gauche = self.rayon_roue * self.vitesse_roue_gauche  # v = r * ω (physique...)
        v_droite = self.rayon_roue * self.vitesse_roue_droite

        # Vitesse linéaire (moyenne des deux)
            # positive : Le robot se déplace en avant
            # négative : Le robot se déplace en arrière
        vitesse_lineaire = (v_gauche + v_droite) / 2
        
        # Vitesse angulaire (différence entre les vitesses des roues) direction de rotation du robot
            # positive :  le robot tourne dans le sens horaire (vers la droite)
            # negative :  Le robot tourne dans le sens antihoraire (vers la gauche)
        vitesse_angulaire = (v_droite - v_gauche) / self.ecart_roue

        return vitesse_lineaire, vitesse_angulaire

    def calcule_new_coor(self):
        """Calcule les prochaines coordonnée du robot """
        vitesse, vitesse_angle = self.calculer_vitesse()

        # Mise à jour de l'orientation
        self.orientation += math.degrees(vitesse_angle * (1/60))

        new_x = self.x + vitesse * math.cos(math.radians(self.orientation))
        new_y = self.y - vitesse * math.sin(math.radians(self.orientation))
        return new_x, new_y

    def aller_en_avant(self):
        new_x, new_y = self.calcule_new_coor()
        self.x = new_x
        self.y = new_y

    def mise_a_jour_position(self, environnement):
        """Mise à jour continue de la position du robot, 
         en temps réel : robot se déplace en continu en fonction 
         de ses vitesses actuelles, comme un moteur
        + surveille ses interactions avec l'environnement
        :environnement: dans lequel on se place
        """
        while True: # Boucle de contrôle continu
            self.aller_en_avant(environnement)  # Déplace le robot
            time.sleep(0.1)  # intervalles reguliers 
                            #Attente avant la prochaine mise à jour
    
    def compteur_de_vitesse(robot, ancienne_position, ancien_temps):
        """Calculer la vitesse du robot.
        :robot: l'objet dont on étudie la vitesse
        :ancienne_position: coordonnées (x,y) de la position antérieure du robot
        :ancien_temps: temps associé à l'ancienne position du robot 
        """
        # Calculer la distance parcourue

        distance = math.sqrt((robot.x - ancienne_position[0]) ** 2 + (robot.y - ancienne_position[1]) ** 2)
        temps_actuel = time.get_ticks() / 1000 
        delta = temps_actuel - ancien_temps
        if delta > 0:
            return distance / delta
        return 0
    
    def mise_a_jour_distance(self, distance): 
        """Met a jour la distance parcourue du robot
        """
        self.distance_parcourue += distance

#tous les movements du robot
class Movement:
    def __init__(self, robot):
        self.robot=robot
         
    # avancer a la fitesse définie
    def avancer_moy(self, robot):
        new_x, new_y = self.robot.calcule_new_coor()
        self.robot.x = new_x
        self.robot.y = new_y

class CapteurDistance:
    def __init__(self, robot):
        """
        Initialise un capteur de distance associe a un robot.
        :robot: instance du robot auquel le capteur est attache
        """
        self.robot = robot

    def detecter_obstacle(self, environnement, max_distance=200, step=5):
        """
        Simule un capteur de distance en avancant par pas de 'step' dans la direction
        du robot. Des qu'une position est hors limite ou entre en collision avec un obstacle,
        la methode retourne le point d'intersection et la distance parcourue.
        :environnement: environnement dans lequel on se trouve 
        :max_distance: la distance maximale que le capteur peut detecter en unite
        :step: pas de deplacement pour chaque verification de collision
        """
        for d in range(0, max_distance, step):
            check_x = self.robot.x + d * math.cos(math.radians(self.robot.orientation)) # verif en x 
            check_y = self.robot.y - d * math.sin(math.radians(self.robot.orientation)) # verif en y 
            print(check_x, check_y, max_distance)
            if environnement.hors_limite(check_x, check_y) or environnement.obstacle_trouve(check_x, check_y):
                return check_x, check_y, d # coordonnées dans lql se trouve l'obstacle et la distance parcourue d 
        return check_x, check_y, max_distance
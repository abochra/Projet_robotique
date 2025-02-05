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
        """

        self.x = x
        self.y = y 
        self.orientation = orientation  
        self.vitesse_roue_gauche = 300 * (1/60)  # en cm/frame
        self.vitesse_roue_droite = 300 * (1/60)   # en cm/frame
        self.ecart_roue = 5  # distance entre les roues (cm)
        self.rayon_roue = 1

    #def set_vitesse_roues(self, vitesse_gauche, vitesse_droite):
        #"""Met à jour les vitesses de rotation des roues."""
        #self.vitesse_roue_gauche = vitesse_gauche
        #self.vitesse_roue_droite = vitesse_droite
        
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
    
    def aller_en_avant(self, environnement):
        """Déplace le robot en fonction des vitesses de ses roues.
        :environnement: environnement dans lequel le robot se déplace"""
        vitesse, vitesse_angle = self.calculer_vitesse()

        # Mise à jour de l'orientation
        self.orientation += math.degrees(vitesse_angle * (1/60))

        new_x = self.x + vitesse * math.cos(math.radians(self.orientation))
        new_y = self.y - vitesse * math.sin(math.radians(self.orientation))

        if not environnement.hors_limite(new_x, new_y) and obstacle_trouve(new_x, new_y, environnement) == 0:
            self.x = new_x
            self.y = new_y
        else:
            print("Déplacement impossible !")

    def aller_en_arriere(self, environnement):
        """Déplace le robot en arrière dans la direction actuelle
        Vérifie les limites de l'environnement, il s'arrete s'il est à la frontière
        :environnement: environnement dans lequel le robot se déplace
        """

        new_x = self.x - self.vitesse_roue_gauche * math.cos(math.radians(self.orientation))
        new_y = self.y + self.vitesse_roue_gauche * math.sin(math.radians(self.orientation))
        if not environnement.hors_limite(new_x, new_y):
            self.x = new_x
            self.y = new_y
        else:
            print("Déplacement impossible !")

    def tourne_a_gauche(self, rotation_speed):
        """Tourne le robot à gauche (anti-horaire).
        :rotation_speed: vitesse de rotation du robot
        """

        self.orientation += rotation_speed 

    def tourne_a_droite(self, rotation_speed):
        """Fait tourner le robot à droite en augmentant son angle d'orientation.
        :rotation_speed: vitesse de rotation du robot
        """

        self.orientation -= rotation_speed

    def detecter_obstacle(self, environnement, max_distance=200, step=5):
        """
        Simule un capteur de distance en avançant par pas de 'step' dans la direction
        du robot. Dès qu'une position est hors limite ou entre en collision avec un obstacle,
        la méthode retourne le point d'intersection et la distance parcourue.
        """
        for d in range(0, max_distance, step):
            check_x = self.x + d * math.cos(math.radians(self.orientation))
            check_y = self.y - d * math.sin(math.radians(self.orientation))
            if environnement.hors_limite(check_x, check_y) or obstacle_trouve(check_x, check_y, environnement):
                return check_x, check_y, d
        return check_x, check_y, max_distance


class Environment:
    """Initialise l'environnement avec des dimensions largeur et longueur.
        :largeur: largeur de l'environnement
        :longueur: longueur de l'environnement
        """

    def __init__(self, largeur, longueur, liste_obs=[]):
        self.largeur = largeur
        self.longueur = longueur
        self.liste_obs = liste_obs

    def hors_limite(self, x, y):
        """Vérifie si une position est hors limites.
        :x: coordonnée x d'un point
        :y: coordonnée y d'un point
        """

        return x < 0 or x >= self.largeur or y < 0 or y >= self.longueur


def est_dans_objet(obj, x, y):
    """Cherche à savoir si un point se trouve dans un obstacle. Retourne 1 si on a trouvé un objet sinon 0.
    :obj: obstacle 
    :x: coordonnée x du point
    :y: coordonnée y du point
    """

    cat = obj.categorie
    obj_x, obj_y = obj.centre
    cote = obj.cote
    if cat == 'O':
        dist = math.sqrt((x - obj_x)**2 + (y - obj_y)**2)
        return dist <= cote
    if cat == 'C':
        demi = cote / 2
        return (obj_x - demi <= x <= obj_x + demi) and (obj_y - demi <= y <= obj_y + demi)
    if cat == 'R':
        demi_long = cote / 2
        demi_larg = obj.cote_r / 2
        return (obj_x - demi_long <= x <= obj_x + demi_long) and (obj_y - demi_larg <= y <= obj_y + demi_larg)


def obstacle_trouve(x, y, environnement):
    """Retourne 1 si le robot trouve un obstacle dans son chemin sinon retourne 0.
    :environnement: l'environnement dans lequel se déplace le robot
    """

    for obs in environnement.liste_obs:
        if est_dans_objet(obs, x, y):
            return 1
    return 0


class Obstacle:
    def __init__(self, centre, cote, categorie, cote_r=0):
        """Initialise les dimensions de l'obstacle
        Peut etre un cercle 'O' un carre 'C' ou un rectangle 'R', si c'est un rectangle cote_r est initialisé sinon vaut 0. 
        :centre: coordonnées (x,y) du centre de la forme
        :cote: cote ou rayon de la forme
        :categorie: forme de l'obstacle (cercle ou carré ou rectangle)
        :cote_r: largeur du rectangle si categorie = 'R'
        """

        self.centre = (centre[0], centre[1])
        self.cote = cote
        self.categorie = categorie
        self.cote_r = cote_r



class Horloge:
    def __init__(self):
        """initialise l'horloge de la simulation"""
        # On enregistre le temps de départ en secondes
        self.start_time = time.time()

    def get_temps_ecoule(self):
        """
        Retourne le temps écoulé depuis le démarrage sous la forme d'un tuple (secondes, millisecondes).
        Le format sera par exemple 12.345 (12 secondes et 345 millisecondes).
        """
        # Calcul du temps écoulé en secondes (nombre flottant)
        elapsed = time.time() - self.start_time
        # Extraction de la partie entière (secondes)
        secondes = int(elapsed)
        # Extraction des millisecondes (reste multiplié par 1000)
        millisecondes = int((elapsed - secondes) * 1000)
        return secondes, millisecondes

    def actualiser_affichage(self, fps):
        """
        Attend le temps nécessaire pour atteindre le nombre de frames par seconde souhaité.
        Cette attente n'influence pas le calcul du temps écoulé puisque celui-ci est basé sur le temps absolu.
        """
        # Durée idéale d'une frame en secondes
        duree_frame = 1.0 / fps
        time.sleep(duree_frame)

            


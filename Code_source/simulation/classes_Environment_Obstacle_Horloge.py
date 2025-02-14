import math
import time 

class Environment:
    def __init__(self, largeur, longueur, liste_obs=[]):
        """Initialise l'environnement avec des dimensions largeur et longueur.
        :largeur: largeur de l'environnement
        :longueur: longueur de l'environnement
        """
        self.largeur = largeur
        self.longueur = longueur
        self.liste_obs = liste_obs

    def hors_limite(self, x, y):
        """Vérifie si une position est hors limites.
        :x: coordonnée x d'un point
        :y: coordonnée y d'un point
        """

        return x < 0 or x >= self.largeur or y < 0 or y >= self.longueur


    def est_dans_objet(self,obj, x, y):
        """Cherche à savoir si un point se trouve dans un obstacle. Retourne 1 si on a trouvé un objet sinon 0.
        :obj: obstacle 
        :x: coordonnée x du point
        :y: coordonnée y du point
        """

        cat = obj.categorie
        obj_x, obj_y = obj.centre
        cote = obj.cote

        # Vérification pour un obstacle de type 'O' (cercle)
        if cat == 'O':
            dist = math.sqrt((x - obj_x)**2 + (y - obj_y)**2)
            return dist <= cote # Le rayon du cercle est la "cote"
        
        # Vérification pour un obstacle de type 'C' (carré)
        if cat == 'C':
            demi = cote / 2
            # Vérifie si le point est dans le carré (limites définies par les bords du carré)
            return (obj_x - demi <= x <= obj_x + demi) and (obj_y - demi <= y <= obj_y + demi)
        
        # Vérification pour un obstacle de type 'R' (rectangle)
        if cat == 'R':
            demi_long = cote / 2
            demi_larg = obj.cote_r / 2
            # Vérifie si le point est dans les limites du rectangle
            return (obj_x - demi_long <= x <= obj_x + demi_long) and (obj_y - demi_larg <= y <= obj_y + demi_larg)


    def obstacle_trouve(self,x, y):
        """Retourne 1 si le robot trouve un obstacle dans son chemin sinon retourne 0.
        :environnement: l'environnement dans lequel se déplace le robot
        """

        for obs in self.liste_obs:
            if self.est_dans_objet(obs, x, y):
                return 1
        return 0
    
    def detecter_approche_obstacle(self, robot, distance_seuil=60):
        """Detecte si le robot est proche d'un obstacle en utilisant la methode detecter_obstacle du robot.
    :robot: instance du robot
    :distance_seuil: distance a partir de laquelle on considere que le robot est proche d'un obstacle
    :screen: surface Pygame pour afficher un message (optionnel)
    """
        obs_x, obs_y, distance = robot.capteur.detecter_obstacle(self, max_distance=distance_seuil, step=1)

        print(f"Distance jusqu'à l'obstacle : {distance} cm")  
    
        if distance < distance_seuil:
            return 1  # Retourne 1 si un obstacle est proche
        return 0  # Retourne 0 si aucun obstacle n'est proche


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

            


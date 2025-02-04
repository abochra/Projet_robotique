import math
import time
import pygame

class Robot:
    def __init__(self, x, y, orientation = 0): # Quand on met un égal dans les paramètres on initialise directement : on peut donc appeler le constructeur sans préciser l'orientation
        """Initialise le robot avec une position, une orientation et une vitesse.
            :x: position x
            :y: position y
            :orientation: angle en degrés
            :vitesse_roue_droite: vitesse de déplacement de la roue droite 
            :vitesse_roue_gauche: vitesse de déplacement de la roue gauche
            :ecart_roue: ecart entre les roues
        """
        # coordonnées en 2D stockées en float (utile pour la diagonale)
        self.x = x
        self.y = y 
        self.orientation = orientation  
        #self.vitesse = 1  # Vitesse de déplacement (cases par pas : ici en 1 mouvement il se déplace d'une case)
        
        # Pour l'instant nos vitesses sont identiques.
        self.vitesse_roue_gauche = 300 * (1/60) #en cm/s
        self.vitesse_roue_droite = 300 *(1/60) #en cm/s
        self.ecart_roue = 0.5 #en cm

# Affichage (logique de grille) : On arrondit en entier les coordonnées pour correspondre à une grille ou pour simplifier la représentation ( round() pour arrondir )
        # convertion en radians : math.radians()
    def aller_en_avant(self, environnement):
        """Déplace le robot en avant dans la direction actuelle selon les vitesses des roues gauche et droite.
        Pour l'instant les vitesses sont identiques.
        Vérifie les limites de l'environnement, il s'arrete s'il est à la frontière
        :environnement: environnement dans lequel le robot se déplace
        """
        vitesse = ((self.vitesse_roue_gauche + self.vitesse_roue_droite)/2)

        # Calcul de la vitesse angulaire
        vitesse_angle = (self.vitesse_roue_droite - self.vitesse_roue_gauche) / self.ecart_roue
             
        # Mise à jour de l'orientation en fonction de vitesse_angle et 1/60 (conversion en degrés)
        self.orientation += math.degrees(vitesse_angle * (1/60))

        new_x = self.x +  vitesse * math.cos(math.radians(self.orientation)) 
        new_y = self.y - vitesse * math.sin(math.radians(self.orientation)) 
        # Vérif déplacement possible
        if not environnement.hors_limite(new_x, new_y) and (obstacle_trouve(new_x,new_y,environnement)==0):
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
        # Vérif déplacement possible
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

    def vitesseG(self, x):
        self.vitesse_roue_gauche = x* (1/60)

    def vitesseD(self, x):
        self.vitesse_roue_droite = x* (1/60)
        
	    	  

class Environment:
    def __init__(self, largeur, longueur,liste_obs):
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
    
    
#Cherche si un point est dans un objet
def est_dans_objet(obj, x, y):
    """Cherche à savoir si un point se trouve dans un obstacle. Retourne 1 si on a trouvé un objet sinon 0.
    :obj: obstacle 
    :x: coordonnée x du point
    :y: coordonnée y du point
    """
    cat = obj.categorie
    obj_x,obj_y = obj.centre
    cote = obj.cote
    if cat == 'O':
        dist = math.sqrt((x - obj_x)**2 + (y - obj_y)**2)
        return dist <= cote
    if cat == 'C':
        demi = cote/2
        return (obj_x - demi <= x <= obj_x  + demi and obj_y - demi <= y <= obj_y + demi)

    if cat == 'R':
        larg = obj.cote_r
        demi_largeur = larg/2
        demi_longueur = cote/2
        return (obj_x - demi_largeur <= x <= obj_x + demi_largeur and obj_y - demi_longueur <= y <= obj_y + demi_longueur)

#Cherche si le robot trouve un obstacle dans son chemin
def obstacle_trouve(x,y,environnement):
    """Retourne 1 si le robot trouve un obstacle dans son chemin sinon retourne 0.
    :environnement: l'environnement dans lequel se déplace le robot
    """
    for obs in environnement.liste_obs:
        if est_dans_objet(obs, x, y):
            return 1
    return 0



class Obstacle : 
    def __init__(self, centre, cote, categorie, cote_r = 0):
        """Initialise les dimensions de l'obstacle
        Peut etre un cercle 'O' un carre 'C' ou un rectangle 'R', si c'est un rectangle cote_r est initialisé sinon vaut 0. 
        :centre: coordonnées (x,y) du centre de la forme
        :cote: cote ou rayon de la forme
        :categorie: forme de l'obstacle (cercle ou carré ou rectangle)
        :cote_r: largeur du rectangle si categorie = 'R'
        """
        self.centre = (centre[0], centre[1]) #tuple 
        self.cote = cote 
        self.categorie = categorie 
        self.cote_r = cote_r 
        
class Horloge:
    def __init__(self):
        """Initialise l'horloge de la simulation.
        """
        self.start=pygame.time.get_ticks()
    def temps_passé(self):
        """Renvoie le temps passé depuis le début de la simulation.
        """
        temps_passé = pygame.time.get_ticks()-self.start
        secondes = temps_passé // 1000
        millisecondse = (temps_passé % 1000) // 10  # Convertir en milliseconds
        return secondes, millisecondse

    def tick(self, fps):
        """Définit le temps entre 2 frames 
        :fps: nombre d'images affichées par seconde
        """
        pygame.time.delay(int(1000 / fps))  # Definir le temps entre deux frames
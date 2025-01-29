import math
import time
import pygame

class Robot:
    def __init__(self, x, y, orientation = 0): # Quand on met un égal dans les paramètres on initialise directement : on peut donc appeler le constructeur sans préciser l'orientation
        """Initialise le robot avec une position et une orientation et une vitesse.
            avec :param x:  la position x:
                y : la position y
                orientation :  Angle en degrés
                vitesse_roue_droite : vitesse de déplacement de la roue droite 
                vitesse_roue_gauche : vitesse de déplacement de la roue gauche
        """
        # coordonnées en 2D stockées en float (utile pour la diagonale)
        self.x = x
        self.y = y 
        self.orientation = orientation  
        #self.vitesse = 1  # Vitesse de déplacement (cases par pas : ici en 1 mouvement il se déplace d'une case)
        
        # Pour l'instant nos vitesses sont identiques.
        self.vitesse_roue_gauche = 10 * (1/60) #en cm/s
        self.vitesse_roue_droite = 10 *(1/60) #en cm/s

# Affichage (logique de grille) : On arrondit en entier les coordonnées pour correspondre à une grille ou pour simplifier la représentation ( round() pour arrondir )

		# convertion en radians : math.radians()
    def aller_en_avant(self, environnement):
        """Déplace le robot en avant dans la direction actuelle selon les vitesses des roues gauche et droite.
            Pour l'instant les vitesses sont identiques.
            Vérifie les limites de l'environnement, il s'arrete s'il est à la frontière"""
        new_x = self.x + self.vitesse_roue_gauche * math.cos(math.radians(self.orientation))
        new_y = self.y - self.vitesse_roue_gauche * math.sin(math.radians(self.orientation))
        # Vérif déplacement possible
        if not environnement.hors_limite(new_x, new_y):
            self.x = new_x
            self.y = new_y
        else:
            print("Déplacement impossible !")

    def aller_en_arriere(self, environnement):
        """Déplace le robot en arrière dans la direction actuelle
        Vérifie les liamites de l'environnement, il s'arrete s'il est à la frontière"""
        new_x = self.x - self.vitesse_roue_gauche * math.cos(math.radians(self.orientation))
        new_y = self.y + self.vitesse_roue_gauche * math.sin(math.radians(self.orientation))
        # Vérif déplacement possible
        if not environnement.hors_limite(new_x, new_y):
            self.x = new_x
            self.y = new_y
        else:
            print("Déplacement impossible !")

    def tourne_a_gauche(self, rotation_speed):
        """Tourne le robot à gauche (anti-horaire)."""
        # On augmente l'angle de 45° à chaque mouvement
        self.orientation += rotation_speed 
        

    def tourne_a_droite(self, rotation_speed):
        """Fait tourner le robot à droite en augmentant son angle d'orientation."""
        self.orientation -= rotation_speed 
	    	  

class Environment:
    def __init__(self, largeur, longueur):
        """Initialise l'environnement avec des dimensions largeur et longueur."""
        self.largeur = largeur
        self.longueur = longueur

    def hors_limite(self, x, y):
        """Vérifie si une position est hors limites."""
        return x < 0 or x >= self.largeur or y < 0 or y >= self.longueur

class Obstacle : 
    def __init__(self, centre, cote, categorie, cote_r = 0):
        """Initialise les dimensions de l'obstacle
            Peut etre un cercle 'O' un carre 'C' ou un rectangle
            'R', si c'est un rectangle cote_r (largeur) est initialisé sinon 
            vaut 0. """
        self.centre = (centre[0], centre[1]) #tuple 
        self.cote = cote 
        self.categorie = categorie 
        self.cote_r = cote_r 
        
class Horloge:
    #initialise l'horloge de la simulation
    def __init__(self):
        self.start=pygame.time.get_ticks()
    def temps_passé(self):
     #renvoie le temps passé depuis le début de la simulation 
        temps_passé = pygame.time.get_ticks()-self.start
        secondes = temps_passé // 1000
        millisecondse = (temps_passé % 1000) // 10  # Convertir en milliseconds
        return secondes, millisecondse

    def tick(self, fps):
        pygame.time.delay(int(1000 / fps))  # Definir le temps entre deux frames
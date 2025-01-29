import math
import time
class Robot:
    def __init__(self, x, y, orientation = 0): # Quand on met un égal dans les paramètres on initialise directement : on peut donc appeler le constructeur sans préciser l'orientation
        """Initialise le robot avec une position et une orientation et une vitesse.
            avec x : la position x 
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
        self.vitesse_roue_gauche = 1 
        self.vitesse_roue_droite = 1 

# Affichage (logique de grille) : On arrondit en entier les coordonnées pour correspondre à une grille ou pour simplifier la représentation ( round() pour arrondir )

		# convertion en radians : math.radians()
    def aller_en_avant(self, environnement):
        """Déplace le robot en avant dans la direction actuelle selon les vitesses des roues gauche 
            et droite.
            Pour l'instant les vitesses sont les même.
            Vérifie les limites de l'environnement, il s'arrete si il est à la frontière"""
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
        Vérifie les liamites de l'environnement, il s'arrete si il est à la frontière"""
        new_x = self.x - self.vitesse_roue_gauche * math.cos(math.radians(self.orientation))
        new_y = self.y + self.vitesse_roue_gauche * math.sin(math.radians(self.orientation))
        # Vérif déplacement possible
        if not environnement.hors_limite(new_x, new_y):
            self.x = new_x
            self.y = new_y
        else:
            print("Déplacement impossible !")

    def tourne_a_gauche(self):
        """Tourne le robot à gauche (anti-horaire)."""
        # On augmente l'angle de 45° à chaque mouvement
        self.orientation += vitesse_roue_gauche # c'est mieux 45 ou 90 ??? 
        

    def tourne_a_droite(self):
        """Tourne le robot à droite (horaire)."""
        # On diminue l'angle de 45° à chaque mouvement
        self.orientation -= speed 
    
    def tracer_carre(self, cote, environnement, speed):
        side_length = 0
        for _ in range(4):  # Le robot trace 4 côtés du carré
            while side_length < cote:
                self.aller_en_avant(environnement, speed)  # Déplace le robot en avant
                side_length += speed  # Ajouter la distance parcourue
                
            
            self.tourne_a_droite(90)  # Après chaque côté, tourner de 90°
            side_length = 0  # Réinitialiser la distance pour le côté suivant
            time.sleep(0.5)

	    	  



class Environment:
    def __init__(self, largeur, longueur):
        """Initialise l'environnement avec des dimensions."""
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
        return pygame.time.get_ticks()-self.start

import math
import time
class Robot:
    def __init__(self, x, y, orientation = 0): # Quand on met un égal dans les paramètres on initialise directement : on peut donc appeler le constructeur sans préciser l'orientation
        """Initialise le robot avec une position et une orientation et une vitesse."""
        # coordonnées en 2D stockées en float (utile pour la diagonale)
        self.x = x # la position x
        self.y = y # la position y
        self.orientation = orientation  # orientation : Angle en degrés
        self.vitesse = 1  # Vitesse de déplacement (cases par pas : ici en 1 mouvement il se déplace d'une case)

# Affichage (logique de grille) : On arrondit en entier les coordonnées pour correspondre à une grille ou pour simplifier la représentation ( round() pour arrondir )

		# convertion en radians : math.radians()
    def aller_en_avant(self, environnement, speed):
        """Déplace le robot en avant dans la direction actuelle
            Vérifie les limites de l'environnement, il s'arrete si il est à la frontière"""
        new_x = self.x + speed * math.cos(math.radians(self.orientation))
        new_y = self.y - speed * math.sin(math.radians(self.orientation))
        # Vérif déplacement possible
        if not environnement.hors_limite(new_x, new_y):
            self.x = new_x
            self.y = new_y
        else:
            print("Déplacement impossible !")

    def aller_en_arriere(self, environnement):
        """Déplace le robot en arrière dans la direction actuelle
        Vérifie les liamites de l'environnement, il s'arrete si il est à la frontière"""
        new_x = self.x - self.vitesse * math.cos(math.radians(self.orientation))
        new_y = self.y + self.vitesse * math.sin(math.radians(self.orientation))
        # Vérif déplacement possible
        if not environnement.hors_limite(new_x, new_y):
            self.x = new_x
            self.y = new_y
        else:
            print("Déplacement impossible !")

    def tourne_a_gauche(self, speed):
        """Tourne le robot à gauche (anti-horaire)."""
        # On augmente l'angle de 45° à chaque mouvement
        self.orientation += speed # c'est mieux 45 ou 90 ??? 
        

    def tourne_a_droite(self, speed):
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


def affiche_environnement(robot, environment):
    """Affiche l'environnement et le robot dans une grille."""
    for y in range(environment.longueur):
        for x in range(environment.largeur):
            if (round(robot.x), round(robot.y)) == (x, y):
                print("O", end=" ")  # Robot
            else:
                print(".", end=" ")  # Espace libre
        print() # Saut de ligne
    print()
    # Affichage des coordonnées et de l'orientation du robot
    print(f"Position du robot : ({round(robot.x)}, {round(robot.y)})")
    print(f"Orientation du robot : {round(robot.orientation, 2)}°")  # Arrondi 

	# end = " "  : remplace le saut de ligne par un espace car par défaut print met un saut de ligne après l'affichage

  


# Simulation
	 #Note : if __name__ == "__main__" sert à définir ce qui doit être exécuté uniquement si le fichier est lancé directement.


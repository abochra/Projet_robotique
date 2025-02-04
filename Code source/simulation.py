import math
import pygame

class Robot:
    def __init__(self, x, y, orientation=0):
        """
        Initialise le robot avec une position, une orientation et des vitesses de roues.
        """
        self.x = x
        self.y = y 
        self.orientation = orientation  
        self.vitesse_roue_gauche = 300 * (1/60)  # en cm/frame
        self.vitesse_roue_droite = 300 * (1/60)   # en cm/frame
        self.ecart_roue = 0.5  # distance entre les roues (cm)

    def aller_en_avant(self, environnement):
        """
        Déplace le robot en avant en tenant compte des vitesses de roues.
        Le déplacement est annulé si le nouveau point est hors limites ou dans un obstacle.
        """
        # Calcul de la vitesse linéaire et angulaire
        vitesse = (self.vitesse_roue_gauche + self.vitesse_roue_droite) / 2
        vitesse_angle = (self.vitesse_roue_droite - self.vitesse_roue_gauche) / self.ecart_roue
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
        new_x = self.x - self.vitesse_roue_gauche * math.cos(math.radians(self.orientation))
        new_y = self.y + self.vitesse_roue_gauche * math.sin(math.radians(self.orientation))
        if not environnement.hors_limite(new_x, new_y):
            self.x = new_x
            self.y = new_y
        else:
            print("Déplacement impossible !")

    def tourne_a_gauche(self, rotation_speed):
        self.orientation += rotation_speed 

    def tourne_a_droite(self, rotation_speed):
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
    def __init__(self, largeur, longueur, liste_obs=[]):
        self.largeur = largeur
        self.longueur = longueur
        self.liste_obs = liste_obs

    def hors_limite(self, x, y):
        """
        Retourne True si le point (x,y) est hors des limites de l'environnement.
        """
        return x < 0 or x >= self.largeur or y < 0 or y >= self.longueur


def est_dans_objet(obj, x, y):
    """
    Teste si le point (x,y) est à l'intérieur de l'obstacle.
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
        return (obj_x - demi_larg <= x <= obj_x + demi_larg) and (obj_y - demi_long <= y <= obj_y + demi_long)


def obstacle_trouve(x, y, environnement):
    """
    Retourne 1 si le point (x,y) se trouve dans un obstacle de l'environnement, sinon 0.
    """
    for obs in environnement.liste_obs:
        if est_dans_objet(obs, x, y):
            return 1
    return 0


class Obstacle:
    def __init__(self, centre, cote, categorie, cote_r=0):
        """
        Initialise un obstacle qui peut être un cercle ('O'), un carré ('C') ou un rectangle ('R').
        """
        self.centre = (centre[0], centre[1])
        self.cote = cote
        self.categorie = categorie
        self.cote_r = cote_r


class Horloge:
    def __init__(self):
        self.start = pygame.time.get_ticks()

    def temps_passé(self):
        temps = pygame.time.get_ticks() - self.start
        secondes = temps // 1000
        millisecondes = (temps % 1000) // 10
        return secondes, millisecondes

    def tick(self, fps):
        pygame.time.delay(int(1000 / fps))

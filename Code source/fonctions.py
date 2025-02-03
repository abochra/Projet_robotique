import pygame
import math
import time
from simulation import Robot, Environment, Obstacle, Horloge


#Affichage des obstacles 
def afficher_obstacle(screen, list):
    """Affiche sur l'interface graphique de Pygame les obstacles que le robot devra contourner.
    Les obstacles peuvent être des cercles (obs.categorie == 'O'), des carrés (obs.categorie == 'C') ou des rectangles (obs.categorie == 'R').
    :screen: la surface sur laquelle afficher les obstacles
    :list: la liste d'obstacles à afficher
    """
    for obs in list:
        if obs.categorie == 'C':  #Si l'obstacle est un carré
            pygame.draw.rect(screen,(0,255,0), pygame.Rect(obs.centre[0] - obs.cote//2, obs.centre[1] - obs.cote//2, obs.cote, obs.cote))
            #Pygame.Rect(left,top, width, height) 
        if obs.categorie == 'O':  #Si l'obstacle est un cercle
            pygame.draw.circle(screen, (0,255,0), (obs.centre[0], obs.centre[1]), obs.cote)
        if obs.categorie == 'R':  #Si l'obstacle est un rectangle
            pygame.draw.rect(screen, (0,255,0), pygame.Rect(obs.centre[0] - obs.cote//2, obs.centre[1] - obs.cote_r//2, obs.cote, obs.cote_r))

#Tracé d'un carré d'une taille qu'on va donner
def tracer_carre(screen, robot, cote, environnement, liste):
    """Fonction pour que le robot trace un carré sur l'interface graphique.
    Elle prend en paramètre la surface de l'interface graphique, le robot, la taille du carré (cote), l'environnement, la liste des obstacles.
    :screen: la surface sur laquelle le robot va tracer un carré
    :robot: l'objet qui va tracer le carré
    :cote: le côté du carré à tracer
    :environnement: l'environnement dans lequel est le robot
    :liste: la liste d'obstacles à afficher
    """
    side_length = 0
    for _ in range(4):  # Le robot trace 4 côtés du carré
        side_length = 0  # Reset side_length for each side
        dot_x = robot.x
        dot_y = robot.y
        if environnement.hors_limite(dot_x, dot_y):
            return
        while side_length < cote:
            if environnement.hors_limite(dot_x, dot_y):
                return
            robot.aller_en_avant(environnement)  # Déplace le robot en avant
            side_length += robot.vitesse_roue_gauche
            screen.fill((255, 255, 255))
            afficher_obstacle(screen, liste)
            pygame.draw.circle(screen, (0, 0, 255), (int(robot.x), int(robot.y)), 10)
            dot_x = robot.x + 15 * math.cos(math.radians(robot.orientation))
            dot_y = robot.y - 15 * math.sin(math.radians(robot.orientation))
            pygame.draw.circle(screen, (255, 0, 0), (int(dot_x), int(dot_y)), 5)
        
            pygame.display.flip()  # Ajouter la distance parcourue
        robot.tourne_a_gauche(90)  # Après chaque côté, tourner de 90°
        
        screen.fill((255, 255, 255))
        pygame.draw.circle(screen, (0, 0, 255), (int(robot.x), int(robot.y)), 10)
        dot_x = robot.x + 15 * math.cos(math.radians(robot.orientation))
        dot_y = robot.y - 15 * math.sin(math.radians(robot.orientation))
        pygame.draw.circle(screen, (255, 0, 0), (int(dot_x), int(dot_y)), 5)
        pygame.display.flip()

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
def obstacle_trouve(self, environnement):
    """Retourne 1 si le robot trouve un obstacle dans son chemin sinon retourne 0.
    :environnement: l'environnement dans lequel se déplace le robot
    """
    for obs in environnement.liste_obs:
        if est_dans_objet(obs, self.x, self.y):
            return 1
    return 0
    

def compteur_de_vitesse(robot, ancienne_position, ancien_temps): 
    """Calculer la vitesse du robot.
    :robot: l'objet dont on étudie la vitesse
    :ancienne_position: coordonnées (x,y) de la position antérieure du robot
    :ancien_temps: temps associé à l'ancienne position du robot 
    """
    # Calculer la distance parcourue
    distance_parcourue = math.sqrt((robot.x - ancienne_position[0]) ** 2 + (robot.y - ancienne_position[1]) ** 2)

    # Calculer le temps écoulé
    temps_actuel = pygame.time.get_ticks() / 1000  # Temps actuel en secondes
    delta = temps_actuel - ancien_temps  # Temps écoulé entre deux frames

    # Calculer la vitesse
    if delta > 0:
        return distance_parcourue / delta
    return 0  # Retourner 0 si delta n'est pas supérieur à 0
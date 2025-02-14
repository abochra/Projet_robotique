import pygame
import math
from .classes import *



def compteur_de_vitesse(robot, ancienne_position, ancien_temps):
    """Calculer la vitesse du robot.
    :robot: l'objet dont on étudie la vitesse
    :ancienne_position: coordonnées (x,y) de la position antérieure du robot
    :ancien_temps: temps associé à l'ancienne position du robot 
    """
    # Calculer la distance parcourue

    distance = math.sqrt((robot.x - ancienne_position[0]) ** 2 + (robot.y - ancienne_position[1]) ** 2)
    temps_actuel = pygame.time.get_ticks() / 1000
    delta = temps_actuel - ancien_temps
    if delta > 0:
        return distance / delta
    return 0

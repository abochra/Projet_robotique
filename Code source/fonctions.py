import pygame
import math
from simulation import obstacle_trouve

def afficher_obstacle(screen, liste):
    """
    Affiche les obstacles de la liste sur la surface fournie.
    """
    for obs in liste:
        if obs.categorie == 'C':
            pygame.draw.rect(screen, (0, 255, 0),
                             pygame.Rect(obs.centre[0] - obs.cote // 2,
                                         obs.centre[1] - obs.cote // 2,
                                         obs.cote, obs.cote))
        elif obs.categorie == 'O':
            pygame.draw.circle(screen, (0, 255, 0), (obs.centre[0], obs.centre[1]), obs.cote)
        elif obs.categorie == 'R':
            pygame.draw.rect(screen, (0, 255, 0),
                             pygame.Rect(obs.centre[0] - obs.cote // 2,
                                         obs.centre[1] - obs.cote_r // 2,
                                         obs.cote, obs.cote_r))

def tracer_carre(screen, robot, cote, environnement, liste):
    """
    Fait tracer au robot un carré de côté 'cote'.
    Le robot se déplace par petits incréments et actualise l'affichage.
    Si le robot rencontre un obstacle ou sort des limites, le tracé est interrompu.
    """
    for _ in range(4):
        distance_parcourue = 0
        while distance_parcourue < cote:
            pas = robot.vitesse_roue_gauche  # On utilise la vitesse de la roue comme pas de déplacement
            next_x = robot.x + pas * math.cos(math.radians(robot.orientation))
            next_y = robot.y - pas * math.sin(math.radians(robot.orientation))
            if environnement.hors_limite(next_x, next_y) or obstacle_trouve(next_x, next_y, environnement):
                return
            old_x, old_y = robot.x, robot.y
            robot.x = next_x
            robot.y = next_y
            dx = robot.x - old_x
            dy = robot.y - old_y
            distance_parcourue += math.sqrt(dx ** 2 + dy ** 2)
            screen.fill((255, 255, 255))
            afficher_obstacle(screen, liste)
            pygame.draw.circle(screen, (0, 0, 255), (int(robot.x), int(robot.y)), 10)
            dot_x = robot.x + 15 * math.cos(math.radians(robot.orientation))
            dot_y = robot.y - 15 * math.sin(math.radians(robot.orientation))
            pygame.draw.circle(screen, (255, 0, 0), (int(dot_x), int(dot_y)), 5)
            pygame.display.flip()
            pygame.time.delay(10)
        robot.tourne_a_gauche(90)
        screen.fill((255, 255, 255))
        afficher_obstacle(screen, liste)
        pygame.draw.circle(screen, (0, 0, 255), (int(robot.x), int(robot.y)), 10)
        dot_x = robot.x + 15 * math.cos(math.radians(robot.orientation))
        dot_y = robot.y - 15 * math.sin(math.radians(robot.orientation))
        pygame.draw.circle(screen, (255, 0, 0), (int(dot_x), int(dot_y)), 5)
        pygame.display.flip()
        pygame.time.delay(100)

def compteur_de_vitesse(robot, ancienne_position, ancien_temps):
    """
    Calcule la vitesse du robot (en cm/s) à partir de la distance parcourue
    entre la position précédente et la position actuelle.
    """
    distance = math.sqrt((robot.x - ancienne_position[0]) ** 2 + (robot.y - ancienne_position[1]) ** 2)
    temps_actuel = pygame.time.get_ticks() / 1000
    delta = temps_actuel - ancien_temps
    if delta > 0:
        return distance / delta
    return 0

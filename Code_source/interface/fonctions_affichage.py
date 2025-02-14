import pygame
import math
from ..simulation import Environment, Horloge, Robot, Obstacle

def affichage_infos_sur_interface(screen, environment, robot, horloge, vitesse_global, distance, vitesses):
    """Affichage des informations nécessaires sur l'interface graphique
    :screen: la surface sur laquelle afficher
    :environment: l'environnement sur lequel évolue le robot
    :robot: le robot qu'on étudie
    :horloge: horloge de la simulation
    :vitesse_global: vitesse globale du robot
    :distance: distance entre le robot et
    :vitesses: (couple) vitesse de la roue gauche et droite
    """
    vitesseG, vitesseD = vitesses
    font = pygame.font.Font(None, 36)
    speed_text = font.render(f"Speed: {vitesse_global:.2f} cm/s", True, (0, 0, 0))
    screen.blit(speed_text, (10, 50))
    seconds, milliseconds = horloge.get_temps_ecoule()
    timer_text = font.render(f"{seconds}.{milliseconds:03d}", True, (0, 0, 0))
    screen.blit(timer_text, (10, 10))
    distance_text = font.render(f"Distance: {distance:.2f} cm", True, (0, 0, 0))
    screen.blit(distance_text, (10, 120))
    roue_gauche_text = font.render(f"Vitesse roue gauche: {vitesseG}", True, (0, 0, 0))
    screen.blit(roue_gauche_text, (10, 150))
    roue_droite_text = font.render(f"Vitesse roue droite: {vitesseD}", True, (0, 0, 0))
    screen.blit(roue_droite_text, (10, 180))
    if environment.detecter_approche_obstacle(robot):
        warning_text = font.render("Attention : Proche d'un obstacle !", True, (255, 0, 0))
        screen.blit(warning_text, (10, 210))

    pygame.display.flip()


def affichage_roues_robot_sur_interface(screen, robot, wheel):
    """Affichage des roues du robot sur l'interface graphique
    :screen: la surface sur laquelle afficher
    :robot: le robot qu'on étudie
    :wheel: (triplet) informations sur les roues du robot que l'on veut afficher
    """
    # Dessin des roues (petits rectangles verts)
    wheel_width, wheel_height, wheel_offset = wheel
    angle_rad = math.radians(robot.orientation)
    left_wheel_x = robot.x - wheel_offset * math.sin(angle_rad)
    left_wheel_y = robot.y - wheel_offset * math.cos(angle_rad)
    right_wheel_x = robot.x + wheel_offset * math.sin(angle_rad)
    right_wheel_y = robot.y + wheel_offset * math.cos(angle_rad)
    pygame.draw.rect(screen, (0, 255, 0),
                     (left_wheel_x - wheel_width//2, left_wheel_y - wheel_height//2, wheel_width, wheel_height))
    pygame.draw.rect(screen, (0, 255, 0),
                     (right_wheel_x - wheel_width//2, right_wheel_y - wheel_height//2, wheel_width, wheel_height))

def affichage_robot_sur_interface(screen, robot):
    """Affichage du robot sur l'interface graphique
    :screen: la surface sur laquelle afficher
    :robot: le robot qu'on affiche
    """
    # Dessin du robot (cercle bleu)
    pygame.draw.circle(screen, (0, 0, 255), (int(robot.x), int(robot.y)), 10)
    # Dessin de la face avant (point rouge)
    dot_x = robot.x + 15 * math.cos(math.radians(robot.orientation))
    dot_y = robot.y - 15 * math.sin(math.radians(robot.orientation))
    pygame.draw.circle(screen, (255, 0, 0), (int(dot_x), int(dot_y)), 5)


def affichage_obstacle_sur_interface(screen, liste):
    """Affiche sur l'interface graphique de Pygame les obstacles que le robot devra contourner.
    Les obstacles peuvent être des cercles (obs.categorie == 'O'), des carrés (obs.categorie == 'C') ou des rectangles (obs.categorie == 'R').
    :screen: la surface sur laquelle afficher les obstacles
    :list: la liste d'obstacles à afficher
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
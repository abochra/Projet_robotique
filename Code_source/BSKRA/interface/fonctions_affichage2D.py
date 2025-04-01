import pygame
import math

def affichage_infos_sur_interface(screen, environment, robot, horloge, vitesse_global, vitesses):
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
   # speed_text = font.render(f"Speed: {vitesse_global:.2f} cm/s", True, (0, 0, 0)) Pas fonctionnelle a retravaillé
   # screen.blit(speed_text, (10, 50))
    seconds, milliseconds = horloge.get_temps_ecoule()
    timer_text = font.render(f"{seconds}.{milliseconds:03d}", True, (0, 0, 0))
    screen.blit(timer_text, (10, 10))
    #distance_text = font.render(f"Distance: {distance:.2f} cm", True, (0, 0, 0))
    #screen.blit(distance_text, (10, 120))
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

def affichage_robot_sur_interface(screen, robot, environment):
    """Affichage du robot sur l'interface graphique
    :screen: la surface sur laquelle afficher
    :robot: le robot qu'on affiche
    :environment: l'environnement dans lequel évolue le robot
    """
    # Dessin du robot (cercle bleu)
    pygame.draw.circle(screen, (0, 0, 255), (int(robot.x), int(robot.y)), 23.4)
    # Dessin de la face avant (point rouge)
    dot_x = robot.x + 28.4 * math.cos(math.radians(robot.orientation))
    dot_y = robot.y - 28.4 * math.sin(math.radians(robot.orientation))
    pygame.draw.circle(screen, (255, 0, 0), (int(dot_x), int(dot_y)), 11.7)
    # Dessin des roues
    affichage_roues_robot_sur_interface(screen, robot, (10, 5, 28.4))  # Largeur, hauteur et décalage des roues
    # Dessin du capteur de distance (ligne rouge)
    capteur_distance = robot.capteur
    obs_x, obs_y, distance = capteur_distance.detecter_obstacle(environment, max_distance=200, step=5)
    if distance is not None:
        pygame.draw.line(screen, (255, 0, 0), (int(robot.x), int(robot.y)), (int(obs_x), int(obs_y)), 2)


def affichage_obstacle_sur_interface(screen, liste):
    """Affiche sur l'interface graphique de Pygame les obstacles que le robot devra contourner."""
    for obs in liste:
        if obs.categorie == 'C':  # Carré
            pygame.draw.rect(screen, (0, 255, 0),
                             pygame.Rect(obs.centre[0] - obs.cote // 2,
                                         obs.centre[1] - obs.cote // 2,
                                         obs.cote, obs.cote))
        elif obs.categorie == 'O':  # Cercle
            pygame.draw.circle(screen, (0, 255, 0), (int(obs.centre[0]), int(obs.centre[1])), int(obs.cote))
        elif obs.categorie == 'R':  # Rectangle
            rect = pygame.Rect(
                int(obs.centre[0] - obs.cote / 2),
                int(obs.centre[1] - obs.cote_r / 2),
                int(obs.cote),
                int(obs.cote_r)
            )
            pygame.draw.rect(screen, (0, 255, 0), rect)

def update(screen, environment, robot, horloge):
    """Met à jour l'affichage graphique en fonction de l'état du robot et de l'environnement."""
    screen.fill((255, 255, 255))  # Efface l'écran
    affichage_robot_sur_interface(screen, robot, environment)
    affichage_obstacle_sur_interface(screen, environment.liste_obs)
    horloge.update(60)  # Limite à 60 FPS
    pygame.display.update()  # Met à jour l'affichage


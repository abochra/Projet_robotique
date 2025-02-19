import pygame
import math
from ..simulation import Environment, Horloge, Robot, Obstacle, CapteurDistance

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
            

def tracer_carre_sur_interface(screen, robot, cote, environnement, liste):
    """Fonction pour que le robot trace un carré sur l'interface graphique.
    Elle prend en paramètre la surface de l'interface graphique, le robot, la taille du carré (cote), l'environnement, la liste des obstacles.
    :screen: la surface sur laquelle le robot va tracer un carré
    :robot: l'objet qui va tracer le carré
    :cote: le côté du carré à tracer
    :environnement: l'environnement dans lequel est le robot
    :liste: la liste d'obstacles à afficher
    """

    for _ in range(4):
        distance_parcourue = 0
        while distance_parcourue < cote:
            pas = robot.vitesse_roue_gauche  # On utilise la vitesse de la roue comme pas de déplacement
            next_x = robot.x + pas * math.cos(math.radians(robot.orientation))
            next_y = robot.y - pas * math.sin(math.radians(robot.orientation))
            if environnement.hors_limite(next_x, next_y) or environnement.obstacle_trouve(next_x, next_y):
                return
            old_x, old_y = robot.x, robot.y
            robot.x = next_x
            robot.y = next_y
            dx = robot.x - old_x
            dy = robot.y - old_y
            distance_parcourue += math.sqrt(dx ** 2 + dy ** 2)
            screen.fill((255, 255, 255))
            affichage_obstacle_sur_interface(screen, liste)
            pygame.draw.circle(screen, (0, 0, 255), (int(robot.x), int(robot.y)), 10)
            dot_x = robot.x + 15 * math.cos(math.radians(robot.orientation))
            dot_y = robot.y - 15 * math.sin(math.radians(robot.orientation))
            pygame.draw.circle(screen, (255, 0, 0), (int(dot_x), int(dot_y)), 5)
            pygame.display.flip()
            pygame.time.delay(10)
        robot.tourne_a_gauche(90)
        screen.fill((255, 255, 255))
        affichage_obstacle_sur_interface(screen, liste)
        pygame.draw.circle(screen, (0, 0, 255), (int(robot.x), int(robot.y)), 10)
        dot_x = robot.x + 15 * math.cos(math.radians(robot.orientation))
        dot_y = robot.y - 15 * math.sin(math.radians(robot.orientation))
        pygame.draw.circle(screen, (255, 0, 0), (int(dot_x), int(dot_y)), 5)
        pygame.display.flip()
        pygame.time.delay(100)


def update(screen, environment, robot, horloge):
    """Met à jour l'affichage graphique en fonction de l'état du robot et de l'environnement."""
    
    # Sauvegarder l'ancienne position du robot
   #ancienne_position = (robot.x, robot.y)
    # Récupérer le temps écoulé en secondes via l'horloge (on prend la première valeur du tuple)
   # ancien_temps, _ = horloge.get_temps_ecoule()

    # Mettre à jour la position du robot
    #new_position = robot.calcule_new_coor()
    #robot.x, robot.y = new_position

    # Calculer la vitesse globale du robot
   # vitesse_global = robot.compteur_de_vitesse(ancienne_position, ancien_temps)
    #vitesses = (robot.vitesse_roue_gauche, robot.vitesse_roue_droite)


    screen.fill((255, 255, 255))
    affichage_robot_sur_interface(screen, robot)
    affichage_obstacle_sur_interface(screen, environment.liste_obs)

    # Afficher les informations (toujours redessinées pour actualiser le timer, etc.)
    #affichage_infos_sur_interface(screen, environment, robot, horloge, vitesse_global, vitesses)
    
    # Utiliser  horloge pour limiter le rafraîchissement à 60 FPS
    horloge.actualiser_affichage(60)
    
    # Mettre à jour uniquement les zones modifiées
    pygame.display.update()


import pygame
import math
from simulation import *
from fonctions_affichage import affichage_infos_sur_interface, affichage_roues_robot_sur_interface

movement_speed = variables_globales.movement_speed
rotation_speed = variables_globales.rotation_speed
robot = variables_globales.robot
environment = variables_globales.environment
obstacles = variables_globales.obstacles
horloge = variables_globales.horloge
ancien_temps = variables_globales.ancien_temps
ancienne_position = variables_globales.ancienne_position
vitesseG = variables_globales.vitesseG
vitesseD = variables_globales.vitesseD

pygame.init()

# Initialisation de la fenêtre
screen = pygame.display.set_mode((0,0), pygame.FULLSCREEN)
pygame.display.set_caption("Simulation de Robot")

robot.vitesse_roue_gauche = movement_speed * (1 / 60)
robot.vitesse_roue_droite = movement_speed * (1 / 60)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    

    new_x, new_y = robot.calcule_new_coor()
    # Avance en fonction de la vitesse
    if not environment.hors_limite(new_x, new_y) and environment.obstacle_trouve(new_x, new_y) == 0:
         robot.aller_en_avant()

    keys = pygame.key.get_pressed()
    # Gestion des mouvements
    if keys[pygame.K_c]:
        tracer_carre(screen, robot, 100, environment, obstacles)

    # Modification de la vitesse de la roue gauche
    if keys[pygame.K_a]:
        pygame.time.delay(100) #pour améliorer la précision 
        if vitesseG == 1:
            robot.vitesse_roue_gauche = 0
            vitesseG = 0
        else:
            robot.vitesse_roue_gauche = movement_speed * (1 / 60)
            vitesseG = 1
    # Modification de la vitesse de la roue droite
    if keys[pygame.K_z]:
        pygame.time.delay(100) #pour améliorer la pécision 
        if vitesseD == 1:
            robot.vitesse_roue_droite = 0
            vitesseD = 0
        else:
            robot.vitesse_roue_droite = movement_speed * (1 / 60)
            vitesseD = 1
    if keys[pygame.K_q]:
        running = False

    # Calcul de la vitesse globale du robot
    vitesse_global = compteur_de_vitesse(robot, ancienne_position, ancien_temps)

    # Rafraîchissement de l'affichage
    screen.fill((255, 255, 255))
    afficher_obstacle(screen, obstacles)
    
    # Dessin du robot (cercle bleu)
    pygame.draw.circle(screen, (0, 0, 255), (int(robot.x), int(robot.y)), 10)
    # Dessin de la face avant (point rouge)
    dot_x = robot.x + 15 * math.cos(math.radians(robot.orientation))
    dot_y = robot.y - 15 * math.sin(math.radians(robot.orientation))
    pygame.draw.circle(screen, (255, 0, 0), (int(dot_x), int(dot_y)), 5)
    
    # Dessin des roues (petits rectangles verts)
    affichage_roues_robot_sur_interface(screen, robot)
    
    # Utiliser le capteur de distance intégré au robot
    obs_x, obs_y, distance = robot.capteur.detecter_obstacle(environment)
    pygame.draw.line(screen, (255, 0, 0), (robot.x, robot.y), (obs_x, obs_y), 2)

    # Affichage des informations
    affichage_infos_sur_interface(screen, environment, robot, horloge, vitesse_global, distance, (vitesseG, vitesseD))

    # Mise à jour pour le calcul de vitesse
    ancienne_position = (robot.x, robot.y)
    ancien_temps = pygame.time.get_ticks() / 1000

    horloge.actualiser_affichage(60)

pygame.quit()

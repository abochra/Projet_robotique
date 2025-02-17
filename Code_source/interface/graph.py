import pygame
import math
from .fonctions_affichage import tracer_carre_sur_interface, update
from ..simulation import movement_speed, vitesseD, vitesseG, robot, environment, obstacles, horloge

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
        tracer_carre_sur_interface(screen, robot, 100, environment, obstacles)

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

    
    
    update(screen, environment, robot, horloge)  # Appeler la fonction update


pygame.quit()

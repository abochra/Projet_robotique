import pygame
import math
import time
from simulation import Robot, Environment, Obstacle, Horloge
from fonctions import *  # Importer toutes les fonctions nécessaires

# Initialisation de Pygame
pygame.init()

# Dimensions de la fenêtre
screen = pygame.display.set_mode((0,0), pygame.FULLSCREEN)
pygame.display.set_caption("Simulation de Robot")

# Création de l'environnement et du robot
robot = Robot(400, 300)  # Position initiale du robot
obstacles = [Obstacle((500,600), 35, 'C'), Obstacle((800,300), 40, 'R', 20), Obstacle((400,400), 50, 'O')]
environment = Environment(1000, 1000,obstacles)  # Dimensions de l'environnement
horloge = Horloge()
ancien_temps = pygame.time.get_ticks() / 1000  # Enregistrer le temps initial

# Boucle de jeu
running = True
ancienne_position = (robot.x, robot.y)
# Gestion des mouvements
movement_speed = 300  # vitesse deplacement en cm/s
rotation_speed = 10  # vitesse rotation
vitesseD=1 #vitesse de roue droite
vitesseG=1 #vitesse de roue gauche

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False



    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP]:
        robot.aller_en_avant(environment)  # avancer

    # Calculer la vitesse avec la fonction compteur_de_vitesse
    compteur_vitesse = compteur_de_vitesse(robot, ancienne_position, ancien_temps)

    if keys[pygame.K_LEFT]:
        robot.tourne_a_gauche(rotation_speed)  # Rotation gauche (diminuer orientation)
    if keys[pygame.K_RIGHT]:
        robot.tourne_a_droite(rotation_speed)  # Rotation droite (augmenter orientation)
    if keys[pygame.K_c]:
        tracer_carre(screen, robot, 100, environment, obstacles)
    if keys[pygame.K_a]:
        #change entre vitesse 1 et 2 il faut appuyer vite
        if robot.vitesse_roue_gauche == movement_speed * (1 / 60):
            robot.vitesse_roue_gauche=0 * (1 / 60)
            vitesseG=0
        else:
            robot.vitesse_roue_gauche = movement_speed * (1 / 60)
            vitesseG=1
    if keys[pygame.K_z]:
        #change entre vitesse 1 et 2 il faut appuyer vite
        if robot.vitesse_roue_droite == movement_speed * (1 / 60):
            robot.vitesse_roue_droite= 0 * (1 / 60)
            vitesseD=0
        else:
            robot.vitesse_roue_droite= movement_speed* (1 / 60)
            vitesseD=1
    # Quitter pygame
    if keys[pygame.K_q]:
        running = False

    # Effacer l'écran
    screen.fill((255, 255, 255))  # Remplir l'écran de blanc
    afficher_obstacle(screen, obstacles)

    # Dessiner le robot
    pygame.draw.circle(screen, (0, 0, 255), (int(robot.x), int(robot.y)), 10)  # Robot en bleue

    # Calculer la face avant du robot
    dot_x = robot.x + 15 * math.cos(math.radians(robot.orientation))
    dot_y = robot.y - 15 * math.sin(math.radians(robot.orientation))

    # Dessiner devant robot
    pygame.draw.circle(screen, (255, 0, 0), (int(dot_x), int(dot_y)), 5)  # Point rouge devant le robot

    # Afficher la vitesse
    font = pygame.font.Font(None, 36)  # Créer la police
    compteur_vitesse_text = font.render(f"Speed: {compteur_vitesse:.2f} cm/s", True, (0, 0, 0))  # Affichage de la vitesse
    screen.blit(compteur_vitesse_text, (10, 50))  # Dessiner la vitesse en haut à gauche

    seconds, milliseconds = horloge.temps_passé()  # Avoir le temps passé en secondes et en millisecondes

    timer_text = font.render(f"{seconds}.{milliseconds:02d}", True, (0, 0, 0))  # Afficher le temps écoulé
    screen.blit(timer_text, (10, 10))  # Dessiner temps en haut à gauche

    roue_droite_text = font.render(f"vitesse roue droite: "+ str(vitesseD), True, (0, 0, 0))  # Afficher vitesse roue droite
    screen.blit(roue_droite_text, (10, 80))  # Dessiner temps en haut à gauche

    roue_gauche_text = font.render(f"vitesse roue gauche: "+ str(vitesseG), True, (0, 0, 0))  # Afficher vitesse roue gauche
    screen.blit(roue_gauche_text, (10, 100))  # Dessiner temps en haut à gauche

    ancienne_position = (robot.x, robot.y)  # Mettre à jour la position du robot
    ancien_temps = pygame.time.get_ticks() / 1000  # Mettre à jour ancien_temps

    # Mettre à jour l'affichage
    pygame.display.flip()

    # Limiter à 60 images par seconde
    horloge.tick(60)

# Quitter Pygame
pygame.quit()

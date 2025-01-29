import pygame
import math
import time
from simulation import Robot, Environment, Obstacle

# Initialisation de Pygame
pygame.init()
                     
# Dimensions de la fenêtre
screen = pygame.display.set_mode((1000, 1000))
pygame.display.set_caption("Simulation de Robot")

# Création de l'environnement et du robot
environment = Environment(1000, 1000)  # Dimensions de l'environnement
robot = Robot(400, 300)  # Position initiale du robot
obstacles = [Obstacle((500,600), 35, 'C'), Obstacle((800,300), 40, 'R', 20), Obstacle((400,400), 50, 'O')]


# Boucle de jeu
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
    #Affichage des obstacles 
    def afficher_obstacle(list):
        for obs in list:
            if obs.categorie == 'C':  #Si l'obstacle est un carré
                pygame.draw.rect(screen,(0,255,0), pygame.Rect(obs.centre[0] - obs.cote//2, obs.centre[1] - obs.cote//2, obs.cote, obs.cote))
                #Pygame.Rect(left,top, width, height) 
            if obs.categorie == 'O':  #Si l'obstacle est un cercle
                pygame.draw.circle(screen, (0,255,0), (obs.centre[0], obs.centre[1]), obs.cote)

            if obs.categorie == 'R':  #Si l'obstacle est un rectangle
                pygame.draw.rect(screen, (0,255,0), pygame.Rect(obs.centre[0] - obs.cote//2, obs.centre[1] - obs.cote_r//2, obs.cote, obs.cote_r))

    def tracer_carre(Robot, cote, environnement, speed):
        side_length = 0
        for _ in range(4):  # Le robot trace 4 côtés du carré
            dot_x=robot.x
            dot_y=robot.y
            if environnement.hors_limite(dot_x, dot_y):
                return
            while side_length < cote:
                if environnement.hors_limite(dot_x, dot_y):
                    return
                Robot.aller_en_avant(environment, speed)  # Déplace le robot en avant
                side_length += speed
                screen.fill((255, 255, 255))
                afficher_obstacle(obstacles)
                pygame.draw.circle(screen, (0, 0, 255), (int(robot.x), int(robot.y)), 10)
                dot_x = robot.x + 15 * math.cos(math.radians(robot.orientation))
                dot_y = robot.y - 15 * math.sin(math.radians(robot.orientation))
                pygame.draw.circle(screen, (255, 0, 0), (int(dot_x), int(dot_y)), 5)
    		
                pygame.display.flip()  # Ajouter la distance parcourue
            Robot.tourne_a_droite(90)  # Après chaque côté, tourner de 90°
            side_length = 0  # Réinitialiser la distance pour le côté suivant
            
            screen.fill((255, 255, 255))
            pygame.draw.circle(screen, (0, 0, 255), (int(robot.x), int(robot.y)), 10)
            dot_x = robot.x + 15 * math.cos(math.radians(robot.orientation))
            dot_y = robot.y - 15 * math.sin(math.radians(robot.orientation))
            pygame.draw.circle(screen, (255, 0, 0), (int(dot_x), int(dot_y)), 5)
            pygame.display.flip()
            
    # Gestion des mouvements
    
    movement_speed = 1  # vitesse deplacement
    rotation_speed = 1  # vitesse rotation

    # Gestion des mouvements
    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP]:
        robot.aller_en_avant(environment, movement_speed)  # avancer
    if keys[pygame.K_LEFT]:
        robot.tourne_a_gauche(movement_speed) # Rotation gauche (diminuer orientation)
    if keys[pygame.K_RIGHT]:
        robot.tourne_a_droite(movement_speed)  # Rotation droite (augmenter orientation)
    if keys[pygame.K_c]:
        tracer_carre(robot, 200, environment, 1)
        
    # Quitter pygame
    if keys[pygame.K_q]:
        running =False

    # Effacer l'écran
    screen.fill((255, 255, 255))  # Remplir l'écran de blanc
    afficher_obstacle(obstacles)
    # dessiner robot
    pygame.draw.circle(screen, (0, 0, 255), (int(robot.x), int(robot.y)), 10)  # Robot in blue
    
    # calculer face avant du robot
    dot_x = robot.x + 15 * math.cos(math.radians(robot.orientation))
    dot_y = robot.y - 15 * math.sin(math.radians(robot.orientation))

    # dessiner devant robot
    pygame.draw.circle(screen, (255, 0, 0), (int(dot_x), int(dot_y)), 5)  # Red dot at the front

    # Mettre à jour l'affichage
    pygame.display.flip()

# Quitter Pygame
pygame.quit()

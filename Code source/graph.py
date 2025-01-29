import pygame
import math
import time
from simulation import Robot, Environment, Obstacle, Horloge
from fonctions import *

# Initialisation de Pygame
pygame.init()
                     
# Dimensions de la fenêtre
screen = pygame.display.set_mode((1000, 1000))
pygame.display.set_caption("Simulation de Robot")

# Création de l'environnement et du robot
environment = Environment(1000, 1000)  # Dimensions de l'environnement
robot = Robot(400, 300)  # Position initiale du robot
obstacles = [Obstacle((500,600), 35, 'C'), Obstacle((800,300), 40, 'R', 20), Obstacle((400,400), 50, 'O')]
horloge = Horloge()

# Boucle de jeu
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
            
    # Gestion des mouvements
    
    movement_speed = 1  # vitesse deplacement
    rotation_speed = 1  # vitesse rotation

    # Gestion des mouvements
    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP]:
        robot.aller_en_avant(environment)  # avancer
    if keys[pygame.K_LEFT]:
        robot.tourne_a_gauche(rotation_speed) # Rotation gauche (diminuer orientation)
    if keys[pygame.K_RIGHT]:
        robot.tourne_a_droite(rotation_speed)  # Rotation droite (augmenter orientation)
    if keys[pygame.K_c]:
        tracer_carre(screen, robot, 50, environment, obstacles)
        
    # Quitter pygame
    if keys[pygame.K_q]:
        running =False

    # Effacer l'écran
    screen.fill((255, 255, 255))  # Remplir l'écran de blanc
    afficher_obstacle(screen, obstacles)
    # dessiner robot
    pygame.draw.circle(screen, (0, 0, 255), (int(robot.x), int(robot.y)), 10)  # Robot in blue
    
    # calculer face avant du robot
    dot_x = robot.x + 15 * math.cos(math.radians(robot.orientation))
    dot_y = robot.y - 15 * math.sin(math.radians(robot.orientation))

    # dessiner devant robot
    pygame.draw.circle(screen, (255, 0, 0), (int(dot_x), int(dot_y)), 5)  # Red dot at the front

    seconds, milliseconds = horloge.temps_passé()  # Get elapsed time in seconds and milliseconds

    font = pygame.font.Font(None, 36)  # Create a font object
    timer_text = font.render(f"{seconds}.{milliseconds:02d}", True, (0, 0, 0))  # Render the timer text
    screen.blit(timer_text, (10, 10))  # Draw the timer at the top-left corner

    # Mettre à jour l'affichage
    pygame.display.flip()

# Quitter Pygame
pygame.quit()

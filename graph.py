import pygame
import math

from simulation import Robot, Environment

# Initialisation de Pygame
pygame.init()

# Dimensions de la fenêtre
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Simulation de Robot")

# Création de l'environnement et du robot
environment = Environment(800, 600)  # Dimensions de l'environnement
robot = Robot(400, 300)  # Position initiale du robot

# Boucle de jeu
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Gestion des mouvements
    
    movement_speed = 0.2  # vitesse deplacement
    rotation_speed = 0.2  # vitesse rotation

    # Gestion des mouvements
    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP]:
        robot.aller_en_avant(environment, movement_speed)  # avancer
    if keys[pygame.K_LEFT]:
        robot.orientation -= rotation_speed  # Rotation gauche (diminuer orientation)
    if keys[pygame.K_RIGHT]:
        robot.orientation += rotation_speed  # Rotation droite (augmenter orientation)

    # Effacer l'écran
    screen.fill((255, 255, 255))  # Remplir l'écran de blanc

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

import pygame
import math
from simulation import Robot, Environment, Obstacle, Horloge
from fonctions import afficher_obstacle, tracer_carre, compteur_de_vitesse

pygame.init()

# Initialisation de la fenêtre
screen = pygame.display.set_mode((0,0), pygame.FULLSCREEN)
pygame.display.set_caption("Simulation de Robot")

# Création de l'environnement, du robot et des obstacles
obstacles = [
    Obstacle((500, 600), 35, 'C'),
    Obstacle((800, 300), 40, 'R', 20),
    Obstacle((400, 400), 50, 'O')
]
environment = Environment(1000, 1000, obstacles)
robot = Robot(400, 300)
horloge = Horloge()
ancien_temps = pygame.time.get_ticks() / 1000
ancienne_position = (robot.x, robot.y)

# Variables de contrôle
movement_speed = 450   # en cm/s
rotation_speed = 10    # en degrés
vitesseG = 1           # état de la roue gauche (1 = active, 0 = arrêt)
vitesseD = 1           # état de la roue droite

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    keys = pygame.key.get_pressed()

    # Gestion des mouvements
    if keys[pygame.K_UP]:
        robot.vitesse_roue_gauche = movement_speed * (1 / 60) if vitesseG else 0
        robot.vitesse_roue_droite = movement_speed * (1 / 60) if vitesseD else 0
        robot.aller_en_avant(environment)
    if keys[pygame.K_LEFT]:
        robot.tourne_a_gauche(rotation_speed)
    if keys[pygame.K_RIGHT]:
        robot.tourne_a_droite(rotation_speed)
    if keys[pygame.K_c]:
        tracer_carre(screen, robot, 100, environment, obstacles)

    if keys[pygame.K_DOWN]:  # flèche bas pour aller en arrière
        robot.vitesse_roue_gauche = movement_speed * (1 / 60) if vitesseG else 0
        robot.vitesse_roue_droite = movement_speed * (1 / 60) if vitesseD else 0
        robot.aller_en_arriere(environment)  # Appel de la méthode pour aller en arrière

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
    wheel_width, wheel_height = 4, 10
    wheel_offset = 10
    angle_rad = math.radians(robot.orientation)
    left_wheel_x = robot.x - wheel_offset * math.sin(angle_rad)
    left_wheel_y = robot.y - wheel_offset * math.cos(angle_rad)
    right_wheel_x = robot.x + wheel_offset * math.sin(angle_rad)
    right_wheel_y = robot.y + wheel_offset * math.cos(angle_rad)
    pygame.draw.rect(screen, (0, 255, 0),
                     (left_wheel_x - wheel_width//2, left_wheel_y - wheel_height//2, wheel_width, wheel_height))
    pygame.draw.rect(screen, (0, 255, 0),
                     (right_wheel_x - wheel_width//2, right_wheel_y - wheel_height//2, wheel_width, wheel_height))
    
    # Utiliser le capteur de distance intégré au robot
    obs_x, obs_y, distance = robot.detecter_obstacle(environment)
    pygame.draw.line(screen, (255, 0, 0), (robot.x, robot.y), (obs_x, obs_y), 2)

    # Affichage des informations
    font = pygame.font.Font(None, 36)
    speed_text = font.render(f"Speed: {vitesse_global:.2f} cm/s", True, (0, 0, 0))
    screen.blit(speed_text, (10, 50))
    seconds, milliseconds = horloge.get_temps_ecoule()
    timer_text = font.render(f"{seconds}.{milliseconds:03f}", True, (0, 0, 0))
    screen.blit(timer_text, (10, 10))
    distance_text = font.render(f"Distance: {distance:.2f} cm", True, (0, 0, 0))
    screen.blit(distance_text, (10, 120))
    roue_gauche_text = font.render(f"vitesse roue gauche: {vitesseG}", True, (0, 0, 0))
    screen.blit(roue_gauche_text, (10, 150))
    roue_droite_text = font.render(f"vitesse roue droite: {vitesseD}", True, (0, 0, 0))
    screen.blit(roue_droite_text, (10, 180))

    pygame.display.flip()

    # Mise à jour pour le calcul de vitesse
    ancienne_position = (robot.x, robot.y)
    ancien_temps = pygame.time.get_ticks() / 1000

    horloge.actualiser_affichage(60)

pygame.quit()

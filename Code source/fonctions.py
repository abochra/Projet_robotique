import pygame
import math
from simulation import obstacle_trouve

def afficher_obstacle(screen, liste):
    """Affiche les obstacles sur la surface fournie."""
    for obs in liste:
        if obs.categorie == 'C':
            pygame.draw.rect(screen, (0,255,0),
                             pygame.Rect(obs.centre[0] - obs.cote//2, obs.centre[1] - obs.cote//2, obs.cote, obs.cote))
        elif obs.categorie == 'O':
            pygame.draw.circle(screen, (0,255,0), (obs.centre[0], obs.centre[1]), obs.cote)
        elif obs.categorie == 'R':
            pygame.draw.rect(screen, (0,255,0),
                             pygame.Rect(obs.centre[0] - obs.cote//2, obs.centre[1] - obs.cote_r//2, obs.cote, obs.cote_r))

def tracer_carre(screen, robot, cote, environnement, liste):
    """
    Fait tracer au robot un carré de côté 'cote'. 
    Le robot se déplace par petits incréments afin d'actualiser l'affichage à chaque pas.
    Si le robot rencontre un obstacle ou sort des limites, le tracé du carré est interrompu.
    """
    for _ in range(4):  # Pour chacun des 4 côtés du carré
        distance_parcourue = 0
        while distance_parcourue < cote:
            # Calculer le pas à effectuer (ici, on utilise la vitesse de la roue gauche comme distance minimale)
            pas = robot.vitesse_roue_gauche  
            # Calculer la position suivante
            next_x = robot.x + pas * math.cos(math.radians(robot.orientation))
            next_y = robot.y - pas * math.sin(math.radians(robot.orientation))
            
            # Si la position suivante est hors limite ou se trouve dans un obstacle, on arrête le tracé
            if environnement.hors_limite(next_x, next_y) or obstacle_trouve(next_x, next_y, environnement):
                return
            
            # Sauvegarder la position actuelle pour mesurer le déplacement
            old_x, old_y = robot.x, robot.y
            # Avancer le robot d'un petit pas
            robot.x = next_x
            robot.y = next_y
            
            # Calcul de la distance parcourue pour ce pas
            dx = robot.x - old_x
            dy = robot.y - old_y
            distance_parcourue += math.sqrt(dx**2 + dy**2)
            
            # Actualiser l'affichage
            screen.fill((255, 255, 255))
            # Afficher les obstacles
            from fonctions import afficher_obstacle  # Assurez-vous que cette fonction est accessible
            afficher_obstacle(screen, liste)
            # Dessiner le robot (cercle bleu)
            pygame.draw.circle(screen, (0, 0, 255), (int(robot.x), int(robot.y)), 10)
            # Dessiner le point indiquant la face avant (point rouge)
            dot_x = robot.x + 15 * math.cos(math.radians(robot.orientation))
            dot_y = robot.y - 15 * math.sin(math.radians(robot.orientation))
            pygame.draw.circle(screen, (255, 0, 0), (int(dot_x), int(dot_y)), 5)
            pygame.display.flip()
            pygame.time.delay(10)
        
        # À la fin du côté, faire tourner le robot de 90° à gauche
        robot.tourne_a_gauche(90)
        # Actualiser l'affichage après rotation
        screen.fill((255, 255, 255))
        afficher_obstacle(screen, liste)
        pygame.draw.circle(screen, (0, 0, 255), (int(robot.x), int(robot.y)), 10)
        dot_x = robot.x + 15 * math.cos(math.radians(robot.orientation))
        dot_y = robot.y - 15 * math.sin(math.radians(robot.orientation))
        pygame.draw.circle(screen, (255, 0, 0), (int(dot_x), int(dot_y)), 5)
        pygame.display.flip()
        pygame.time.delay(100)



def compteur_de_vitesse(robot, ancienne_position, ancien_temps):
    """Calcule la vitesse du robot (en cm/s) depuis la dernière mesure."""
    distance_parcourue = math.sqrt((robot.x - ancienne_position[0])**2 + (robot.y - ancienne_position[1])**2)
    temps_actuel = pygame.time.get_ticks() / 1000
    delta = temps_actuel - ancien_temps
    if delta > 0:
        return distance_parcourue / delta
    return 0

def detecter_obstacle(robot, environment):
    """Parcourt une ligne devant le robot et retourne le point de contact avec un obstacle ou la limite."""
    max_distance = 200  # distance maximale en cm
    step = 5           # incrément en cm
    for d in range(0, max_distance, step):
        check_x = robot.x + d * math.cos(math.radians(robot.orientation))
        check_y = robot.y - d * math.sin(math.radians(robot.orientation))
        if environment.hors_limite(check_x, check_y) or obstacle_trouve(check_x, check_y, environment):
            return check_x, check_y, d
    return check_x, check_y, max_distance

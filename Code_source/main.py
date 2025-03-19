import threading
import pygame
import time
from BSKRA.simulation import Environment, Obstacle, Horloge, Robot, Simulateur, Adapter
from BSKRA.controller import Controller
from BSKRA.controller import StrategieBoucle, StrategieSeq
from BSKRA.controller.Controller_StrategiesMouvements import StrategieAvance, StrategieTourne, StrategieArretOb
from BSKRA.interface.fonctions_affichage import update  # Import depuis fonctions_affichage

# --- 1. Initialisation de l'environnement et du robot ---
obstacles = [
    Obstacle((500, 600), 35, 'C'),
    Obstacle((570, 300), 40, 'R', 20),
    Obstacle((400, 400), 50, 'O')
]
environnement = Environment(1000, 1000, obstacles)
robot = Robot(150, 300)
adapter = Adapter(robot, environnement, 5)
horloge = Horloge()

# --- 2. Définition des stratégies ---
# Stratégies de base
avance = StrategieAvance(50, 10, adapter)
tourne = StrategieTourne(90, 5, adapter)

# Stratégie pour tracer un carré

StrategieTraceCarre = StrategieSeq([
    StrategieAvance(10, 10, adapter),
    StrategieTourne(90, 5, adapter),
    StrategieAvance(10, 10, adapter),
    StrategieTourne(90, 5, adapter),
    StrategieAvance(10, 10, adapter),
    StrategieTourne(90, 5, adapter),
    StrategieAvance(10, 10, adapter),
    StrategieTourne(90, 5, adapter)
], adapter)
strategies = [
    StrategieTraceCarre,
    StrategieAvance(10, 10, adapter),
    StrategieArretOb(50, 10, adapter),
    StrategieTourne(90, 5, adapter),
    StrategieTourne(45, 5, adapter),
    StrategieAvance(50, 10, adapter)
]

# --- 3. Création du contrôleur et du simulateur ---
controller = Controller(strategies)
simulation = Simulateur(adapter, controller)

# --- 4. Initialisation de Pygame ---
pygame.init()
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Simulation Robotique")

# --- 5. Fonction pour exécuter la simulation ---
def run_simulation():
    """Exécute la simulation dans une boucle."""
    while running:  # Utilise la variable globale `running` pour arrêter proprement
        simulation.run()
        time.sleep(0.05)  # Pause pour éviter une boucle trop rapide

# --- 6. Lancement de la simulation dans un thread ---
running = True
sim_thread = threading.Thread(target=run_simulation, daemon=True)
sim_thread.start()

# --- 7. Boucle principale de Pygame ---
clock = pygame.time.Clock()
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False  # Arrêter la simulation et fermer la fenêtre

    # Mettre à jour l'affichage
    update(screen, environnement, robot, horloge)

    # Limiter la fréquence d'images
    clock.tick(60)

# --- 8. Arrêt propre de Pygame ---
pygame.quit()
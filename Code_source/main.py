import threading
from BSKRA.simulation import Environment, Obstacle, Horloge, Robot, Simulateur, AdapterSimule
from BSKRA.controller import Controller
from BSKRA.controller.Controller_StrategiesMouvements import StrategieAvance, StrategieTourne, StrategieArretOb
from BSKRA.interface.main2D import Simulation2D  # Import depuis fonctions_affichage

# Création de l'environnement, du robot et des obstacles
obstacles = [
    Obstacle((500, 600), 35, 'C'),
    Obstacle((570, 300), 40, 'R', 20),
    Obstacle((400, 400), 50, 'O')
]
environnement = Environment(1000, 1000, obstacles)
robot = Robot(150, 300)
adapter = AdapterSimule(robot,environnement)
horloge = Horloge()
#StrategieTraceCarre = StrategieBoucle([StrategieSeq([StrategieAvance(30, 10, robot, environnement), StrategieTourne(90, 30, robot)], robot)], 4)
strategies = [
    StrategieAvance(adapter,1000, 10),
    StrategieTourne(adapter, 90,2),
    StrategieAvance(adapter,1000, 10),
    StrategieTourne(adapter, 90,2),
    StrategieAvance(adapter,1000, 10),
    StrategieTourne(adapter, 90,2),
    StrategieAvance(adapter,1000, 10),
    StrategieTourne(adapter, 90,2),
    
    
   
]

# Création du contrôleur avec la liste de stratégies
controller = Controller(strategies)
simulation = Simulateur(adapter, controller)



def run_simulation():
    simulation.run()

# Exécuter la simulation dans un thread séparé
sim_thread = threading.Thread(target=run_simulation, daemon=True)
sim_thread.start()
# Initialisation de Pygame
simulation_2d = Simulation2D(obstacles, robot, environnement, horloge)
simulation_2d.start()


import threading
from BSKRA.simulation import Environment, Obstacle, Horloge, Robot, Simulateur, AdapterSimule
from BSKRA.controller import Controller
from BSKRA.controller.Controller_StrategiesMouvements import StrategieAvance, StrategieTourne, StrategieContourneObstacle, StrategieBoucle
from BSKRA.interface.main2D import Simulation2D  # Import depuis fonctions_affichage

# Création de l'environnement, du robot et des obstacles
obstacles = [
    # Obstacle((500, 600), 35, 'C'),
    # Obstacle((570, 300), 40, 'R', 20),
    # Obstacle((400, 400), 50, 'O')
]
environnement = Environment(800, 800, obstacles)
robot = Robot(150, 300)
adapter = AdapterSimule(robot,environnement)
horloge = Horloge()
strategie1 = StrategieAvance(adapter, distance=300, vitesse=20)
strategie2 = StrategieTourne(adapter, angle=90, v_ang=0.25)
liste_strategies = [strategie1, strategie2]
TracerCarre = StrategieBoucle(liste_strategies, 4)
#StrategieTraceCarre = StrategieBoucle([StrategieSeq([StrategieAvance(30, 10, robot, environnement), StrategieTourne(90, 30, robot)], robot)], 4)
strategies = [
    #StrategieMurPlusProche(adapter, 10),
    #StrategieAvance(adapter,500, 10),
    #StrategieTourne(adapter, -90,1),
    TracerCarre,
    
    
   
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


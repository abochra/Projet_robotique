from BSKRA.interface.main3D import Simulation3D
import threading
from BSKRA.simulation import Environment, Obstacle, Horloge, Robot, Simulateur, AdapterSimule
from BSKRA.controller import Controller
from BSKRA.controller.Controller_StrategiesMouvements import StrategieAvance, StrategieTourne, StrategieContourneObstacle
# Création de l'environnement, du robot et des obstacles
obstacles = [
    Obstacle((500, 600), 35, 'C'),
    Obstacle((570, 300), 40, 'R', 20),
    Obstacle((400, 400), 50, 'O')
]
environnement = Environment(800, 800, obstacles)
robot = Robot(0, 0)
adapter = AdapterSimule(robot,environnement)
horloge = Horloge()
#StrategieTraceCarre = StrategieBoucle([StrategieSeq([StrategieAvance(30, 10, robot, environnement), StrategieTourne(90, 30, robot)], robot)], 4)
strategies = [
    StrategieAvance(adapter,500, 10),
    StrategieTourne(adapter, 90),
    StrategieContourneObstacle(adapter,1000, 10),
    
   
]

# Création du contrôleur avec la liste de stratégies
controller = Controller(strategies)
simulation = Simulateur(adapter, controller)
def run_simulation():
    simulation.run()
if __name__ == "__main__":
    simulation3D = Simulation3D(obstacles, robot, environnement)


    # Exécuter la simulation dans un thread séparé
    sim_thread = threading.Thread(target=run_simulation, daemon=True)
    sim_thread.start()

    simulation3D.start()

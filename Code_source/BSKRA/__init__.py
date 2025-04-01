from .simulation import Robot, Environment, Obstacle, Horloge, CapteurDistance, AdapterReel, AdapterSimule, MockupRobot, Simulateur
from .interface import update
from .controller import Controller, StrategieArretOb, StrategieAvance, StrategieSeq, StrategieTourne, StrategieCondition, StrategieBoucle, StrategieMurPlusProche, StrategieContourneObstacle

# Création de l'environnement, du robot et des obstacles
obstacles = [
    Obstacle((500, 600), 35, 'C'),
    Obstacle((800, 300), 40, 'R', 20),
    Obstacle((400, 400), 50, 'O')
]
environment = Environment(1000, 1000, obstacles)
robot = Robot(400, 300)
robot.capteur = CapteurDistance(robot)
horloge = Horloge()
ancien_temps = horloge.start_time
ancienne_position = (robot.x, robot.y)

# Variables de contrôle
movement_speed = 200   # en cm/s
rotation_speed = 10    # en degrés
vitesseG = 1           # état de la roue gauche (1 = active, 0 = arrêt)
vitesseD = 1           # état de la roue droite

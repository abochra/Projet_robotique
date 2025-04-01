import sys
import os
import pybullet as p
import pybullet_data
import threading
import time

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))

from BSKRA.controller.Controller_StrategiesMouvements import Controller, StrategieAvance
from BSKRA.simulation.Robot_CapteurDistance import Robot
from BSKRA.simulation.Environment_Obstacle_Horloge import Environment, Obstacle
from BSKRA.simulation.AdapterSimule import AdapterSimule


class Simulation3D:
    def __init__(self):
        """Initialise l'affichage PyBullet avec un robot et des obstacles."""
        self.running = True

        # Connexion à PyBullet (GUI pour affichage)
        try:
            self.physicsClient = p.connect(p.GUI)
        except Exception as e:
            print(f"Erreur de connexion à PyBullet: {e}")
            sys.exit(1)
        
        p.setAdditionalSearchPath(pybullet_data.getDataPath())
        p.setGravity(0, 0, -9.81)

        # Création du sol
        self.planeId = p.loadURDF("plane.urdf")

        # Création de l'environnement et obstacles
        self.environnement = Environment(largeur=100, longueur=100)
        self.obstacles = [
            Obstacle(centre=(50, 70), cote=10, categorie='O'),  # Obstacle circulaire
            Obstacle(centre=(20, 40), cote=5, categorie='C'),   # Carré
        ]
        self.environnement.liste_obs = self.obstacles

        # Création du robot
        self.robot = Robot(x=10, y=10)
        self.adapter = AdapterSimule(self.robot, self.environnement)
        self.robotId = p.loadURDF("r2d2.urdf", basePosition=[self.robot.x / 10, self.robot.y / 10, 0.2])

        # Ajout des obstacles dans PyBullet
        self.obstacle_ids = []
        for obs in self.obstacles:
            if obs.categorie == 'O':  # Cercle
                shape = p.createCollisionShape(p.GEOM_SPHERE, radius=obs.cote / 10)
            elif obs.categorie == 'C':  # Carré
                shape = p.createCollisionShape(p.GEOM_BOX, halfExtents=[obs.cote / 20, obs.cote / 20, 0.1])
            else:
                print(f"Type d'obstacle inconnu : {obs.categorie}")
                continue

            body = p.createMultiBody(baseMass=0, baseCollisionShapeIndex=shape,
                                     basePosition=[obs.centre[0] / 10, obs.centre[1] / 10, obs.cote / 10])
            self.obstacle_ids.append(body)

        # Création d'une stratégie d'avancement
        self.strategie = StrategieAvance(self.adapter, distance=50, vitesse=1)  # Adjust speed as necessary
        self.controller = Controller([self.strategie])

    def update(self):
        """Met à jour la position du robot en fonction de la simulation PyBullet."""
        while self.running:
            # Mettre à jour le contrôleur
            self.controller.update()

            # Lire la position mise à jour du robot
            pos_robot = [self.robot.x / 10, self.robot.y / 10, 0.2]

            # Mettre à jour la position dans PyBullet
            p.resetBasePositionAndOrientation(self.robotId, pos_robot, [0, 0, 0, 1])

            # Avancer la simulation
            p.stepSimulation()
            time.sleep(1 / 60)

    def start(self):
        """Lance la simulation en 3D dans un thread séparé."""
        self.thread = threading.Thread(target=self.update)
        self.thread.start()

        print("Appuyez sur 'q' pour quitter la simulation.")
        while True:
            key = input()
            if key.lower() == 'q':
                print("Fermeture de la simulation.")
                self.running = False
                self.thread.join()
                p.disconnect()
                break


# Lancer la simulation 3D
if __name__ == "__main__":
    sim = Simulation3D()
    sim.start()
import pybullet as p
import pybullet_data
import numpy as np
import cv2
import time

#  Initialisation de PyBullet 
identifiant_physique = p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)
p.loadURDF("plane.urdf")

identifiant_robot = p.loadURDF("r2d2.urdf", basePosition=[0, 0, 0.1])

# Création du cube rouge visible
forme_collision_cube = p.createCollisionShape(p.GEOM_BOX, halfExtents=[0.2, 0.2, 0.2])
forme_visuelle_cube = p.createVisualShape(p.GEOM_BOX, halfExtents=[0.2, 0.2, 0.2], rgbaColor=[1, 0, 0, 1])
orientation_initiale_cube = p.getQuaternionFromEuler([0, 0, 0])
identifiant_cube = p.createMultiBody(0, forme_collision_cube, forme_visuelle_cube, [1.0, 0.0, 0.6], orientation_initiale_cube)

# Variables de mouvement de la balise
position_x_cube = 1.0
direction_mouvement = 1

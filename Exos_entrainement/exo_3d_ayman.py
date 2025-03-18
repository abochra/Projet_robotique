import pybullet as p
import pybullet_data
import time
import numpy as np

# Initialisation de PyBullet
p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
p.setGravity(0, 0, -9.81)  # Gravité réactivée pour que le robot reste sur le sol

# Création du sol
plane_id = p.loadURDF("plane.urdf")

# 1 - Création d'une sphère en hauteur
sphere_radius = 0.2
start_position = [0, 0, 2]  # Position initiale de la sphère
sphere_id = p.createMultiBody(
    baseMass=1, 
    baseCollisionShapeIndex=p.createCollisionShape(p.GEOM_SPHERE, radius=sphere_radius),
    baseVisualShapeIndex=p.createVisualShape(p.GEOM_SPHERE, radius=sphere_radius, rgbaColor=[1, 0, 0, 1]),
    basePosition=start_position
)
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
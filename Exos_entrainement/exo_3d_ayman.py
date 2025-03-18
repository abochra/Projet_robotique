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

# 2 - Création d'un robot et d'un obstacle
robot_start_pos = [-2, 0, 0.1]  # Le robot commence à gauche sur l'axe X
robot_id = p.loadURDF("r2d2.urdf", basePosition=robot_start_pos)

obstacle_id = p.createMultiBody(
    baseMass=0,
    baseCollisionShapeIndex=p.createCollisionShape(p.GEOM_BOX, halfExtents=[0.3, 0.3, 0.3]),
    baseVisualShapeIndex=p.createVisualShape(p.GEOM_BOX, halfExtents=[0.3, 0.3, 0.3], rgbaColor=[0, 0, 1, 1]),
    basePosition=[0, 0, 0.3]
)

# 3 - Ajout d'une caméra virtuelle
def get_camera_image():
    width, height = 320, 240
    view_matrix = p.computeViewMatrix(
        cameraEyePosition=[-3, 0, 1],  # Position de la caméra
        cameraTargetPosition=[0, 0, 0.3],  # Point de visée
        cameraUpVector=[0, 0, 1]
    )
    projection_matrix = p.computeProjectionMatrixFOV(
        fov=60, aspect=width / height, nearVal=0.1, farVal=3.0
    )
    _, _, rgb_img, _, _ = p.getCameraImage(width, height, view_matrix, projection_matrix)
    return np.array(rgb_img)

# Attendre que PyBullet stabilise la simulation
time.sleep(1)

# Maintenir la simulation ouverte
while True:
    p.stepSimulation()
    time.sleep(0.1)

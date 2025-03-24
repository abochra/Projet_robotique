import pybullet as p
import pybullet_data
import time
import cv2
import numpy as np


# Connexion et initialisation du sol
physicsClient = p.connect(p.GUI)
p.setAdditionalSearchPath(pybullet_data.getDataPath())
planeId = p.loadURDF("plane.urdf")

# Gravité activée
p.setGravity(0, 0, -9.81)

# Création de la sphère
rayon = 0.5
poids = 1

collision_shape_id = p.createCollisionShape(p.GEOM_SPHERE, radius=rayon)
visual_shape_id = p.createVisualShape(p.GEOM_SPHERE, radius=rayon)

position = [0, 0, 3]
orientation = p.getQuaternionFromEuler([0, 0, 0])

sphere_id = p.createMultiBody(poids, collision_shape_id, visual_shape_id, position, orientation)

# Création du robot
robotId = p.loadURDF("r2d2.urdf", [0, 0, 0.2]) 

# Déplacer le robot

# Méthode 1
# new_position = [3, 5, 0.2]  # Nouvelle position (x, y, z)
# new_orientation = p.getQuaternionFromEuler([0, 0, 0])  # Pas de rotation
# p.resetBasePositionAndOrientation(robotId, new_position, new_orientation)


# Méthode 3
p.resetBaseVelocity(robotId, linearVelocity=[10, 0, 0])  # 10 m/s vers la droite (X positif)

# Boucle temps déplacement robot
for i in range(200):
    p.stepSimulation()
    time.sleep(1/60)

p.resetBaseVelocity(robotId, linearVelocity=[0, 0, 0])  # on remet a 0 le robot s'arrete


# Définition de la caméra virtuelle
camEye = [0, -3, 1]  # Position de la caméra
camTarget = [0, 0, 1]  # Point regardé par la caméra
viewMatrix = p.computeViewMatrix(camEye, camTarget, [0, 0, 1])  # Matrice de vue
projMatrix = p.computeProjectionMatrixFOV(60, 1.0, 0.1, 5)  # Matrice de projection

# Capturer une image depuis PyBullet
_, _, rgbImg, _, _ = p.getCameraImage(640, 480, viewMatrix, projMatrix)

rgbImg = np.array(rgbImg, dtype=np.uint8)  # Convertir en uint8
rgbImg = rgbImg.reshape((480, 640, 4))[:, :, :3]  # Suppression du canal alpha
rgbImg = cv2.cvtColor(rgbImg, cv2.COLOR_RGB2BGR)  # Conversion en BGR

# Affichage de l'image 
cv2.imshow("PyBullet Camera", rgbImg)
cv2.waitKey(0)
cv2.destroyAllWindows()

# Lancer la simulation
for _ in range(200):
    p.stepSimulation()
    time.sleep(1 / 60)

# Garder la fenêtre ouverte
input("Appuyez sur Entrée pour quitter...")
p.disconnect()



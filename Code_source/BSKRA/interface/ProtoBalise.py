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


def obtenir_image_camera(identifiant_robot_local):
    position_robot, orientation_robot = p.getBasePositionAndOrientation(identifiant_robot_local)
    matrice_orientation = p.getMatrixFromQuaternion(orientation_robot)
    direction_avant = [matrice_orientation[0], matrice_orientation[3], matrice_orientation[6]]
    direction_haut = [matrice_orientation[2], matrice_orientation[5], matrice_orientation[8]]

    position_camera = [position_robot[0], position_robot[1], position_robot[2] + 0.3]
    point_cible = [position_camera[0] + direction_avant[0], position_camera[1] + direction_avant[1], position_camera[2] + direction_avant[2]]

    matrice_vue = p.computeViewMatrix(position_camera, point_cible, direction_haut)
    matrice_projection = p.computeProjectionMatrixFOV(60, 1.0, 0.1, 100)
    _, _, image_rgb, _, _ = p.getCameraImage(320, 240, matrice_vue, matrice_projection)
    image_np = np.reshape(np.uint8(image_rgb), (240, 320, 4))
    return image_np


def detecter_centre_rouge(image_cv):
    hsv = cv2.cvtColor(image_cv[:, :, :3], cv2.COLOR_RGB2HSV)
    rouge_bas = np.array([0, 70, 50])
    rouge_haut = np.array([10, 255, 255])
    masque_rouge = cv2.inRange(hsv, rouge_bas, rouge_haut)
    moments = cv2.moments(masque_rouge)
    if moments["m00"] != 0:
        centre_x = int(moments["m10"] / moments["m00"])
        return centre_x
    return None

# Boucle principale
centre_ecran = 160
vitesse_avance = 1  # Vitesse à laquelle le robot essaiera d'avancer vers le cube
vitesse_rotation = 1 # Vitesse de rotation pour aligner le robot avec le cube

while True:
    #  Met à jour la position du cube 
    position_x_cube += 0.01 * direction_mouvement
    p.resetBasePositionAndOrientation(identifiant_cube, [position_x_cube, 0.0, 0.6], orientation_initiale_cube)

    #  Caméra et détection 
    image_camera = obtenir_image_camera(identifiant_robot)
    centre_x_detecte = detecter_centre_rouge(image_camera)

    vitesse_lineaire = [0, 0, 0]
    vitesse_angulaire = [0, 0, 0]

    if centre_x_detecte is not None:
        erreur_x = centre_x_detecte - centre_ecran
        print("Centre détecté :", centre_x_detecte)
        if abs(erreur_x) > 10:
            # Ajuster la vitesse angulaire pour aligner le robot
            angle_rotation = -vitesse_rotation * erreur_x
            vitesse_angulaire = [0, 0, angle_rotation]
            # Le robot avance seulement si le cube est à peu près centré horizontalement
        else:
            vitesse_lineaire = [vitesse_avance, 0, 0] # Avancer vers le cube
            vitesse_angulaire = [0, 0, 0]
    else:
        print("Balise non détectée")
        vitesse_lineaire = [0, 0, 0]
        vitesse_angulaire = [0, 0, 0.1] # Tourner légèrement pour chercher la balise

    p.resetBaseVelocity(identifiant_robot, linearVelocity=vitesse_lineaire, angularVelocity=vitesse_angulaire)

    p.stepSimulation()
    time.sleep(1 / 60)

import numpy as np               
import cv2                              
import math
import time
class AdapterSimule:
    """Classe de l'adapter qui simule le comportement du robot réel"""
    def __init__(self, robot, environment):
        """Initialise l'adapter avec un robot réel et son environnement"""
        self.robot = robot
        self.environment = environment

        self.distance_parcourue = 0  # Distance totale parcourue, elle est mise a jour dans la fonction maj 
        self.angle_parcouru = 0      # RADIAN Angle total parcouru
       # self.tps_maj = 0             # Dernière mise à jour du temps

        self.x_prec = self.robot.x
        self.y_prec = self.robot.y
        self.or_prec = self.robot.orientation
        self.camera_vision = None  # Caméra du robot (depuis Simulation3D)
        self.actif = True



    def set_vitesse(self, v_gauche, v_droite):
        """Définit les vitesses des deux roues"""
        self.robot.set_vitesse_roues(v_gauche, v_droite)

    def tourner(self,dps):
        """Fait tourner le robot sur place à une vitesse donnée"""
        if self.angle_parcouru >= 0:
            self.robot.set_vitesse_roues(dps,-dps)
        else:
            self.robot.set_vitesse_roues(-dps,dps) 


    def get_dist_obstacle(self):
        """Renvoie la distance à l'obstacle le plus proche détecté par le capteur"""
        _, _, dist = self.robot.capteur.detecter_obstacle(self.environment) # on prend la distance a l'obstacle 
        return dist

    def get_image(self):
        """Renvoie une image NumPy format BGR comme celle du robot réel"""
        if self.camera_vision and self.camera_vision.texture:
            img_pil = self.camera_vision.texture.get_pil_image()
            img_rgb = np.array(img_pil)
            img_bgr = cv2.cvtColor(img_rgb, cv2.COLOR_RGB2BGR)
            return img_bgr
        return None


    def get_distance_parcourue(self):
        """Met à jour la distance totale parcourue et la renvoie""" 
        self.robot.aller_en_avant()
        time.sleep(1/60)
        distance= math.sqrt((self.robot.x - self.x_prec)**2 + (self.robot.y - self.y_prec)**2)
        self.distance_parcourue += distance
        self.x_prec=self.robot.x
        self.y_prec=self.robot.y
        return distance
    
    def get_angle_parcouru(self):
        """Retourne l'angle total parcouru"""
        self.robot.aller_en_avant()
        time.sleep(1/60)
        current = self.robot.orientation
        ecart = (current - self.or_prec)
        self.or_prec=current
        
        return ecart
    
    def stop(self):
        """Arrête le robot"""
        self.robot.set_vitesse_roues(0, 0)
        self.actif = False

    def reinit_dist(self):
        """Réinitialise la distance parcourue"""
        self.distance_parcourue = 0

    def reinit_angle(self):
        """Réinitialise l'angle parcouru"""
        self.angle_parcouru = 0

    def reinit(self):
        """Réinitialise la distance et l'angle"""
        self.reinit_angle()
        self.reinit_dist()


        

   

    

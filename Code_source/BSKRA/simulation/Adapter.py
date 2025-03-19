# patron de conception (Design Pattern) qui permet à deux interfaces
# incompatibles de fonctionner ensemble sans modifier leur code
#  Facilite l'intégration de bibliothèques externes et evite de modifier du code existant 
# comme un traducteur entre 2 classes incompatibles (ex: mon api renvoie un json mais mon prog attend du xml
# alors l'adapter convertir le json en xml) : trasf/intercepte appels -> compatibles/securisés
# !! ce n'est pas un mockup (=sert comme maquette visuelle)

# calcul du rayon du robot ou c donne ?? 
# si calcul : (dist_roue * (vD + vG)) / (2 * (vD - vG))
import time 
import math 

class Adapter: 
    def __init__(self, robot, environment, time_step):
        """ Constructeur du robot virtuel (=adapter/proxy)
        :robot: objet Robot 
        :env: objet Environment
        """
        self.robot = robot 
        self.environment = environment 
        self.rayon_roue = self.robot.rayon_roue
        self.ecart_roue = self.robot.ecart_roue
        self.distance_parcourue = 0 # distance parcourue depuis le debut
        self.angle_parcouru = 0 # angle parcourue depuis le debut 
        self.tps_maj = 0 # dernier temps ou l'on a ft la mise a jour
        self.time_step = time_step # angle (orientation) en deg

    def maj(self):
        """ mise à jour du robot (adapter)
        """
        tps0 = time.time() # maintenant
        self.maj_distance()
        self.maj_angle()
        self.tps_maj = tps0 # mise a jour faite

    def maj_distance(self):
        """ mise à jour de la distance parcourue par le robot (adapter)
        """
        (vitesseLin, _) = self.robot.calculer_vitesse()
        self.distance_parcourue += vitesseLin * 0.1
        print(f"[DEBUG] Distance mise à jour : {self.distance_parcourue} (vitesseLin = {vitesseLin})")

    def maj_angle(self):
        """Mise à jour de l'angle parcouru par le robot (adapter)."""
        vitesse_angulaire = (self.robot.vitesse_droite - self.robot.vitesse_gauche) / self.robot.ecart_roue
        delta_angle = vitesse_angulaire * self.time_step
        self.angle_parcouru += delta_angle
        self.robot.orientation += delta_angle
        self.robot.orientation %= 360
        print(f"[DEBUG] Adapter: Updated angle_parcouru = {self.angle_parcouru}, Robot orientation = {self.robot.orientation}")

    def avancer(self):
        """fait avncer le robot"""
        self.robot.aller_en_avant()

    def tourner(self,dps):
        """ Fait tourner le robot à une vitesse angulaire donne au proxy
        """
        if self.angle_parcouru >= 0:
            self.robot.set_vitesse_roues(-dps,dps)
        else:
            self.robot.set_vitesse_roues(dps,-dps)  

    def stop(self):
        """ Arrête le robot proxy"""
        self.robot.set_vitesse_roues(0,0)
    
    def set_vitesse(self, vitesse_gauche, vitesse_droite):
        """ fait avancer le robot proxy à la vitesse donnée
        :dpsG: degré par seconde souhaite
        :dpsD: 
        """
        self.robot.vitesse_gauche = vitesse_gauche
        self.robot.vitesse_droite = vitesse_droite
        #self.maj()

    def reinit_dist(self): 
        """ réinitialiser la distance parcourue par le adapter robot
        """
        self.distance_parcourue = 0

    def reinit_angle(self): 
        """ réinitialiser l'angle parcouru par le adapter robot
        """
        self.angle_parcouru = 0

    def reinit(self):
        """ réinitialise 
        """
        self.reinit_angle()
        self.reinit_dist()

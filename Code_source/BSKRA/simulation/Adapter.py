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
    def __init__(self, robot, environment, dps):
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
        self.dps = dps # angle (orientation) en deg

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
        tps0 = time.time() # maintenant (moment ou fonct appelee)
        if self.tps_maj == 0: # si c la 1ere maj
            self.tps_maj = tps0 # va contenir le temps du dernier appel de maj
            # pas de maj car faut un tmp de ref pour le calcul
        else:
            v_angD, v_angG = self.robot.vitesse_droite, self.robot.vitesse_gauche
            tps_ecoule = tps0 - self.tps_maj
            dist = self.rayon_roue * tps_ecoule * (v_angD + v_angG) / 2 # distc parcourue en fct du tps ecoule de la vitesse moy et du rayon de la roue
            self.distance_parcourue += dist

    def maj_angle(self):
        """ mise à jour de l'angle parcouru par le robot (adapter)
        """
        tps0 = time.time() # tps actuel
        if self.tps_maj == 0:
            self.tps_maj = tps0 
        else:
            v_angD, v_angG = self.robot.vitesse_droite, self.robot.vitesse_gauche
            tps_ecoule = tps0 - self.tps_maj
            # on a pas de var rayon du robot donc approxime :
            rayon = self.ecart_roue / 2 # a voir !!
            self.angle_parcouru += (tps_ecoule * (v_angD - v_angG) * rayon / self.ecart_roue) * 180 / math.pi # angle de rotation en degre

    def avancer(self):
        """fait avncer le robot"""
        self.robot.aller_en_avant()
        
    def tourner(self):
        """ Fait tourner le robot à une vitesse angulaire donne au proxy
        """
        if self.angle_parcouru >= 0:
            self.robot.set_vitesse_roues(self.robot.vitesse_roue_gauche,-self.robot.vitesse_roue_droite)
        else:
            self.robot.set_vitesse_roues(-self.robot.vitesse_roue_gauche,self.robot.vitesse_roue_droite)  

    def stop(self):
        """ Arrête le robot proxy"""
        self.robot.set_vitesse_roues(0,0)
    
    def set_vitesse(self, dps1, dps2):
        """ fait avancer le robot proxy à la vitesse donnée
        :dpsG: degré par seconde souhaite
        :dpsD: 
        """
        self.robot.set_vitesse_roues(dps1,dps2)
        self.maj()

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

# patron de conception (Design Pattern) qui permet à deux interfaces
# incompatibles de fonctionner ensemble sans modifier leur code
#  Facilite l'intégration de bibliothèques externes et evite de modifier du code existant 
# comme un traducteur entre 2 classes incompatibles (ex: mon api renvoie un json mais mon prog attend du xml
# alors l'adapter convertir le json en xml)

import time 

class Adapter: 
    def __init__(self, robot, environment):
        """Constructeur du robot virtuel (=adapter/proxy)
        :robot: objet Robot 
        :env: objet Environment
        """
        self.robot = robot
		self.env = env
		self.rayon_roue = self.robot.rayon_roue
		self.distance_parcourue = 0
		self.angle_parcouru = 0
    
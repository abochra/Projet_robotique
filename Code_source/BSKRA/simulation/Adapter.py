# patron de conception (Design Pattern) qui permet à deux interfaces
# incompatibles de fonctionner ensemble sans modifier leur code
#  Facilite l'intégration de bibliothèques externes et evite de modifier du code existant 
# comme un traducteur entre 2 classes incompatibles (ex: mon api renvoie un json mais mon prog attend du xml
# alors l'adapter convertir le json en xml) : trasf/intercepte appels -> compatibles/securisés
# !! ce n'est pas un mockup (=sert comme maquette visuelle)

import time 

class Adapter: 
    def __init__(self, robot, environment):
        """Constructeur du robot virtuel (=adapter/proxy)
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

    def maj(self):
        """mise à jour du robot (adapter)
        """
        tps0 = time.time() # maintenant
        self.maj_distance()
        self.maj_angle()
        self.tps_maj = tps0 # mise a jour faite

    
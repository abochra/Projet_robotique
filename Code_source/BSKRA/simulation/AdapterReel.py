#from robot2I013 import Robot2I013 as Robot2I013
import MockupRobot as Robot2I013 #vrai nom du package

class AdapterReel:
    """
    Classe AdapterReel pour interfacer le mockup du vrai robot physique.

    Constructeur du robot réel 
        :robot: objet Robot 
        :env: objet Environment
        
    """

    def __init__(self, MockupRobot):
        print("Initialisation du mockup du robot physique.")
        self.robot = Robot2I013()
        self.distance_parcourue = 0
        self.angle_parcouru = 0


    # Fonctions de test du mockup qui utilisent les fonctions du robot réel
    def maj(self):
        """ mise à jour du robot (adapter)
        """
        self.maj_distance()
        self.maj_angle()

    def maj_distance(self):
        """ mise à jour de la distance parcourue par le robot (adapter)
        """
        # Utilisation de la méthode get_motor_position pour simuler la mise à jour de la distance
        positions = self.robot.get_motor_position()
        self.distance_parcourue = (positions[0] + positions[1]) / 2
        print(f"Mockup: Mise à jour de la distance parcourue: {self.distance_parcourue} unités.")

    def maj_angle(self):
        """ mise à jour de l'angle parcouru par le robot (adapter)
        """
        # Utilisation de la méthode get_motor_position pour simuler la mise à jour de l'angle
        positions = self.robotget_motor_position()
        self.angle_parcouru = (positions[0] - positions[1]) / 2
        print(f"Mockup: Mise à jour de l'angle parcouru: {self.angle_parcouru} unités.")

    def tourner(self):
        """ Fait tourner le robot à une vitesse angulaire donnée au proxy
        """
        self.robot.set_motor_dps("left", 100)
        self.robot.set_motor_dps("right", -100)
        print("Mockup: Le robot tourne.")

    def stop(self):
        """ Arrête le robot proxy"""
        self.robot.set_motor_dps("left", 0)
        self.robot.set_motor_dps("right", 0)
        print("Mockup: Arrêt du robot.")

    def set_vitesse(self, dps1, dps2):
        """ fait avancer le robot proxy à la vitesse donnée
        :dpsG: degré par seconde souhaité
        :dpsD: 
        """
        self.robot.set_motor_dps("left", dps1)
        self.robot.set_motor_dps("right", dps2)
        print(f"Mockup: Avancer à la vitesse gauche {dps1} dps et droite {dps2} dps.")
        self.maj()

    def reinit_dist(self):
        """ réinitialiser la distance parcourue par le adapter robot
        """
        self.distance_parcourue = 0
        print("Mockup: Réinitialisation de la distance parcourue.")

    def reinit_angle(self):
        """ réinitialiser l'angle parcouru par le adapter robot
        """
        self.angle_parcouru = 0
        print("Mockup: Réinitialisation de l'angle parcouru.")

    def reinit(self):
        """ réinitialise 
        """
        self.reinit_angle()
        self.reinit_dist()
        print("Mockup: Réinitialisation complète.")

    def get_voltage(self):
        """
        Récupère l'état des batteries.
        """
        return self.robot.get_voltage()
    
    def get_distance(self):
        """
        Récupère la distance à l'objet le plus proche.
        """
        return self.robot.get_distance()
    
    def get_image(self):
        """
        Récupère l'image de la caméra.
        """
        return self.robot.get_image()   
    
    def set_led(self,led, r, g, b):
        """
        Donne la couleur (r, g, b) à une led.

        Paramètres:
        -----------
        led : str
            La led à contrôler.
        r : int
            Valeur rouge.
        g : int
            Valeur verte.
        b : int
            Valeur bleue.
        """
        self.robot.set_led(led, r, g, b)

    def offset_motor_encoder(self, port, offset):
        """
        Fixe l'offset d'un moteur.

        Paramètres:
        -----------
        port : str
            Le port du moteur.
        offset : int
            L'offset à fixer.
        """
        self.robot.offset_motor_encoder(port, offset)

    def servo_rotate(self, port, angle):
        """
        Tourne la tête du robot.

        Paramètres:
        -----------
        port : str
            Le port du servo.
        angle : int
            L'angle de rotation.
        """       
        self.robot.servo_rotate(port, angle)


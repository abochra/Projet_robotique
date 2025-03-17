#from robot2I013 import Robot2I013 as Robot2I013

class AdapterReel:
    """
    Classe AdapterReel pour interfacer le mockup du vrai robot physique.

    Méthodes:
    ---------
    get_voltage():
        Récupère l'état des batteries.
    get_distance():
        Récupère la distance à l'objet le plus proche.
    get_image():
        Récupère l'image de la caméra.
    get_motor_position():
        Récupère la position des roues.
    set_led(led, r, g, b):
        Donne la couleur (r, g, b) à une led.
    set_motor_dps(port, dps):
        Fixe la vitesse d'une roue.
    offset_motor_encoder(port, offset):
        Fixe l'offset d'un moteur.
    servo_rotate(port, angle):
        Tourne la tête du robot.
    """

    def __init__(self):
        print("Initialisation du mockup du robot physique.")
        self.distance_parcourue = 0
        self.angle_parcouru = 0

    def get_voltage(self):
        """
        Récupère l'état des batteries.
        """
        print("Mockup: Récupération de l'état des batteries.")
        return 12.0  # Valeur fictive

    def get_distance(self):
        """
        Récupère la distance à l'objet le plus proche.
        """
        print("Mockup: Récupération de la distance à l'objet le plus proche.")
        return 100.0  # Valeur fictive

    def get_image(self):
        """
        Récupère l'image de la caméra.
        """
        print("Mockup: Récupération de l'image de la caméra.")
        return None  # Valeur fictive

    def get_motor_position(self):
        """
        Récupère la position des roues.
        """
        print("Mockup: Récupération de la position des roues.")
        return [0, 0]  # Valeurs fictives

    def set_led(self, led, r, g, b):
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
        print(f"Mockup: Configuration de la led {led} avec les couleurs (R: {r}, G: {g}, B: {b}).")

    def set_motor_dps(self, port, dps):
        """
        Fixe la vitesse d'une roue.

        Paramètres:
        -----------
        port : str
            Le port du moteur.
        dps : int
            La vitesse en degrés par seconde.
        """
        print(f"Mockup: Configuration de la vitesse du moteur {port} à {dps} dps.")

    def offset_motor_encoder(self, port, offset):
        """
        Fixe l'offset d'un moteur.

        Paramètres:
        -----------
        port : str
            Le port du moteur.
        offset : int
            L'offset à appliquer.
        """
        print(f"Mockup: Configuration de l'offset du moteur {port} à {offset}.")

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
        print(f"Mockup: Rotation de la tête du robot sur le port {port} à l'angle {angle}.")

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
        positions = self.get_motor_position()
        self.distance_parcourue = (positions[0] + positions[1]) / 2
        print(f"Mockup: Mise à jour de la distance parcourue: {self.distance_parcourue} unités.")

    def maj_angle(self):
        """ mise à jour de l'angle parcouru par le robot (adapter)
        """
        # Utilisation de la méthode get_motor_position pour simuler la mise à jour de l'angle
        positions = self.get_motor_position()
        self.angle_parcouru = (positions[0] - positions[1]) / 2
        print(f"Mockup: Mise à jour de l'angle parcouru: {self.angle_parcouru} unités.")

    def tourner(self):
        """ Fait tourner le robot à une vitesse angulaire donnée au proxy
        """
        self.set_motor_dps("left", 100)
        self.set_motor_dps("right", -100)
        print("Mockup: Le robot tourne.")

    def stop(self):
        """ Arrête le robot proxy"""
        self.set_motor_dps("left", 0)
        self.set_motor_dps("right", 0)
        print("Mockup: Arrêt du robot.")

    def set_vitesse(self, dps1, dps2):
        """ fait avancer le robot proxy à la vitesse donnée
        :dpsG: degré par seconde souhaité
        :dpsD: 
        """
        self.set_motor_dps("left", dps1)
        self.set_motor_dps("right", dps2)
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



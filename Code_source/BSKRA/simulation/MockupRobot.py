import math
import time

class MockupRobot():
    """MockUp du robot réel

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
        self.WHEEL_BASE_WIDTH = 117 # distance (mm) ecart entre les roues.
        self.WHEEL_DIAMETER = 66.5 #  diametre des roues (mm)
        self.WHEEL_BASE_CIRCUMFERENCE = self.WHEEL_BASE_WIDTH * math.pi # perimetre du cercle de rotation (mm)
        self.WHEEL_CIRCUMFERENCE      = self.WHEEL_DIAMETER # perimetre de la roue (mm)
        self.MOTOR_LEFT = 1
        self.MOTOR_RIGHT = 2

        self.LED_LEFT_EYE = 7
        self.LED_RIGHT_EYE = 8
        self.LED_LEFT_BLINKER = 9
        self.LED_RIGHT_BLINKER = 4

        #vitesse angulaire
        self.vitesse_roue_gauche = 0
        self.vitesse_roue_droite = 0

        #encodeurs
        self.angle_gauche = 0
        self.angle_droit = 0
        self.last_time = time.time()


    def get_voltage(self):
        """
        Récupère l'état des batteries.
        """
        print("Appel méthode : get_voltage\n")
        return 12.0  # Valeur fictive
    
    def get_distance(self):
        """
        Récupère la distance à l'objet le plus proche.
        """
        print("Appel méthode : get_distance\n")
        return 100.0  # Valeur fictive

    def get_image(self):
        """
        Récupère l'image de la caméra.
        """
        print("Appel méthode : get_image\n")
        return None

    def get_motor_position(self):
        """
        Simule la position des moteurs.
        Retourne une liste [position_gauche, position_droite].
        """
        now = time.time()
        delta_t = now - self.last_time
        self.last_time = now
        # Simulation simple : on incrémente à chaque appel (à adapter si tu as un vrai timer)
        self.angle_gauche += self.vitesse_roue_gauche * delta_t  # par exemple, incrémenter "à chaque cycle"
        self.angle_droit += self.vitesse_roue_droite * delta_t
        return self.angle_gauche, self.angle_droit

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
        print(f"Mockup: Configuration de la led {led} avec les couleurs (R: {r}, G: {g}, B: {b}).")

    def set_motor_dps(self,port, dps):
        """
        Fixe la vitesse d'une roue.

        Paramètres:
        -----------
        port : str
            Le port du moteur.
        dps : int
            La vitesse en degrés par seconde.
        """
        if(port == 1 or port == 3):
            self.vitesse_roue_gauche = dps
        if(port == 2 or port == 3):
            self.vitesse_roue_droite = dps
        print(f"Mockup: Configuration de la vitesse du moteur {port} à {dps} dps.")

    def offset_motor_encoder(self,port, offset):
        """
        Fixe l'offset d'un moteur.

        Paramètres:
        -----------
        port : str
            Le port du moteur.
        offset : int
            L'offset à appliquer.
        """
        if port == 1 or port == 3:
            self.angle_gauche = offset
        if port == 2 or port == 3:
            self.angle_droit = offset
        print(f"Mockup: Configuration de l'offset du moteur {port} à {offset}.")

    def servo_rotate(self,port, angle):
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
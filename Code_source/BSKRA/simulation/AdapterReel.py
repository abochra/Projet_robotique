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
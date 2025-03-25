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
        self.WHEEL_BASE_WIDTH = 10
        self.WHEEL_DIAMETER = 14
        self.MOTOR_LEFT = 3
        self.MOTOR_RIGHT = 5
        self.LED_LEFT_EYE = 7
        self.LED_RIGHT_EYE = 8
        self.LED_LEFT_BLINKER = 9
        self.LED_RIGHT_BLINKER = 4
        self.position_gauche = 0
        self.position_droite = 0

    def get_voltage():
        """
        Récupère l'état des batteries.
        """
        print("Appel méthode : get_voltage\n")
        return 12.0  # Valeur fictive
    
    def get_distance():
        """
        Récupère la distance à l'objet le plus proche.
        """
        print("Appel méthode : get_distance\n")
        return 100.0  # Valeur fictive

    def get_image():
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
        # Exemple : incrémente les positions pour simuler le mouvement
        self.position_gauche += 10  # Simule un déplacement
        self.position_droite -= 10  # Simule un déplacement opposé
        return [self.position_gauche, self.position_droite]

    def set_led(led, r, g, b):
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

    def set_motor_dps(port, dps):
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

    def offset_motor_encoder(port, offset):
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

    def servo_rotate(port, angle):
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
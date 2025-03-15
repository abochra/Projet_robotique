
class MockupRobot():
    """MockUp du robot réel"""
    def __init__(self):
        self.WHEEL_BASE_WIDTH = 10
        self.WHEEL_DIAMETER = 14
        self.MOTOR_LEFT = 3
        self.MOTOR_RIGHT = 5
        self.LED_LEFT_EYE = 7
        self.LED_RIGHT_EYE = 8
        self.LED_LEFT_BLINKER = 9
        self.LED_RIGHT_BLINKER = 4

    def get_voltage():
        print("Appel méthode : get_voltage\n")
    
    def get_distance():
        print("Appel méthode : get_distance\n")

    def get_image():
        print("Appel méthode : get_image\n")

    def get_motor_position():
        print("Appel méthode : get_motor_position\n")

    def set_led(led, r, g, b):
        pass

    def set_motor_dps(port, dps):
        pass

    def offset_motor_encoder(port, offset):
        pass

    def servo_rotate(port, angle):
        pass
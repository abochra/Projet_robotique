import time
from MockupRobot import MockupRobot
from AdapterReel import AdapterReel

# Initialisation du robot mockup et de l'adaptateur
robot = MockupRobot()
adapter = AdapterReel(robot)

# Réinitialisation
adapter.reinit()

# Test 1 : Avancer droit pendant 2 secondes
print("\n=== TEST AVANCER ===")
adapter.set_vitesse(100, 100)  # 100 dps pour chaque roue
for _ in range(10):
    time.sleep(0.2)  # simulation du temps
    print("Distance parcourue:", adapter.get_distance_parcourue())

adapter.stop()

# Pause
time.sleep(1)

# Test 2 : Tourner sur place pendant 2 secondes
print("\n=== TEST TOURNER ===")
adapter.reinit_angle()
adapter.set_vitesse(100, -100)  # tourner sur place
for _ in range(10):
    time.sleep(0.2)
    print("Angle parcouru:", adapter.get_angle_parcouru())

adapter.stop()

# Test 3 : Capteur de distance fictif
print("\n=== TEST CAPTEUR DE DISTANCE ===")
print("Distance détectée:", adapter.get_dist_obstacle())

# Test 4 : Caméra fictive
print("\n=== TEST CAMERA ===")
print("Image reçue:", adapter.get_image())

print("\nTests mockup terminés.")

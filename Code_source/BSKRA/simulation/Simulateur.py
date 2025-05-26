import time
import threading


class Simulateur:
    def __init__(self, adapter, controller):
        """
        Initialise la simulation avec un controleur.
        :controller: Instance du Controller qui gere le robot et l'environnement.
        """
        self.controller = controller
        self.adapter = adapter

    def update_robot(self):
        """
        Met a jour la position du robot dans l'environnement
        """
        self.adapter.robot.aller_en_avant()
        print(f"Position du robot: x = {self.adapter.robot.x}, y = {self.adapter.robot.y}, orientation = {self.adapter.robot.orientation}")
    
    def run(self):
        """Boucle infinie de simulation."""

        Controleur_thread = threading.Thread(target=self.controller.lancer_strat, daemon=True)
        Controleur_thread.start()
        while self.controller.actif:
            # print("Mise à jour de la simulation...")
            # self.controller.update()
            self.update_robot()

            time.sleep(0.1)
        print("Le robot a terminé toutes les commandes. Fin de la simulation.")
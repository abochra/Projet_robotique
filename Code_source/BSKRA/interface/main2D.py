import sys
import os

# Ajoutez le chemin du dossier parent au PYTHONPATH
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))
import pygame

import threading
import time
from BSKRA.controller.Controller_StrategiesMouvements import Controller, StrategieAvance, StrategieTourne
from BSKRA.simulation.Robot_CapteurDistance import Robot
from BSKRA.simulation.Environment_Obstacle_Horloge import Environment, Obstacle, Horloge
from BSKRA.interface.fonctions_affichage2D import update

# Constantes pour la taille de l'écran
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 800

class Simulation2D:
    def __init__(self, obstacles, robot, environnement, horloge):
        """Initialise l'affichage 2D avec Pygame, le robot et les obstacles."""
        self.running = True

        # Création de l'environnement et des obstacles
        
        self.obstacles = obstacles
        self.environnement = environnement
        self.robot = robot
        self.horloge = horloge

    def update(self):
        """Met à jour la position du robot et l'état de la simulation."""
        while self.running:
            try:
                # Mise à jour de l'horloge
                self.horloge.update(60)
                # Ajoutez ici d'autres mises à jour si nécessaire (ex. robot, environnement)
                time.sleep(1 / 60)  # Limite à 60 FPS
            except Exception as e:
                print(f"Erreur dans la mise à jour : {e}")
                self.running = False

    def start(self):
        """Démarre la simulation 2D dans un thread séparé et lance l'affichage Pygame."""
        try:
            # Lancer la mise à jour dans un thread séparé
            self.thread = threading.Thread(target=self.update)
            self.thread.start()

            # Initialisation de Pygame
            pygame.init()
            screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
            pygame.display.set_caption("Simulation 2D de Robot")

            # Boucle principale d'affichage
            while self.running:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        self.running = False

                # Mise à jour de l'affichage
                update(screen, self.environnement, self.robot, self.horloge)

            # Arrêt de la simulation
            pygame.quit()
            self.thread.join()
            print("Simulation 2D terminée.")
        except Exception as e:
            print(f"Erreur lors de l'exécution de la simulation : {e}")
            self.running = False


from ursina import *
import time

class Simulation3D:
    def __init__(self, obstacles, robot, environnement, horloge,adapter):
        self.app = Ursina()
        self.obstacles = obstacles
        self.robot = robot
        self.environnement = environnement
        self.horloge = horloge
        self.adapter = adapter

        window.title = 'Simulation 3D de Robot'
        window.borderless = False
        window.fullscreen = False

        #camera de la scene
        camera.parent = None
        camera.position = (0, 15, -30)
        camera.rotation_x = 30

        self.robot3D = Entity(model='cube', color=color.azure, scale=(1, 1, 1), position=self.get_robot_position())
        
        #camera du robot
        self.robot_camera_base = Entity(parent=self.robot3D, position=(0, 0.5, -1.5))  # support physique
        self.robot_camera = EditorCamera(enabled=False, eternal=True)  # caméra désactivée, mais existe
        self.robot_camera.parent = self.robot_camera_base
        self.robot_camera.position = (0, 0, 0)
        self.robot_camera.rotation = (0, 0, 0)
        self.robot_camera.render_texture = True  #  Capture la vue

        self.adapter.camera_vision = self.robot_camera

        self.ground = Entity(model='plane', color=color.white33, scale=50, collider='box')

        # Affichage des obstacles 3D basiques
        for obs in self.obstacles:
            x, y = obs.centre
            if obs.categorie == 'C':
                Entity(model='cube', color=color.green, scale=(obs.cote/50, 1, obs.cote/50), position=(x/50, 0.5, y/50))
            elif obs.categorie == 'O':
                Entity(model='sphere', color=color.green, scale=obs.cote/25, position=(x/50, 0.5, y/50))
            elif obs.categorie == 'R':
                Entity(model='cube', color=color.green,
                       scale=(obs.cote/50, 1, obs.cote_r/50), position=(x/50, 0.5, y/50))
    
        self.balise = Entity(
                model='quad',
                texture='balise.png',  # [MODIFIÉ] chemin local
                scale=(1.2, 0.9),
                position=(2, 1.0, 2),
                double_sided=True
            )
    def get_robot_position(self):
        # Conversion des coordonnées 2D (x, y) en position 3D (x, z)
        return Vec3(self.robot.x/50, 0.5, self.robot.y/50)

    def update(self):
        # Mettre à jour la position du robot dans le monde 3D
        self.robot3D.position = self.get_robot_position()
        self.robot3D.rotation_y = -self.robot.orientation
        self.horloge.update(60)

        speed = 0.05
        if held_keys['w']:
            self.balise.z += speed
        if held_keys['s']:
            self.balise.z -= speed
        if held_keys['a']:
            self.balise.x -= speed
        if held_keys['d']:
            self.balise.x += speed
        if held_keys['e']:
            self.balise.rotation_y += 60 * time.dt

    def start(self):
        self.app.taskMgr.add(self._update_loop, 'update_loop')
        self.app.run()

    def _update_loop(self, task):
        self.update()
        return task.cont

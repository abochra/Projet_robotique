#la classe du robot 
class Robot : 
    def __init__(self, env, orientation):
        #initialisation des elements 
        self.x = 0
        self.y = 0
        self.env = env 
        self.orientation = orientation #caractères 'N' 'S' 'E' 'O' 

    
    #avancer
    def avancer(self) : 
        if (self.orientation == 'E') : 
            if (self.x >= self.env.larg) : 
                print("le robot est a l'extremite Est ! ")
            else : 
                x += 1
        if (self.orientation == 'O') : 
            if (self.x <= 0) : 
                print("le robot est a l'extremite Ouest ! ")
            else : 
                x -= 1
        if (self.orientation == 'N') : 
            if (self.y >= self.env.longue) : 
                print("le robot est a l'extremite Nord ! ")
            else : 
                y += 1
        if (self.orientation == 'S') : 
            if (self.y <= 0) : 
                print("le robot est a l'extremite Sud ! ")
            else : 
                y -= 1    
    
    #tourner
    def tourner_a_gauche(self) :
        if (self.orientation == 'S') : 
            self.orientation = 'E'
        if (self.orientation == 'E') : 
            self.orientation = 'N'
        if (self.orientation == 'N') : 
            self.orientation = 'O'
        else : 
            self.orientation = 'S'

    def tourner_a_droite(self) : 
         if (self.orientation == 'S') : 
            self.orientation = 'O'
        if (self.orientation == 'E') : 
            self.orientation = 'S'
        if (self.orientation == 'N') : 
            self.orientation = 'E'
        else : 
            self.orientation = 'N


          
        



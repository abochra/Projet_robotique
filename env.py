class env :
    def __init__(self, larg, long):
        self.larg = larg 
        self.long = long 
        self.mat = []
        for i in range (0, long) : 
            for j in range (0, larg) : 
                (self.mat).append(0) 

    def placer(self, rob) :

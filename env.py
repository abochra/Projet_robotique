class env :
    def __init__(self, larg, long):
        self.larg = larg 
        self.long = long 
        self.mat = [[0 for _ in range(long)] for _ in range(larg)]

    def placer(self, rob) :
        mat[rob.x][rob.y]=1

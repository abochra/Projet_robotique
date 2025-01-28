#EX1

class Rectangle: 
    
    def __init__(self,a,b) :
        self.a = a
        self.b = b

    def surface(self):
        return self.a * self.b

#EX2

class Somme:
    
    def __init__(self,n1,n2) :
        self.n1 = n1
        self.n2 = n2

    def som(self):
       return self.n1 + self.n2
    


n1 = int(input("entrez un nombre "))
n2 = int(input("entrez un nombre "))

sum = Somme(n1,n2)

print(f"la somme est {sum.som()}")

#EX3

class Etudiant:
    
    def __init__(self,nom,note1,note2):
        self.nom = nom 
        self.note1 = note1
        self.note2 = note2

    def calc_moy(self):
        return (self.note1 + self.note2) /2
    
    def afficher(self):
        print(f"nom est : {self.nom} note moyenne est : {self.calc_moy()}")

nom = input("entrer nom : ")
note1 = float(input("entrer note1 : "))
note2 = float(input("entrer note2 : "))

etu = Etudiant(nom,note1,note2)
notemoy = etu.calc_moy()
etu.afficher()

#EX5

class Account:
    
    def __init__(self,solde = 0):
        self.solde = solde
    
    def getBalance(self):
        return self.solde
    
    def deposer(self,somme):
        self.solde = self.solde + somme
    
    def retirer(self,somme):
        self.solde = self.solde - somme

    def ajouter_interet(self,taux):
        self.solde = self.solde * (1+taux)



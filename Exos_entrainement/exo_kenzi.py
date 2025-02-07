#exo1
class Rectangle:
    def __init__(self,a1,b1):
        self.a=a1
        self.b=b1
        
    def surface(self):
        return self.a*self.b
    
rect= Rectangle(5,3)
print(rect.surface())

#exo2
class Somme:
    def __init__(self,a1,b1):
        self.a=a1
        self.b=b1
 
    def som(self):
      return a + b
     
a = int(input("Entrez la 1er valeur:"))
b = int(input("Entrer la 2eme valeur:"))
some = Somme(a,b);
print("Le resultat de l'addition est :",some.som())
      
#exo3

class Etudiant:
    def __init__(self,nom,note1,note2):
        self.nom = nom
        self.note1 = note1
        self.note2 = note2

    def calc_moy(self):
     return (self.note1 + self.note2)/2
 
    def afficher (self):
      print("Etudiant: ",self.nom, " moyenne: ",self.calc_moy())

nom = input("Entrez le nom: ")
note1= int(input("Entrez la premiere note: "))
note2= int(input("Entrez la deuxieme note: "))
E = Etudiant (nom, note1, note2)
E.afficher()


#exo5

class Compte:
    def __init__(self,balance=0):
        self.balance = balance
   
    def getBalance(self):
        return self.balance
       
    def deposer(self,amount):
        self.balance += amount

    def retirer (self,amount):
        self.balance -= amount

    def ajouter_Interet (self,rate):
        self.balance = self.balance*(1 + rate)

compte1 = Compte()
compte2 = Compte(3000)
compte1.deposer(100)
compte2.retirer(1000)
compte1.ajouter_Interet (0.3)
print(compte1.getBalance())
print(compte2.getBalance())  

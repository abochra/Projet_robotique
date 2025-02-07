#exo1
class Rectangle:
    def __init__(self,a=0,b=0):
        self.a=a
        self.b=b
    def surface(self):
        return self.a*self.b

#exo2
class Somme:
    def __init__(self,n1=0,n2=0):
        self.n1=n1
        self.n2=n2
    def som(self):
        return self.n1+self.n2
n1=int(input("entrer n1 : "))
n2=int(input("entrer n2 : "))
som = Somme(n1,n2);
print("resultat d'addition des deux nombres : ",som.som())

#exo3
class Etudiant:
    def __init__(self,nom,note1,note2):
        self.nom=nom
        self.note1=note1
        self.note2=note2
    def calc_moy(self):
        return (self.note1+self.note2)/2
    def afficher(self):
        print("nom : ", self.nom," moyenne : ", self.calc_moy())

#exo4
from math import *
class Point:
    def __init__(self,x=0,y=0):
        self.x=x
        self.y=y
    def deplace(self,dx, dy):
        self.x+=dx
        self.y+=dy
    def affiche(self):
        print("x : ",self.x," y : ",self.y)
    def saisir(self):
        printf("saisir")
        self.x= int(input("valeur x : "))
        self.y= int(input("valeur y : "))
    def dist(self,p):
        return sqrt((self.x-p.x)*(self.x-p.x)+ (self.y-p.y)*(self.y-p.y))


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

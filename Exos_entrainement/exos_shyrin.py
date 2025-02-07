import math 
#Exercice 1 : classe Rectangle 

#Écrire en Python une classe «Rectangle» ayant deux variables « a » et « b » et une fonction membre « surface() » qui retournera la surface du rectangle

class Rectangle:
   def __init__ (self,a=0,b=0): #permet d'initialiser les valeurs : on peut donc appeler le constructeur sans parametre 
        """Initialise le rectangle avec une longueur et une largeur"""
        self.a=a 
        self.b=b
       
   def surface(self):
        """Renvoie la surface du rectangle"""
        return self.a*self.b
  
r1 = Rectangle ();
r2 = Rectangle (5,4);
print("la surface est:",r1.surface())
print("la surface est:",r2.surface())


#Exercice 2 : calcule somme
# Écrire en Python une classe « Somme » ayant deux variables « n1 » et « n2 » 
# et une fonction membre « som() » qui calcule la somme.
# Dans la méthode principale main, demandez à l’utilisateur d’entrer deux entiers
# et passez-les au constructeur par défaut de la classe « Somme » 
# et affichez le résultat de l’addition des deux nombres.

class Somme:
    def __init__(self,nbr1=0,nbr2=0):
        self.nbr1 = nbr1
        self.nbr2 = nbr2
 
    def som(self):
        return n1 + n2
     
n1 = int(input("Entrer N1:"))
n2 = int(input("Entrer N2:"))
obj = Somme(n1,n2);
print("Le resultat de l'addition est :",obj.som())


#Exercice 3 : classe Etudiant


#Écrire classe Python appelée « Etudiant » avec les membres suivant :
#nom : (de type char),
#note1, note2 : (de type float)
#calc_moy() : calcule la note moyenne.
#afficher () : affiche le nom et la note moyenne.
#Le programme principal (main) demande à l’utilisateur d’entrer le nom et les notes d'un étudiant. et affiche leur nom et la note moyenne.

class Etudiant :
    def __init__(self, nom, note = 0, note2 = 0) :
        """Initialise un etudiant avec un nom et deux notes"""
        self.nom = nom
        self.note1 = note1
        self.note2 = note2

    def calc_moy(self) :
        """Renvoie la moyenne de l'etudiant"""
        return (self.note1 + self.note2) / 2

    def afficher(self) :
        """Affiche le nom et la moyenne de l'étudiant"""
        print("nom : ", self.nom)
        print("moyenne : ", self.calc_moy())

print("entrer le nom puis les notes d'un etudiant")
nom = input("entrer le nom : ")
note1 = int(input("entrer la 1ere note : "))
note2 = int(input("entrer la 2eme note : "))
etu = Etudiant(nom, note1, note2)
etu.afficher()

#Exercice 4 :
  # Réaliser en Python  une classe point permettant de manipuler un point d'un plan.on prévoira :
  # 1) un point est définit par ses coordonnées x et y (des membres privés)
  # 2) les constructeurs 
  # 3) une fonction membre déplace effectuant une translation définie par ses deux arguments dx et dy (double)
  # 4)une fonction membre affiche se contentant d'afficher les coordonnées cartésiennes du point.
  # 5)une fonction membre saisir se contentant de saisir les coordonnées cartésiennes du point.
  # 6)une fonction membre distance effectuant calculant la distance entre deux point.
  # 7)une fonction membre milieu donnant le milieu d'un segment.
  # 8)un petit programme d'essai (main) gérant la classe point.

import math

class Point:
    def __init__(self, x, y):
        """Initialise les coordonnées"""
        self.x = x
        self.y = y
  
    def get_x(self):
        return self.x
    def get_y(self):
        return self.y

    def deplace(self, dx, dy):
        """Déplace le point"""
        self.x = self.get_x() + dx
        self.y = self.get_y() + dy
  
    def affiche(self):
        """Affiche les coordonnées du point"""
        print(f"({self.get_x()}, {self.get_y()})")

    def saisir(self):
        """Demande de saisir les coordonnées du point"""
        self.x = int(input("Saisir x : "))
        self.y = int(input("Saisir y : "))

    def distance(self, point):
        """Calcule la distance entre deux points"""
        return math.sqrt((self.get_x() - point.get_x())**2 + (self.get_y() - point.get_y())**2)
  
    def milieu(self, point):
        """Donne le milieu d'un segment"""
        mx = (self.get_x() + point.get_x()) / 2
        my = (self.get_y() + point.get_y()) / 2
        return Point(mx, my)

p1 = Point(1, 1)
p2 = Point(5, 5)
p1.affiche()
p1.deplace(5, 5)
p1.affiche()
print("La distance p1-p2 est :", p1.distance(p2))
milieu_point = p1.milieu(p2)
print(f"Le milieu de [p1p2] est : ({milieu_point.get_x()}, {milieu_point.get_y()})")

# Exercice 5 : classe Compte

# Écrire un programme en Python qui simule la gestion d’un simple compte bancaire. Le compte est créé avec un solde initial.
#Il est possible de déposer et de retirer des fonds, d’ajouter des intérêts et de connaître le solde actuel.
#Cela devrait être implémenté dans une classe nommée Account qui comprend:
    # 1) Un constructeur par défaut qui met le solde initial à zéro.
    # 2) Un constructeur qui accepte une balance initial comme paramètre.
    # 3) Une fonction getBalance qui renvoie le solde actuel.
    # 4) Une méthode deposer pour déposer un montant spécifié.
    # 5) Une méthode retirer pour retirer un montant spécifié.
    # 6) Une méthode ajouter_Interet pour ajouter de l’intérêt au compte.
    # La méthode  ajouter_Interet  prend le taux d’intérêt comme paramètre et modifie le solde du compte en solde * (1 + taux d’intérêt).

class Account : 
  def __init__(self, balance = 0) : #on met un seul constructeur qui initialise la balance à 0 si on le met pas en parametre sinon 
  #on l'initialise avec ce qui est mis en parametre 
    self.balance = 0

  def getBalance(self) : 
    return self.balance

  def deposer(self, montant) : 
    self.balance = self.getBalance() + montant

  def retirer(self, montant) : 
    if montant > self.getBalance() : 
      print("pas assez d'argent")
    else : 
      self.balance = self.getBalance() - montant

  def ajouter_Interet(self, taux) : 
    self.balance = self.getBalance() * (1 + taux)

compte = Account()
print("solde : ", compte.getBalance())
compte.deposer(30)
compte.retirer(10)
print("solde : ", compte.getBalance())
compte.ajouter_Interet(0.3)
print("solde : ", compte.getBalance())





  



  



#Exercice 1 : classe Rectangle 

#Écrire en Python une classe «Rectangle» ayant deux variables « a » et « b » et une fonction membre « surface() » qui retournera la surface du rectangle

class Rectangle:
   def __init__ (self,a=0,b=0): #permet d'initialiser les valeurs : on peut donc appeler le constructeur sans parametre 
    """Initialise le rectangle avec une longueur et une largeur"""
    self.a=a 
    self.b=b
       
   def surface(self):
        """renvoie la surface du rectangle"""
        return self.a*self.b
  
r1 = Rectangle ();
r2 = Rectangle (5,4);
print("la surface est:",r1.surface())
print("la surface est:",r2.surface())


#Exercice 2 : calcule somme
class Somme:
    def __init__(self,nbr1=0,nbr2=0):
        self.nbr1 = nbr1
        self.nbr2 = nbr2
 
    def som(self):
        return n1 + n2
     
n1 = int(input("Entrer N1:"))
n2 = int(input("Entrer N1:"))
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
nom = int(input("entrer le nom : "))
note1 = int(input("entrer la 1ere note : "))

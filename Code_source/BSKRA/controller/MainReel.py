from robot2IN013 import Robot2IN013
from AdapterReel import AdapterReel
from Controller_StrategiesMouvements import Controller, StrategieAvance, StrategieTourne,StrategieContourneObstacle, StrategieSuivreBalise,StrategieBoucle


#Initialisation
r = Robot2IN013()
adapter = AdapterReel(r)
r.start_recording()
controller = Controller([])
while True:
    print("0 - Quitter\n")
    print("1 - Tracer un carré\n")
    print("2 - Avancer vers le mur sans se crasher\n")
    print("3 - Suivre balise\n")
    print("4 - Contourne obstacle\n")
    nb = int(input("Choisir une opération :\n"))

    if nb == 0:
        print("FIN DES OPERATIONS")
        break
    
    elif nb == 1:
        strategie1 = StrategieAvance(adapter, distance=250, vitesse=100)
        strategie2 = StrategieTourne(adapter, angle=90, v_ang=25)
        liste_strategies = [strategie1, strategie2]

        TracerCarre = StrategieBoucle(liste_strategies, 4)

        controller.ajout_commandes(TracerCarre)
    elif nb == 2:
        strategie3 = StrategieAvance(adapter, distance=10000, vitesse=250, d_arret=50)  
        liste_strategies = [strategie3]
        controller.ajout_commandes(liste_strategies)
    elif nb == 3:

        strategie4 = StrategieSuivreBalise(adapter) 
        liste_strategies = [strategie4]
        controller.ajout_commandes(liste_strategies)

    elif nb == 4:

        strategie5 = StrategieContourneObstacle(adapter, distance=500, vitesse=200, d_arret = 150, nb_tour=3, v_ang=25)
        liste_strategies = [strategie5]
        controller.ajout_commandes(liste_strategies)

    controller.lancer_strat()
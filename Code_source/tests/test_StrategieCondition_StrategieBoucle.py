import unittest
import time
from BSKRA import StrategieCondition, StrategieBoucle

from unittest.mock import MagicMock
#On va utiliser un Mock pour tester seulement la StrategieCondition, parce que si Robot et StrategieAvance par exemple ont un problème alors nos tests vont échouer mais 
#l'erreur ne sera pas dans la classe StrategieCondition
#On utilise plus spécifiquement MagicMock pour inclure automatiquement les méthodes et attributs de classe appelée (pas besoin de les définir manuellement)

class TestStrategieCondition(unittest.TestCase):
    def setUp(self):
        self.mock_strategie = MagicMock()   # Création d'un mock pour la stratégie
        self.mock_robot = MagicMock()    # Création d'un mock pour le robot
        self.strategie_condition = StrategieCondition(self.mock_robot, self.mock_strategie, [True, True]) # Création d'une instance de StrategieCondition avec une liste de conditions vérifiée
    
    def test_verifier_conditions_true(self):
        """Test si verifier_conditions fonctionne avec des conditions valides"""
        self.strategie_condition.verifier_conditions()
        self.assertTrue(self.strategie_condition.verif)
    
    def test_verifier_conditions_false(self):
        """Test si verifier_conditions détecte une condition fausse"""
        self.strategie_condition.condition = [True, False]    #Modification de la liste de conditions pour avoir une fausse
        self.strategie_condition.verifier_conditions()
        self.assertFalse(self.strategie_condition.verif)
    
    def test_mise_a_jour(self):
        """Test si mise_a_jour appelle bien mise_a_jour de la stratégie"""
        self.strategie_condition.mise_a_jour()
        self.mock_strategie.mise_a_jour.assert_called_once()  #Vérifie qu'il a bien appelé la méthode mise_a_jour de la stratégie
    
    def test_mise_a_jour_condition_false(self):
        """Test si mise_a_jour ne fait rien si la condition est fausse"""
        self.strategie_condition.condition = [False]
        self.strategie_condition.mise_a_jour()
        self.mock_strategie.mise_a_jour.assert_not_called()   #Vérifie qu'il n'appelle pas la méthode mise_a_jour de la stratégie
    
    def test_arret_condition_false(self):
        """Test si arret stoppe la stratégie quand la condition devient fausse"""
        self.strategie_condition.condition = [False]
        self.assertTrue(self.strategie_condition.arret())
        self.mock_strategie.arret.assert_called_once()
    
    def test_start(self):
        """Test si start démarre la stratégie quand la condition est remplie"""
        self.strategie_condition.start()
        self.mock_strategie.start.assert_called_once()
    
    def test_start_condition_false(self):
        """Test si start ne démarre pas la stratégie quand la condition est fausse"""
        self.strategie_condition.condition = [False]
        self.strategie_condition.start()
        self.mock_strategie.start.assert_not_called()

if __name__ == '__main__':
    unittest.main()

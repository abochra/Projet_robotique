import unittest
from unittest.mock import MagicMock
from BSKRA import StrategieSeq

# On va utiliser un Mock pour tester seulement la StrategieSeq, parce que si Robot et StrategieAvance par exemple ont un problème alors nos tests vont échouer mais 
#l'erreur ne sera pas dans la classe StrategieSeq
# On utilise plus spécifiquement MagicMock pour inclure automatiquement les méthodes et attributs de classe appelée (pas besoin de les définir manuellement)


class TestStrategieSeq(unittest.TestCase):
    def setUp(self):
        self.mock_robot = MagicMock()
        self.mock_strat1 = MagicMock()
        self.mock_strat2 = MagicMock()
        self.mock_strat3 = MagicMock()
        
        self.strategies = [self.mock_strat1, self.mock_strat2, self.mock_strat3]
        self.strategie_seq = StrategieSeq(self.strategies, self.mock_robot)

    def test_start(self):
        """Test si start initialise correctement la séquence."""
        self.strategie_seq.start()
        self.assertEqual(self.strategie_seq.ind, 0)   # On commence au début de la liste (indice = 0)
        self.mock_strat1.start.assert_called_once()
    
    def test_mise_a_jour_progression(self):
        """Test la progression de la séquence avec mise_a_jour."""
        self.mock_strat1.arret.return_value = True
        self.mock_strat2.arret.return_value = True
        self.mock_strat3.arret.return_value = False
        
        self.strategie_seq.mise_a_jour()
        self.assertEqual(self.strategie_seq.ind, 1)  # Passe à la 2e stratégie
        
        self.strategie_seq.mise_a_jour()
        self.assertEqual(self.strategie_seq.ind, 2)  # Passe à la 3e stratégie
        
        self.strategie_seq.mise_a_jour()
        self.assertEqual(self.strategie_seq.ind, 2)  # Ne doit plus avancer
    
    def test_arret(self):
        """Test si arret détecte correctement la fin de la séquence."""
        self.mock_strat1.arret.return_value = True
        self.mock_strat2.arret.return_value = True
        self.mock_strat3.arret.return_value = True
        
        for _ in range(3):
            self.strategie_seq.mise_a_jour()
        
        self.assertTrue(self.strategie_seq.arret())
    
    def test_mise_a_jour_sans_strategies(self):
        """Test mise_a_jour avec une liste vide."""
        strategie_vide = StrategieSeq([], self.mock_robot)
        strategie_vide.mise_a_jour()
        self.assertTrue(strategie_vide.arret())

if __name__ == '__main__':
    unittest.main()
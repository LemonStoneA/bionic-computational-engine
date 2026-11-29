"""
Test Discovery - Testy odkrywania i rejestracji kalkulatorów Bionic Engine.
"""

import sys
from pathlib import Path
import unittest

# Ustawienie ścieżki do workspace
WORKSPACE = Path('C:/Users/kwapi/.lmstudio/apps/bionic/projects/d49037d8-47f4-5808-9028-c707de117f8f/workspace')


class TestDiscovery(unittest.TestCase):
    """Testy dla modułu discovery."""
    
    def test_calculator_registry_exists(self):
        """Sprawdzanie, czy rejestr kalkulatorów istnieje i jest poprawny JSON."""
        registry_path = WORKSPACE / 'bionic-computational-engine/registry/calculators.json'
        
        self.assertTrue(registry_path.exists(), "Rejestr kalkulatorów nie istnieje")
        
        import json
        with open(registry_path, 'r', encoding='utf-8') as f:
            registry = json.load(f)
        
        self.assertIn('categories', registry, "Brak klucza 'categories' w rejestrze")
        self.assertIsInstance(registry['categories'], list, "Kategorie powinny być listą")
    
    def test_calculator_categories_count(self):
        """Weryfikacja liczby kategorii w rejestrze."""
        import json
        registry_path = WORKSPACE / 'bionic-computational-engine/registry/calculators.json'
        
        with open(registry_path, 'r', encoding='utf-8') as f:
            registry = json.load(f)
        
        categories = registry['categories']
        
        # Powinno być 10 kategorii
        self.assertEqual(len(categories), 10, 
                        f"Oczekiwano 10 kategorii, znaleziono {len(categories)}")
    
    def test_calculator_tiers_distribution(self):
        """Weryfikacja dystrybucji poziomów difficulty (Core/Advanced/Expert)."""
        import json
        registry_path = WORKSPACE / 'bionic-computational-engine/registry/calculators.json'
        
        with open(registry_path, 'r', encoding='utf-8') as f:
            registry = json.load(f)
        
        categories = registry['categories']
        
        tier_counts = {'Core': 0, 'Advanced': 0, 'Expert': 0}
        
        for category in categories:
            for calc in category.get('calculators', []):
                tier = calc.get('tier')
                if tier and tier in tier_counts:
                    tier_counts[tier] += 1
        
        # Powinno być około 50 kalkulatorów z różnych poziomów
        total = sum(tier_counts.values())
        self.assertGreater(total, 40, f"Za mało kalkulatorów: {total}")
        self.assertLessEqual(total, 60, f"Za dużo kalkulatorów: {total}")
    
    def test_calculator_function_mapping(self):
        """Weryfikacja poprawności mapowania funkcji na nazwy."""
        import json
        registry_path = WORKSPACE / 'bionic-computational-engine/registry/calculators.json'
        
        with open(registry_path, 'r', encoding='utf-8') as f:
            registry = json.load(f)
        
        functions_seen = set()
        duplicates = []
        
        for category in registry['categories']:
            for calc in category.get('calculators', []):
                func = calc.get('function')
                if func:
                    if func in functions_seen:
                        duplicates.append(func)
                    functions_seen.add(func)
        
        # Nie powinno być duplikatów funkcji w rejestrze
        self.assertEqual(len(duplicates), 0, 
                        f"Duplikaty funkcji: {duplicates}")


if __name__ == '__main__':
    unittest.main()
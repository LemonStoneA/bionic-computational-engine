"""
Test Errors - Testy obsługi błędów Bionic Calculatorów.
Weryfikacja poprawnej obsłudy wyjątków i błędnych scenariuszy.
"""

import sys
from pathlib import Path
import unittest

# Ustawienie ścieżki do workspace
WORKSPACE = Path('C:/Users/kwapi/.lmstudio/apps/bionic/projects/d49037d8-47f4-5808-9028-c707de117f8f/workspace')


class TestErrors(unittest.TestCase):
    """Testy obsługi błędów."""
    
    def test_subnet_cidr_missing_address(self):
        """Obsługa braku wymaganych parametrów (address)."""
        from bionic_engine import calculate
        
        result = calculate("subnet_cidr", prefix=24)
        
        # Powinien zwrócić błąd o brakującym parametrze
        self.assertIn('error', result) or 'missing' in str(result.get('error', '')).lower()


    def test_subnet_cidr_missing_prefix(self):
        """Obsługa braku wymaganych parametrów (prefix)."""
        from bionic_engine import calculate
        
        result = calculate("subnet_cidr", address="192.168.1.0")
        
        # Powinien zwrócić błąd o brakującym parametrze
        self.assertIn('error', result) or 'missing' in str(result.get('error', '')).lower()


    def test_network_bandwidth_missing_size(self):
        """Obsługa braku wymaganych parametrów (size_bytes)."""
        from bionic_engine import calculate
        
        result = calculate("network_bandwidth", bandwidth_mbps=100)
        
        self.assertIn('error', result) or 'missing' in str(result.get('error', '')).lower()


    def test_invalid_calculator_name(self):
        """Obsługa nieistniejącego kalkulatora."""
        from bionic_engine import calculate
        
        result = calculate("non_existent_calculator_xyz", param1=1)
        
        # Powinien zwrócić błąd o nieistniejącym kalkulatorze
        self.assertIn('error', result) or 'not found' in str(result.get('error', '')).lower()


    def test_type_error_handling(self):
        """Obsługa błędów typu (np. string zamiast number)."""
        from bionic_engine import calculate
        
        try:
            result = calculate("subnet_cidr", address="192.168.1.0", prefix="abc")
            self.fail("Oczekiwano ValueError")
        except ValueError as e:
            self.assertIn("invalid literal", str(e))


    def test_zero_division_handling(self):
        """Obsługa podzielenia przez zero."""
        from bionic_engine import calculate
        
        try:
            # Kalkulator który może wywołać dzielenie przez zero
            result = calculate("frequency_period", frequency_hz=0)
            self.fail("Oczekiwano ValueError")
        except ValueError as e:
            self.assertIn("frequency must be > 0", str(e))


if __name__ == '__main__':
    unittest.main()
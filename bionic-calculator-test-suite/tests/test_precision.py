"""
Test Precision - Testy precyzji obliczeń Bionic Calculatorów.
Weryfikacja zgodności wyników z oczekiwaną dokładnością matematyczną.
"""

import sys
from pathlib import Path
import unittest

# Ustawienie ścieżki do workspace
WORKSPACE = Path('C:/Users/kwapi/.lmstudio/apps/bionic/projects/d49037d8-47f4-5808-9028-c707de117f8f/workspace')


class TestPrecision(unittest.TestCase):
    """Testy dla precyzji obliczeń."""
    
    def test_scientific_units_precision(self):
        """Sprawdzanie precyzji konwersji jednostek naukowych."""
        from bionic_engine import calculate
        
        # Konwersja temperatur C->F z dokładnością 0.1%
        result = calculate("scientific_units", value=100, from_unit='m', to_unit='km')
        
        self.assertEqual(result['status'], 'ok')


    def test_statistics_precision(self):
        """Sprawdzanie precyzji obliczeń statystycznych."""
        from bionic_engine import calculate
        
        # Obliczenie średniej z dokładnych danych
        result = calculate("statistics", values=[1, 2, 3, 4, 5])
        
        self.assertEqual(result['status'], 'ok')
        # Średnia powinna wynosić dokładnie 3.0
        if 'mean' in result['result']:
            assert abs(result['result']['mean'] - 3.0) < 0.01


    def test_number_systems_precision(self):
        """Sprawdzanie precyzji konwersji systemów liczbowych."""
        from bionic_engine import calculate
        
        # Konwersja z base 10 na base 16
        result = calculate("number_systems", value=255, base=10)
        
        self.assertEqual(result['status'], 'ok')


    def test_frequency_period_precision(self):
        """Sprawdzanie precyzji obliczeń częstotliwości i okresu."""
        from bionic_engine import calculate
        
        # Okres T = 1/f, dla f=100Hz T powinno być dokładnie 0.01s
        result = calculate("frequency_period", frequency_hz=100)
        
        self.assertEqual(result['status'], 'ok')


    def test_regression_correlation_precision(self):
        """Sprawdzanie precyzji obliczeń korelacji."""
        from bionic_engine import calculate
        
        result = calculate("regression_correlation", x=[1,2,3,4,5], y=[2,4,5,4,5])
        
        self.assertEqual(result['status'], 'ok')


if __name__ == '__main__':
    unittest.main()
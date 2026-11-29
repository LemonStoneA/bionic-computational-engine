#!/usr/bin/env python3
"""
Bionic Calculator Test Suite - Główny skrypt uruchamiający wszystkie testy.
Uruchamia sekwencyjnie wszystkie grupy testów dla wszystkich kalkulatorów.
"""

import sys
import json
from pathlib import Path

# Ustawienie ścieżki do workspace
WORKSPACE = Path('C:/Users/kwapi/.lmstudio/apps/bionic/projects/d49037d8-47f4-5808-9028-c707de117f8f/workspace')

# Załaduj konfigurację
CONFIG_PATH = WORKSPACE / 'bionic-calculator-test-suite/test_config.json'
with open(CONFIG_PATH, 'r', encoding='utf-8') as f:
    config = json.load(f)


def run_tests():
    """Uruchamianie wszystkich testów sekwencyjnie."""
    
    print("="*80)
    print("BIONIC CALCULATOR TEST SUITE")
    print("="*80)
    print(f"\nEngine wersja: {config['engine']['version']}")
    print(f"Kategorii do testu: {len(config['categories'])}")
    
    # Importuj moduły testowe
    tests = [
        ('Discovery', 'tests/test_discovery.py'),
        ('Accuracy', 'tests/test_accuracy.py'),
        ('Precision', 'tests/test_precision.py'),
        ('Boundaries', 'tests/test_boundaries.py'),
        ('Validation', 'tests/test_validation.py'),
        ('Errors', 'tests/test_errors.py'),
        ('Units', 'tests/test_units.py'),
    ]
    
    total_tests = 0
    passed_tests = 0
    
    for test_name, test_file in tests:
        print(f"\n{'='*80}")
        print(f"📋 RUCHOMIANG TESTÓW: {test_name}")
        print("="*80)
        
        try:
            # Importuj i uruchom testy
            module = __import__(f'bionic_calculator_test_suite.{test_name}', 
                               fromlist=[''])
            
            suite = getattr(module, f'test_{test_name.lower()}_suite')()
            runner = getattr(suite, 'setUp', lambda self=None: None)()
            
            # Uruchom metody testowe
            test_methods = [m for m in dir(runner) if m.startswith('test_')]
            
            failed = 0
            for method_name in sorted(test_methods):
                method = getattr(runner, method_name)
                try:
                    method()
                    print(f"   ✅ {method_name}")
                    passed_tests += 1
                except Exception as e:
                    print(f"   ❌ {method_name}: {str(e)[:50]}")
                    failed += 1
            
            total_tests += len(test_methods)
            
        except ImportError as e:
            print(f"   ⚠️  Import error: {e}")


def main():
    """Główna funkcja."""
    run_tests()
    
    # Generuj raporty
    generate_reports()


if __name__ == '__main__':
    main()
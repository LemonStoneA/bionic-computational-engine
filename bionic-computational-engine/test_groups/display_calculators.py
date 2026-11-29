"""
Wyświetlenie wszystkich kalkulatorów po kategoriach.
"""
import sys
from pathlib import Path

# Ustawienie ścieżki do workspace
WORKSPACE = Path('C:/Users/kwapi/.lmstudio/apps/bionic/projects/d49037d8-47f4-5808-9028-c707de117f8f/workspace')
sys.path.insert(0, str(WORKSPACE))

# Załaduj rejestr bezpośrednio
import json
REGISTRY_PATH = WORKSPACE / 'bionic_engine/registry/calculators.json'
_REGISTRY = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))

def display_calculators():
    print("="*80)
    print("Wszystkie kategorie kalkulatorów Bionic Engine v2.0")
    print("="*80)
    
    categories = _REGISTRY["categories"]
    for i, category in enumerate(categories, 1):
        calc_list = category.get('calculators', [])
        print(f"\n{i}. {category['id']} ({category['label']}) - {len(calc_list)} kalkulatorów")
        print("-" * 70)
        
        for j, calc in enumerate(calc_list, 1):
            tier = calc.get('tier', 'Unknown')
            func = calc.get('function', '')
            name = calc.get('name', '')
            
            if func and name:
                print(f"   {j}. [{tier:10}] {func:40} -> {name}")

if __name__ == '__main__':
    display_calculators()
#!/usr/bin/env python
"""Verify that all calculators are installed correctly."""
import sys
import json

# Add the Scripts folder to PATH
sys.path.insert(0, r'C:\Users\kwapi\AppData\Local\Python\pythoncore-3.15-64\Scripts')

# Import the package
from bionic_engine import calculate, list_calculators

# List all calculators
calculators = list_calculators()
print(f"✓ Successfully loaded {len(calculators)} calculators\n")

# Group by category
categories = {}
for calc in calculators:
    cat_id = calc['category']
    if cat_id not in categories:
        categories[cat_id] = []
    categories[cat_id].append(calc)

# Print summary
print("Calculator Inventory:")
print("=" * 60)
for cat_id, cat_calcs in sorted(categories.items()):
    cat_name = cat_calcs[0].get('category_name', cat_id)
    tier_counts = {}
    for calc in cat_calcs:
        tier = calc['tier']
        tier_counts[tier] = tier_counts.get(tier, 0) + 1
    
    print(f"\n📁 {cat_name} ({len(cat_calcs)} calculators)")
    for tier in ['Core', 'Advanced', 'Expert']:
        if tier in tier_counts:
            print(f"   • {tier}: {tier_counts[tier]}")
    
    print("   Calculators:")
    for calc in cat_calcs:
        print(f"     - {calc['id']}: {calc['name']}")

print("\n" + "=" * 60)
print(f"Total: {len(calculators)} calculators across {len(categories)} categories")
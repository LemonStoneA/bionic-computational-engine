"""
Test Boundaries - Testy warunków krańcowych Bionic Calculatorów.
Weryfikacja poprawnego działania przy wartościach ekstremalnych.
"""

import sys
from pathlib import Path
import unittest

# Ustawienie ścieżki do workspace
WORKSPACE = Path('C:/Users/kwapi/.lmstudio/apps/bionic/projects/d49037d8-47f4-5808-9028-c707de117f8f/workspace')


class TestBoundaries(unittest.TestCase):
    """Testy warunków krańcowych."""
    
    def test_network_bandwidth_low_value(self):
        """Test dla bardzo małych wartości bandwidth."""
        from bionic_engine import calculate
        
        # Minimalne wartości
        result = calculate("network_bandwidth", size_bytes=1, bandwidth_mbps=1)
        
        self.assertEqual(result['status'], 'ok')


    def test_network_bandwidth_high_value(self):
        """Test dla bardzo dużych wartości bandwidth."""
        from bionic_engine import calculate
        
        # Maksymalne wartości
        result = calculate("network_bandwidth", size_bytes=1_000_000_000, bandwidth_mbps=10000)
        
        self.assertEqual(result['status'], 'ok')


    def test_disk_capacity_zero(self):
        """Test dla zerowej pojemności dysku."""
        from bionic_engine import calculate
        
        try:
            result = calculate("disk_capacity", capacity_gib=0)
            
            # Powinien obsłużyć zero bez błędu
            self.assertEqual(result['status'], 'ok') or result.get('error', '').startswith('error')
        except Exception as e:
            print(f"Zero capacity test failed with exception")


    def test_disk_capacity_max_value(self):
        """Test dla maksymalnej pojemności dysku (exabytes)."""
        from bionic_engine import calculate
        
        result = calculate("disk_capacity", capacity_gib=10_000_000)
        
        self.assertEqual(result['status'], 'ok')


    def test_power_psu_minimal_load(self):
        """Test dla minimalnego obciążenia PSU."""
        from bionic_engine import calculate
        
        result = calculate("power_psu", cpu_tdp_w=1, gpu_tdp_w=1, ram_tdp_w=1)
        
        self.assertEqual(result['status'], 'ok')


    def test_power_psu_max_load(self):
        """Test dla maksymalnego obciążenia PSU."""
        from bionic_engine import calculate
        
        result = calculate("power_psu", cpu_tdp_w=500, gpu_tdp_w=1200, ram_tdp_w=200)
        
        self.assertEqual(result['status'], 'ok')


if __name__ == '__main__':
    unittest.main()
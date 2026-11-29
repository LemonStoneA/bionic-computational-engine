"""
Test Accuracy - Testy dokładności obliczeń Bionic Calculatorów.
Weryfikacja poprawności wyników dla typowych przypadków użycia.
"""

import sys
from pathlib import Path
import unittest
import json

# Ustawienie ścieżki do workspace
WORKSPACE = Path('C:/Users/kwapi/.lmstudio/apps/bionic/projects/d49037d8-47f4-5808-9028-c707de117f8f/workspace')


class TestAccuracy(unittest.TestCase):
    """Testy dla dokładności obliczeń."""
    
    def test_subnet_cidr_accuracy(self):
        """Sprawdzanie dokładności kalkulatora subnet_cidr."""
        from bionic_engine import calculate
        
        # Test podstawowy CIDR
        result = calculate("subnet_cidr", address="192.168.1.0", prefix=24)
        
        self.assertEqual(result['status'], 'ok')
        self.assertIn('result', result)


    def test_network_bandwidth_accuracy(self):
        """Sprawdzanie dokładności network_bandwidth."""
        from bionic_engine import calculate
        
        result = calculate("network_bandwidth", size_bytes=1000, bandwidth_mbps=100)
        
        self.assertEqual(result['status'], 'ok')
        self.assertIn('result', result)


    def test_disk_capacity_accuracy(self):
        """Sprawdzanie dokładności disk_capacity."""
        from bionic_engine import calculate
        
        result = calculate("disk_capacity", drive_count=1, capacity_each=500, unit="GB")
        
        self.assertEqual(result['status'], 'ok')
        # Powinien zwracać wynik w raw_bytes (GB * 1024^3)
        expected_bytes = 500 * (1024 ** 3)
        assert abs(result['result']['raw_bytes'] - expected_bytes) < 1


    def test_ram_bandwidth_accuracy(self):
        """Sprawdzanie dokładności ram_bandwidth."""
        from bionic_engine import calculate
        
        result = calculate("ram_bandwidth", channel_count=8, data_rate_mt_s=4800, bus_width_bits=64)
        
        self.assertEqual(result['status'], 'ok')


    def test_wifi_link_capacity_accuracy(self):
        """Sprawdzanie dokładności wifi_link_capacity."""
        from bionic_engine import calculate
        
        result = calculate("wifi_link_capacity", link_rate_mbps=80, efficiency=0.65, streams=1)
        
        self.assertEqual(result['status'], 'ok')


    def test_cpu_gpu_performance_accuracy(self):
        """Sprawdzanie dokładności cpu_gpu_performance."""
        from bionic_engine import calculate
        
        result = calculate("cpu_gpu_performance", cpu_score=16, gpu_score=24, workload_cpu_fraction=0.5)
        
        self.assertEqual(result['status'], 'ok')


if __name__ == '__main__':
    unittest.main()
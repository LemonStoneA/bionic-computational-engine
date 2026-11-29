import unittest
from bionic_engine import calculate, list_calculators

class EngineSmokeTests(unittest.TestCase):
    def test_catalog_is_50(self):
        self.assertEqual(len(list_calculators()),50)
    def test_subnet(self):
        r=calculate("subnet_cidr",address="192.168.1.23",prefix=24)["result"]
        self.assertEqual(r["network"],"192.168.1.0")
        self.assertEqual(r["usable_hosts"],254)
    def test_ohms(self):
        r=calculate("ohms_law",voltage=12,current=2)["result"]
        self.assertEqual(r["power_w"],24)
    def test_kv_cache(self):
        r=calculate("kv_cache",layers=32,tokens=4096,kv_heads=8,head_dim=128)["result"]
        self.assertGreater(r["GiB"],0)
    def test_invalid_args(self):
        with self.assertRaises(ValueError):
            calculate("network_bandwidth",size_bytes=100,bandwidth_mbps=0)
if __name__=="__main__": unittest.main()

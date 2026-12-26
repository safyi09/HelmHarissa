# test_helmharissa.py
"""
Tests for HelmHarissa module.
"""

import unittest
from helmharissa import HelmHarissa

class TestHelmHarissa(unittest.TestCase):
    """Test cases for HelmHarissa class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = HelmHarissa()
        self.assertIsInstance(instance, HelmHarissa)
        
    def test_run_method(self):
        """Test the run method."""
        instance = HelmHarissa()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()

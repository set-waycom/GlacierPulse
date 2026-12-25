# test_glacierpulse.py
"""
Tests for GlacierPulse module.
"""

import unittest
from glacierpulse import GlacierPulse

class TestGlacierPulse(unittest.TestCase):
    """Test cases for GlacierPulse class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = GlacierPulse()
        self.assertIsInstance(instance, GlacierPulse)
        
    def test_run_method(self):
        """Test the run method."""
        instance = GlacierPulse()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()

# test_warpagent.py
"""
Tests for WarpAgent module.
"""

import unittest
from warpagent import WarpAgent

class TestWarpAgent(unittest.TestCase):
    """Test cases for WarpAgent class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = WarpAgent()
        self.assertIsInstance(instance, WarpAgent)
        
    def test_run_method(self):
        """Test the run method."""
        instance = WarpAgent()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()

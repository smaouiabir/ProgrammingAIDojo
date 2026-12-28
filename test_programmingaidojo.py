# test_programmingaidojo.py
"""
Tests for ProgrammingAIDojo module.
"""

import unittest
from programmingaidojo import ProgrammingAIDojo

class TestProgrammingAIDojo(unittest.TestCase):
    """Test cases for ProgrammingAIDojo class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = ProgrammingAIDojo()
        self.assertIsInstance(instance, ProgrammingAIDojo)
        
    def test_run_method(self):
        """Test the run method."""
        instance = ProgrammingAIDojo()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()

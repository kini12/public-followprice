
#!/usr/bin/env python3
"""
Test suite for the price tracker application.
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'src'))

from price_tracker import PriceTracker

def test_import():
    """Test that the module can be imported."""
    assert True

def test_instantiation():
    """Test that PriceTracker can be instantiated."""
    tracker = PriceTracker()
    assert tracker is not None
    assert hasattr(tracker, 'products')
    assert hasattr(tracker, 'csv_files')
    assert hasattr(tracker, 'chart_files')

def test_get_current_time():
    """Test the get_current_time method."""
    tracker = PriceTracker()
    current_time = tracker.get_current_time()
    assert isinstance(current_time, str)
    # Should be in DD.MM.YYYY format
    assert len(current_time) == 10
    assert current_time[2] == '.'
    assert current_time[5] == '.'

if __name__ == "__main__":
    test_import()
    test_instantiation()
    test_get_current_time()
    print("All tests passed!")

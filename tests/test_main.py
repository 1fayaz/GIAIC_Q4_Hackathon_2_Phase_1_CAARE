"""
Tests for the main application entry point.
"""
import sys
from unittest.mock import patch, MagicMock
from src.main import main


def test_main_function():
    """Test that main function runs without errors."""
    # Mock sys.argv to simulate command line arguments
    with patch.object(sys, 'argv', ['main.py']):
        # Mock print function to avoid output during testing
        with patch('builtins.print'):
            # Call main function
            result = main()

            # The main function should return 0 on success
            assert result == 0


def test_main_function_verbose():
    """Test that main function runs with verbose flag."""
    # Mock sys.argv to simulate command line arguments with verbose flag
    with patch.object(sys, 'argv', ['main.py', '--verbose']):
        # Mock print function to avoid output during testing
        with patch('builtins.print'):
            # Call main function
            result = main()

            # The main function should return 0 on success
            assert result == 0
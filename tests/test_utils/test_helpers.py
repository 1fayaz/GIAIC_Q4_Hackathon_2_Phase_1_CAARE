"""
Tests for the helpers module.
"""
from src.utils.helpers import HelperFunctions


def test_helper_functions_initialization():
    """Test that helper functions can be initialized."""
    helpers = HelperFunctions()

    assert helpers is not None


def test_format_output():
    """Test the format_output helper function."""
    helpers = HelperFunctions()
    test_data = "test data"
    result = helpers.format_output(test_data)

    assert result == "Formatted: test data"


def test_validate_input():
    """Test the validate_input helper function."""
    helpers = HelperFunctions()

    # Test valid input
    assert helpers.validate_input("valid input") is True
    assert helpers.validate_input("a") is True

    # Test invalid input
    assert helpers.validate_input(None) is False
    assert helpers.validate_input("") is False


def test_sanitize_input():
    """Test the sanitize_input helper function."""
    helpers = HelperFunctions()

    # Test string sanitization
    result = helpers.sanitize_input("  test input  ")
    assert result == "test input"

    # Test non-string input
    result = helpers.sanitize_input(123)
    assert result == 123
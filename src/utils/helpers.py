"""
Utility functions for the application.
"""


class HelperFunctions:
    """Collection of utility functions."""

    def __init__(self):
        """Initialize helper functions."""
        pass

    @staticmethod
    def format_output(data):
        """
        Format output data for display.

        Args:
            data: Data to format

        Returns:
            str: Formatted data
        """
        return f"Formatted: {data}"

    @staticmethod
    def validate_input(data):
        """
        Validate input data.

        Args:
            data: Data to validate

        Returns:
            bool: True if valid, False otherwise
        """
        return data is not None and len(str(data)) > 0

    @staticmethod
    def sanitize_input(data):
        """
        Sanitize input data.

        Args:
            data: Data to sanitize

        Returns:
            Sanitized data
        """
        if isinstance(data, str):
            return data.strip()
        return data
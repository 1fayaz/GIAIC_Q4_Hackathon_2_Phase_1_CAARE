"""
Configuration settings for the application.
"""
import os
from typing import Optional


class Settings:
    """Configuration settings for the application."""

    def __init__(self, config_file: Optional[str] = None):
        """
        Initialize settings.

        Args:
            config_file: Optional path to configuration file
        """
        self.config_file = config_file
        self.settings = self._load_settings()

    def _load_settings(self) -> dict:
        """
        Load settings from file or environment.

        Returns:
            dict: Loaded settings
        """
        settings = {
            'app_name': 'Main Application',
            'version': '1.0.0',
            'debug': os.getenv('DEBUG', 'False').lower() == 'true',
            'log_level': os.getenv('LOG_LEVEL', 'INFO'),
        }

        if self.config_file and os.path.exists(self.config_file):
            # Load from file if it exists
            settings.update(self._load_from_file(self.config_file))

        return settings

    def _load_from_file(self, file_path: str) -> dict:
        """
        Load settings from a configuration file.

        Args:
            file_path: Path to configuration file

        Returns:
            dict: Settings loaded from file
        """
        # Placeholder implementation - in a real app, this would parse a config file
        return {}

    def get(self, key: str, default=None):
        """
        Get a setting value.

        Args:
            key: Setting key
            default: Default value if key not found

        Returns:
            Setting value or default
        """
        return self.settings.get(key, default)

    def set(self, key: str, value):
        """
        Set a setting value.

        Args:
            key: Setting key
            value: Setting value
        """
        self.settings[key] = value
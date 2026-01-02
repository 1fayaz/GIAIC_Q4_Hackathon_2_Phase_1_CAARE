#!/usr/bin/env python3
"""
Main entry point for the application.
"""

import sys
import argparse
import os
import importlib.util

# Add the project root to the Python path
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

from src.modules.core import CoreModule
from src.config.settings import Settings
from src.utils.helpers import HelperFunctions


def main():
    """Main application entry point."""
    parser = argparse.ArgumentParser(description='Main Application')
    parser.add_argument('--config', help='Configuration file path')
    parser.add_argument('--verbose', action='store_true', help='Enable verbose output')

    args = parser.parse_args()

    if args.verbose:
        print("Verbose mode enabled")

    # Initialize settings
    settings = Settings(config_file=args.config)

    # Initialize core module
    core_module = CoreModule(settings)

    # Initialize helpers
    helpers = HelperFunctions()

    # Run the main functionality
    result = core_module.run()

    print(f"Application completed with result: {result}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
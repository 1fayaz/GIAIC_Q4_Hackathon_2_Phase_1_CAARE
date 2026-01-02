"""
Tests for the core module.
"""
from src.modules.core import CoreModule
from src.config.settings import Settings


def test_core_module_initialization():
    """Test that core module can be initialized."""
    settings = Settings()
    core_module = CoreModule(settings)

    assert core_module is not None
    assert core_module.settings == settings


def test_core_module_run():
    """Test that core module run method works."""
    settings = Settings()
    core_module = CoreModule(settings)

    result = core_module.run()

    assert result == "Core module executed successfully"


def test_core_module_process_data():
    """Test that core module process_data method works."""
    settings = Settings()
    core_module = CoreModule(settings)

    test_data = "test input"
    result = core_module.process_data(test_data)

    assert result == "Processed: test input"
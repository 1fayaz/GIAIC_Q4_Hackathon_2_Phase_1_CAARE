# Main Application

A Python application with main.py as the entry point.

## Setup

1. Create a virtual environment:
   ```bash
   python -m venv venv
   ```

2. Activate the virtual environment:
   ```bash
   # On Windows
   venv\Scripts\activate

   # On macOS/Linux
   source venv/bin/activate
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

Run the main application:

```bash
python src/main.py
```

Run with verbose output:

```bash
python src/main.py --verbose
```

## Testing

Run all tests:

```bash
pytest
```

Run specific test:

```bash
pytest tests/test_main.py
```

## Project Structure

```
src/
├── main.py              # Main application entry point
├── modules/
│   ├── __init__.py
│   └── core.py          # Core functionality
├── utils/
│   ├── __init__.py
│   └── helpers.py       # Utility functions
└── config/
    ├── __init__.py
    └── settings.py      # Configuration settings

tests/
├── __init__.py
├── test_main.py         # Tests for main module
├── test_modules/
│   ├── __init__.py
│   └── test_core.py     # Tests for core module
└── test_utils/
    ├── __init__.py
    └── test_helpers.py  # Tests for helpers module
```
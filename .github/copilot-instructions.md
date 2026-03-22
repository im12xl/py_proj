<!-- Use this file to provide workspace-specific custom instructions to Copilot. For more details, visit https://code.visualstudio.com/docs/copilot/copilot-customization#_use-a-githubcopilotinstructionsmd-file -->

## Python Project Setup

- **Language**: Python 3.10+
- **Package Manager**: pip with virtual environment
- **Structure**: src/, tests/, docs/
- **Development Tools**: pytest, black, flake8
- **Entry Point**: src/main.py

### Project Information
- Python development environment with best practices
- Virtual environment for isolated dependencies
- Testing framework setup with pytest
- Code formatting and linting tools configured

### Development Guidelines
- Use type hints for better code clarity
- Follow PEP 8 style guide
- Write unit tests for all modules
- Keep dependencies minimal and documented
- Use virtual environment for development

### Quick Start
```bash
# Create virtual environment
python -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run tests
pytest

# Format code
black src/ tests/

# Lint code
flake8 src/ tests/
```

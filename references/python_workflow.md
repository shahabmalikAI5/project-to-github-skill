# Python Project Workflow

Complete workflow for uploading Python projects to GitHub.

## Detection

Recognized by:
- `pyproject.toml` or `setup.py` or `setup.cfg`
- `.py` files (modules, packages, scripts)
- `requirements.txt` or `Pipfile`
- `poetry.lock` or `uv.lock`

## Analysis

For Python projects, the skill:

1. **Scans project structure**
   - Package vs. script vs. library vs. application
   - Identifies main modules and subpackages
   - Detects test structure (pytest, unittest, etc.)

2. **Analyzes Python files**
   - Imports (dependencies, stdlib, local)
   - Classes and their purposes
   - Functions and methods
   - Docstrings
   - Type hints

3. **Determines project purpose**
   - Library/package for others to use
   - CLI tool/application
   - Data science/ML project
   - Web application (Flask, Django, FastAPI)
   - Utility/script

## Naming Suggestions

Examples for different Python project types:

**Data Science:** 
- `iris_classifier` → `neural-network-classifier`, `ml-iris-model`, `data-science-lab`

**Web Application:**
- `blog_app` → `django-blog-engine`, `fastapi-blog-platform`, `web-content-system`

**Utility/Tool:**
- `csv_processor` → `csv-data-transformer`, `bulk-csv-processor`, `data-extraction-tool`

**Library:**
- `utils_lib` → `python-utilities-toolkit`, `common-tools-library`, `helper-functions-lib`

**API:**
- `api_server` → `rest-api-service`, `microservice-gateway`, `api-backend`

## Documentation Generated

### README.md
```markdown
# Project Name
Brief description

## Features
- Feature 1
- Feature 2

## Installation
pip install -r requirements.txt
# or
poetry install

## Quick Start
python example.py

## Usage
From code:
```python
from module import function
result = function()
```

CLI usage (if applicable)

## Development
Setup: poetry install
Tests: pytest
Docs: sphinx build

## Requirements
Python 3.8+
Dependencies: listed in requirements.txt

## License
MIT
```

### QUICKSTART.md
```markdown
# Quick Start (2 minutes)

## Install
pip install -r requirements.txt

## Run
python main.py

## See it work
Expected output: ...

## Next
Read docs/tutorial.md
```

### CONTRIBUTING.md
```markdown
# Contributing

## Setup for Development
1. Clone repo
2. Create virtual env: python -m venv venv
3. Activate: source venv/bin/activate
4. Install: pip install -r requirements-dev.txt
5. Run tests: pytest

## Code Style
- PEP 8
- Type hints recommended
- Docstrings for functions/classes

## Testing
Write tests in tests/
Run: pytest
Coverage: pytest --cov

## Submitting Changes
1. Create feature branch
2. Make changes + tests
3. Run: black . && isort .
4. Submit PR
```

### Module Documentation
Per module: `MODULE_NAME.md`

Example for `banking.py`:
```markdown
# Banking Module

Provides account management functionality.

## Classes

### BankAccount
User bank account with deposits, withdrawals, balance checks.

**Constructor:**
```python
BankAccount(user_name: str, initial_balance: float, password: str)
```

**Methods:**
- `deposit(amount: float)` — Add money
- `withdraw(amount: float)` — Remove money
- `check_balance() -> float` — Current balance

## Examples
```python
account = BankAccount("Ali", 1000.0, "2222")
account.deposit(500)
print(account.check_balance())  # 1500.0
```
```

## Intelligent Commits

Python projects are grouped by:

### Small Project (2-3 files)
```
Commit 1: Initial project setup
  - pyproject.toml, setup.py
  - requirements.txt
  - .gitignore, .pythonversion

Commit 2: Core implementation
  - All .py files
  - Main modules and packages
```

### Medium Project (4-6 files)
```
Commit 1: Project configuration
  - pyproject.toml, requirements.txt
  - Config files

Commit 2: Core modules
  - Main package files

Commit 3: Tests and utilities
  - tests/ directory
  - helper scripts
```

### Large Project (7+ files)
```
Commit 1: Configuration and package setup
  - pyproject.toml, setup.py, requirements.txt
  - __init__.py files

Commit 2: Core functionality
  - Main modules and packages
  - Business logic

Commit 3: Tests and test utilities
  - test files
  - test fixtures and helpers

Commit 4: Documentation and examples
  - docs/ directory
  - examples/
  - README, contributing guides

Commit 5: Additional utilities and CI/CD
  - Scripts and utilities
  - GitHub Actions workflows
  - Configuration files
```

## Example Commit Messages

```
feat: Add banking system with authentication

- BankAccount class with secure login
- Deposit and withdraw operations
- Balance checking
- Input validation for transactions

This implements the core banking functionality with user authentication,
allowing multiple accounts to be managed securely.

Co-Authored-By: Claude Haiku 4.5 <noreply@anthropic.com>

---

docs: Add comprehensive documentation

- README with features and usage
- QUICKSTART for 2-minute setup
- CONTRIBUTING guide for developers
- Module documentation for each package

Improve accessibility for new users and contributors.

Co-Authored-By: Claude Haiku 4.5 <noreply@anthropic.com>

---

test: Add test suite with pytest

- Unit tests for core modules
- Integration tests for workflows
- Fixtures for test data
- 85% coverage target

Ensure code quality and prevent regressions.

Co-Authored-By: Claude Haiku 4.5 <noreply@anthropic.com>
```

## GitHub Configuration

**For Python projects:**
- `.gitignore`: Python template (venv, __pycache__, .egg, dist, build)
- Default branch: `main`
- Branch protection: Require PR reviews
- Topics: `python`, `library`/`tool`/`app`, project-specific

## Git Initialization

**Before creating commits, initialize git:**

```bash
# Check if global config exists
git config --global user.name  # Should return your name
git config --global user.email # Should return your email

# If not set globally, skill will ask to set locally:
git init
git config user.name "Your Name"
git config user.email "your@example.com"

# If already set globally, just:
git init
# Ready to create commits
```

## Workflow Summary

```
Python Project Upload Flow:
  1. Detect: Analyze project type (library/app/tool)
  2. Analyze: Scan files, understand purpose
  3. Suggest: 5 names based on project type
  4. Rename: Project folder + files
  5. Generate: README, QUICKSTART, CONTRIBUTING, module docs
  6. Initialize: git init (verify user config)
  7. Smart Commits: Group files logically (config → core → tests → docs)
  8. Create: GitHub repo (automated or manual)
  9. Configure: Python .gitignore, branch protection
  10. Push: Add remote and send all commits
  11. Success: Show GitHub URL and access instructions
```

## Type-Specific .gitignore

```
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Virtual environments
venv/
ENV/
env/
.venv

# IDE
.vscode/
.idea/
*.swp
*.swo

# Testing
.pytest_cache/
.coverage
htmlcov/

# Project specific
.DS_Store
*.log
```

## Next Steps After Upload

1. Add GitHub CI/CD (GitHub Actions for pytest)
2. Setup automatic releases
3. Add PyPI publishing (if library)
4. Configure code coverage badges
5. Setup documentation site (Read the Docs)
6. Add linting/formatting checks

## Common Issues

**Issue:** Python version not detected
**Solution:** Check python --version, ensure .python-version file exists

**Issue:** Dependencies missing from requirements.txt
**Solution:** Run `pip freeze > requirements.txt` before uploading

**Issue:** Tests not recognized
**Solution:** Ensure tests/ directory with `test_*.py` or `*_test.py` files

**Issue:** Type hints missing
**Solution:** Add `from typing import ...` to modules before uploading

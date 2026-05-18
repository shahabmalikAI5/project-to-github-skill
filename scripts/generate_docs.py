#!/usr/bin/env python3
"""
Generate documentation files based on project type.
"""

import json
from typing import Dict, List, Tuple

def generate_readme(project_name: str, project_type: str, analysis: Dict) -> str:
    """Generate README.md based on project type."""

    description = analysis.get('description', 'Project description')

    if project_type == 'python':
        return f"""# {project_name.replace('-', ' ').title()}

{description}

## Features

- Feature 1
- Feature 2
- Feature 3

## Installation

```bash
pip install -r requirements.txt
```

## Quick Start

```python
from {analysis['modules'][0] if analysis['modules'] else 'module'} import main
main()
```

## Usage

[Usage documentation]

## Development

```bash
pip install -r requirements-dev.txt
pytest
```

## Requirements

Python 3.8+

## License

MIT
"""

    elif project_type == 'nodejs':
        return f"""# {project_name.replace('-', ' ').title()}

{description}

## Features

- Feature 1
- Feature 2
- Feature 3

## Installation

```bash
npm install
npm run dev
```

## Quick Start

[Quick start instructions]

## Build

```bash
npm run build
npm run preview
```

## Development

- `npm run dev` - Start dev server
- `npm run build` - Build for production
- `npm run lint` - Check code style
- `npm run test` - Run tests

## License

MIT
"""

    elif project_type == 'skill':
        return f"""# {project_name.replace('-', ' ').title()} Skill

{description}

## What This Skill Does

- Capability 1
- Capability 2
- Capability 3

## When to Use

[When to use this skill]

## Features

- Advanced feature 1
- Advanced feature 2

## Installation

[Installation instructions]

## How It Works

[Detailed explanation]

## Examples

### Example 1

[Example usage]

## Contributing

Guidelines for improving this skill.

## License

MIT
"""

    elif project_type == 'tutorial':
        return f"""# {project_name.replace('-', ' ').title()}

{description}

## What You'll Learn

- Concept 1
- Concept 2
- Concept 3

## Prerequisites

- Prerequisite 1
- Prerequisite 2

## Course Structure

1. **Section 1: Introduction** (10 min)
2. **Section 2: Fundamentals** (30 min)
3. **Section 3: Practice** (45 min)
4. **Section 4: Advanced** (60 min)

## Time Required

Estimated: 2-3 hours

## Getting Started

1. Read prerequisites
2. Start with section 1
3. Work through each section
4. Complete exercises

## Code Examples

All code in `examples/` directory.

## Tips

- Take notes
- Try variations
- Complete exercises

## License

CC-BY-4.0
"""

    elif project_type == 'documentation':
        return f"""# {project_name.replace('-', ' ').title()}

{description}

## Contents

- [Getting Started](docs/01_getting_started.md)
- [Concepts](docs/02_concepts.md)
- [How-To Guides](docs/03_guides.md)
- [Reference](docs/04_reference.md)

## Quick Links

[Link 1] | [Link 2] | [Link 3]

## For First-Time Readers

Start with: Getting Started section

## By Role

- **Users**: [User Guide](docs/03_guides.md)
- **Developers**: [Developer Guide](docs/02_concepts.md)
- **Operators**: [Operations Manual](docs/ops.md)

## Contributing

Help improve this documentation!

## License

CC-BY-4.0
"""

    elif project_type == 'webapp':
        return f"""# {project_name.replace('-', ' ').title()}

{description}

## Features

- Feature 1
- Feature 2
- Feature 3

## Demo

[Live demo link]

## Getting Started

### Prerequisites

- Node.js 16+
- npm or yarn

### Installation

```bash
npm install
npm run dev
```

Visit http://localhost:5173

## Build

```bash
npm run build
npm run preview
```

## Architecture

- Framework: React 18
- State: Redux Toolkit
- Styling: Tailwind CSS

## Development

- `npm run dev` - Start dev server
- `npm run build` - Build for production
- `npm run test` - Run tests

## Deployment

[Deployment instructions]

## License

MIT
"""

    else:  # General
        return f"""# {project_name.replace('-', ' ').title()}

{description}

## Overview

[Project overview and purpose]

## Features

- Feature 1
- Feature 2
- Feature 3

## Getting Started

[Installation and setup instructions]

## Usage

[How to use this project]

## Development

[Development setup]

## Contributing

[Contributing guidelines]

## License

MIT
"""

def generate_contributing(project_type: str) -> str:
    """Generate CONTRIBUTING.md based on project type."""

    if project_type == 'python':
        return """# Contributing

## Setup Development Environment

```bash
pip install -e .
pip install pytest pytest-cov
```

## Running Tests

```bash
pytest
pytest --cov
```

## Code Style

- PEP 8
- Type hints recommended
- Docstrings for functions/classes

## Submitting Changes

1. Create feature branch
2. Make changes + tests
3. Run: `pytest`, `black .`, `isort .`
4. Submit PR

## Testing

Write tests in `tests/` directory.

"""

    elif project_type == 'nodejs':
        return """# Contributing

## Setup Development Environment

```bash
npm install
npm run build
```

## Running Tests

```bash
npm test
npm run test:coverage
```

## Code Style

- ESLint configuration
- Prettier formatting
- Type safety (if TypeScript)

## Submitting Changes

1. Create feature branch
2. Make changes + tests
3. Run: `npm run lint`, `npm test`
4. Submit PR

## Testing

Write tests in `test/` directory.

"""

    elif project_type == 'skill':
        return """# Contributing to This Skill

## Skill Development

### File Structure

- SKILL.md - Main skill definition
- references/ - Detailed docs
- scripts/ - Helper implementations

### Making Changes

1. Edit SKILL.md for instructions
2. Update references/ for docs
3. Add scripts/ if new functionality
4. Test the skill
5. Submit PR

### Best Practices

- Keep SKILL.md under 500 lines
- Use progressive disclosure
- Reference docs clearly
- Document complex logic

## Reporting Issues

- Description of issue
- Steps to reproduce
- Expected vs actual behavior

## Feature Requests

- What feature
- Why you need it
- How it helps

"""

    else:
        return """# Contributing

## How to Contribute

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## Guidelines

- Clear commit messages
- Descriptive PR title
- Reference any issues
- Follow code style

## Code Review

- Be respectful
- Provide constructive feedback
- Ask questions if unclear

"""

if __name__ == '__main__':
    import sys

    if len(sys.argv) < 3:
        print("Usage: python generate_docs.py <project_name> <project_type> <analysis_json>")
        sys.exit(1)

    project_name = sys.argv[1]
    project_type = sys.argv[2]
    try:
        analysis = json.loads(sys.argv[3]) if len(sys.argv) > 3 else {}
    except:
        analysis = {}

    readme = generate_readme(project_name, project_type, analysis)
    contrib = generate_contributing(project_type)

    print("---README.md---")
    print(readme)
    print("\n---CONTRIBUTING.md---")
    print(contrib)

#!/usr/bin/env python3
"""
Create intelligent commit strategy based on project type and files.
"""

import json
from pathlib import Path
from typing import Dict, List, Any

def create_commit_strategy(project_path: str, project_type: str) -> List[Dict[str, Any]]:
    """
    Create intelligent commit strategy based on project type and files.
    Returns list of commits with files to include.
    """
    path = Path(project_path)
    files = {f.relative_to(path) for f in path.rglob('*') if f.is_file()}

    commits = []

    if project_type == 'python':
        # Python-specific commit strategy
        config_files = {f for f in files if f.name in ['pyproject.toml', 'setup.py', 'setup.cfg', '.python-version', 'requirements.txt']}
        py_files = {f for f in files if f.suffix == '.py'}
        test_files = {f for f in files if 'test' in f.name or f.parent.name == 'tests'}
        doc_files = {f for f in files if f.suffix == '.md'}

        # Commit 1: Configuration
        commits.append({
            'name': 'Initial project setup',
            'message': f"""feat: Initialize project setup

- Project configuration (pyproject.toml, setup.py)
- Python version specification
- Dependency requirements

Establish project foundation.""",
            'files': sorted([str(f) for f in config_files]),
        })

        # Commit 2: Core modules
        core_py = py_files - test_files
        if core_py:
            commits.append({
                'name': 'Core implementation',
                'message': f"""feat: Add core modules

- Main Python modules and packages
- Primary functionality

Implement core features.""",
                'files': sorted([str(f) for f in core_py]),
            })

        # Commit 3: Tests
        if test_files:
            commits.append({
                'name': 'Test suite',
                'message': f"""test: Add test suite

- Unit tests
- Test utilities and fixtures

Ensure code quality and reliability.""",
                'files': sorted([str(f) for f in test_files]),
            })

        # Commit 4: Documentation
        if doc_files:
            commits.append({
                'name': 'Documentation',
                'message': f"""docs: Add comprehensive documentation

- README with overview
- Contributing guidelines
- Module documentation

Improve project accessibility.""",
                'files': sorted([str(f) for f in doc_files]),
            })

    elif project_type == 'nodejs':
        # Node.js-specific commit strategy
        config_files = {f for f in files if f.name in ['package.json', 'tsconfig.json', 'webpack.config.js', 'vite.config.js']}
        src_files = {f for f in files if (f.parent.name == 'src' or 'src' in f.parts) and f.suffix in ['.js', '.ts', '.jsx', '.tsx']}
        test_files = {f for f in files if 'test' in f.name or 'spec' in f.name}
        doc_files = {f for f in files if f.suffix == '.md'}

        commits.append({
            'name': 'Project configuration',
            'message': f"""feat: Initialize Node.js project

- package.json with dependencies
- Build configuration
- TypeScript/Webpack setup

Set up development environment.""",
            'files': sorted([str(f) for f in config_files]),
        })

        if src_files:
            commits.append({
                'name': 'Source code',
                'message': f"""feat: Add application source code

- Components and modules
- Core functionality

Implement main application.""",
                'files': sorted([str(f) for f in src_files]),
            })

        if test_files:
            commits.append({
                'name': 'Tests',
                'message': f"""test: Add test suite

- Unit and integration tests
- Test utilities

Ensure code reliability.""",
                'files': sorted([str(f) for f in test_files]),
            })

        if doc_files:
            commits.append({
                'name': 'Documentation',
                'message': f"""docs: Add project documentation

- README with setup instructions
- Contributing guidelines

Improve accessibility.""",
                'files': sorted([str(f) for f in doc_files]),
            })

    elif project_type == 'skill':
        # Skill-specific commit strategy
        skill_files = {f for f in files if f.name == 'SKILL.md'}
        ref_files = {f for f in files if f.parent.name == 'references'}
        script_files = {f for f in files if f.parent.name == 'scripts'}
        doc_files = {f for f in files if f.suffix == '.md' and f.name not in ['SKILL.md']}

        if skill_files:
            commits.append({
                'name': 'Skill core',
                'message': f"""feat: Create skill core definition

- SKILL.md with instructions
- Primary workflow
- User guidance

Establish skill foundation.""",
                'files': sorted([str(f) for f in skill_files]),
            })

        if ref_files:
            commits.append({
                'name': 'Reference documentation',
                'message': f"""docs: Add reference documentation

- Detailed workflow guides
- API references
- Examples

Support skill users.""",
                'files': sorted([str(f) for f in ref_files]),
            })

        if script_files:
            commits.append({
                'name': 'Helper scripts',
                'message': f"""feat: Add supporting scripts

- Helper implementations
- Utilities
- Automation tools

Enhance skill capabilities.""",
                'files': sorted([str(f) for f in script_files]),
            })

        if doc_files:
            commits.append({
                'name': 'Documentation',
                'message': f"""docs: Add README and guides

- Skill overview
- Contributing guidelines

Improve accessibility.""",
                'files': sorted([str(f) for f in doc_files]),
            })

    elif project_type == 'tutorial':
        # Tutorial-specific commit strategy
        intro_files = {f for f in files if f.suffix == '.md' and any(x in f.name for x in ['intro', '01_', '02_'])}
        main_files = {f for f in files if f.suffix == '.md' and f not in intro_files}
        example_files = {f for f in files if f.parent.name == 'examples' or 'example' in f.name}
        doc_files = {f for f in files if f.name in ['README.md', 'CONTRIBUTING.md']}

        if intro_files or main_files:
            commits.append({
                'name': 'Tutorial content',
                'message': f"""content: Add tutorial content

- Introduction and fundamentals
- Main learning sections
- Progressive difficulty

Establish learning path.""",
                'files': sorted([str(f) for f in (intro_files | main_files)]),
            })

        if example_files:
            commits.append({
                'name': 'Examples',
                'message': f"""docs: Add code examples and exercises

- Runnable examples
- Practice exercises
- Solution files

Enable hands-on learning.""",
                'files': sorted([str(f) for f in example_files]),
            })

        if doc_files:
            commits.append({
                'name': 'Documentation',
                'message': f"""docs: Add README and contributing guide

- Tutorial overview
- Learning path
- Contributing guidelines

Improve accessibility.""",
                'files': sorted([str(f) for f in doc_files]),
            })

    else:
        # Default strategy: group by file type
        all_files = sorted([str(f) for f in files])
        commits.append({
            'name': 'Initial commit',
            'message': f"""feat: Initial project setup

- Project files and structure

Initialize project.""",
            'files': all_files,
        })

    return commits

if __name__ == '__main__':
    import sys

    if len(sys.argv) < 3:
        print("Usage: python create_commits.py <project_path> <project_type>")
        sys.exit(1)

    project_path = sys.argv[1]
    project_type = sys.argv[2]

    commits = create_commit_strategy(project_path, project_type)

    print(json.dumps(commits, indent=2))

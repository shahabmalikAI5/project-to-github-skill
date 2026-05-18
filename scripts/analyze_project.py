#!/usr/bin/env python3
"""
Analyze project structure and extract key information.
"""

import os
import re
from pathlib import Path
from typing import Dict, List, Any

def analyze_project(project_path: str, project_type: str) -> Dict[str, Any]:
    """
    Analyze project and extract key information based on type.
    """
    path = Path(project_path)
    analysis = {
        'name': path.name,
        'type': project_type,
        'description': '',
        'modules': [],
        'dependencies': [],
        'tools': [],
        'has_tests': False,
        'has_docs': False,
    }

    # Extract description from README
    readme_path = path / 'README.md'
    if readme_path.exists():
        with open(readme_path) as f:
            content = f.read()
            # Get first paragraph as description
            lines = [l.strip() for l in content.split('\n') if l.strip()]
            analysis['description'] = lines[0] if lines else ''
            analysis['has_docs'] = True

    # Python analysis
    if project_type == 'python':
        # Find all .py files
        py_files = list(path.glob('**/*.py'))
        analysis['modules'] = [f.stem for f in py_files if f.stem != '__init__']

        # Extract dependencies
        req_files = list(path.glob('*requirements*.txt'))
        for req_file in req_files:
            with open(req_file) as f:
                deps = [line.strip() for line in f if line.strip() and not line.startswith('#')]
                analysis['dependencies'].extend(deps)

        # Check for tests
        analysis['has_tests'] = any(path.glob('**/test_*.py')) or any(path.glob('**/tests/**'))

    # Node.js analysis
    elif project_type == 'nodejs':
        pkg_json = path / 'package.json'
        if pkg_json.exists():
            import json
            with open(pkg_json) as f:
                pkg = json.load(f)
                analysis['dependencies'] = list(pkg.get('dependencies', {}).keys())
                if 'description' in pkg:
                    analysis['description'] = pkg['description']
        analysis['has_tests'] = (path / 'test' / 'test.js').exists() or (path / 'tests').is_dir()

    # Skill analysis
    elif project_type == 'skill':
        skill_md = path / 'SKILL.md'
        if skill_md.exists():
            with open(skill_md) as f:
                content = f.read()
                # Extract description from frontmatter
                if '---' in content:
                    _, frontmatter, _ = content.split('---', 2)
                    match = re.search(r'description: (.+)', frontmatter)
                    if match:
                        analysis['description'] = match.group(1).strip()
        analysis['has_docs'] = (path / 'references').is_dir()

    # Tutorial analysis
    elif project_type == 'tutorial':
        md_files = sorted(list(path.glob('*.md')))
        analysis['modules'] = [f.stem for f in md_files]
        analysis['has_docs'] = len(md_files) > 0
        # Look for example directories
        if (path / 'examples').is_dir():
            examples = list((path / 'examples').glob('*'))
            analysis['tools'] = [e.name for e in examples]

    # Documentation analysis
    elif project_type == 'documentation':
        md_files = list(path.glob('**/*.md'))
        analysis['modules'] = [f.relative_to(path).with_suffix('') for f in md_files]
        analysis['has_docs'] = len(md_files) > 0

    # Web app analysis
    elif project_type == 'webapp':
        src_dir = path / 'src'
        if src_dir.exists():
            components = list(src_dir.glob('**/*.tsx')) + list(src_dir.glob('**/*.jsx'))
            analysis['modules'] = [f.stem for f in components[:5]]  # Top 5
        analysis['has_tests'] = any(path.glob('**/*.test.ts')) or any(path.glob('**/*.test.js'))

    return analysis

if __name__ == '__main__':
    import sys
    import json

    if len(sys.argv) < 3:
        print("Usage: python analyze_project.py <project_path> <project_type>")
        sys.exit(1)

    project_path = sys.argv[1]
    project_type = sys.argv[2]
    analysis = analyze_project(project_path, project_type)

    print(json.dumps(analysis, indent=2, default=str))

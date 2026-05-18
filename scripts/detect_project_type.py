#!/usr/bin/env python3
"""
Detect project type from file structure.
Identifies: Python, Node.js, Skill, MCP, Agent, Tutorial, Documentation, Web App, etc.
"""

import os
import json
from pathlib import Path
from typing import Dict, List, Tuple

def detect_project_type(project_path: str) -> Tuple[str, float, Dict]:
    """
    Detect project type and return type with confidence and details.

    Returns:
        (type, confidence 0-1, details dict)
    """
    path = Path(project_path)
    files = {f.name for f in path.rglob('*') if f.is_file()}
    dirs = {d.name for d in path.rglob('*') if d.is_dir()}

    scores = {
        'python': 0.0,
        'nodejs': 0.0,
        'skill': 0.0,
        'mcp': 0.0,
        'agent': 0.0,
        'tutorial': 0.0,
        'documentation': 0.0,
        'webapp': 0.0,
        'monorepo': 0.0,
    }

    # Python detection
    if 'pyproject.toml' in files or 'setup.py' in files or 'requirements.txt' in files:
        scores['python'] += 0.4
    py_files = len([f for f in files if f.endswith('.py')])
    if py_files > 0:
        scores['python'] += min(0.3, py_files * 0.05)

    # Node.js detection
    if 'package.json' in files:
        scores['nodejs'] += 0.5
    js_files = len([f for f in files if f.endswith(('.js', '.ts', '.jsx', '.tsx'))])
    if js_files > 0:
        scores['nodejs'] += min(0.2, js_files * 0.02)
    if 'webpack.config.js' in files or 'vite.config.js' in files:
        scores['webapp'] += 0.2

    # Skill detection
    if 'SKILL.md' in files:
        scores['skill'] += 0.5
    if 'references' in dirs or 'scripts' in dirs:
        scores['skill'] += 0.2

    # MCP detection
    if 'tools.json' in files or 'server.py' in files or 'server.ts' in files:
        scores['mcp'] += 0.3
    if 'index.ts' in files and 'package.json' in files:
        scores['mcp'] += 0.1

    # Tutorial detection
    md_files = len([f for f in files if f.endswith('.md')])
    if md_files > py_files + js_files:  # More markdown than code
        scores['tutorial'] += 0.3

    # Numbered sections pattern (strong signal for tutorials)
    numbered_md = len([f for f in files if f[0].isdigit() and f.endswith('.md')])
    if numbered_md >= 2:
        scores['tutorial'] += 0.25  # Increased weight
    elif numbered_md == 1:
        scores['tutorial'] += 0.1

    # Tutorial-specific keywords in filenames
    tutorial_keywords = ['intro', 'setup', 'tutorial', 'guide', 'lesson', 'chapter', 'exercise', 'example']
    tutorial_files = [f for f in files if any(kw in f.lower() for kw in tutorial_keywords)]
    if len(tutorial_files) >= 2:
        scores['tutorial'] += 0.15

    # Examples directory (strong tutorial signal)
    if 'examples' in dirs:
        scores['tutorial'] += 0.1

    # Documentation detection (distinguish from tutorial)
    # Documentation: no numbered sections, 'docs' directory, reference-style
    if md_files > (py_files + js_files) * 2 and numbered_md == 0:  # Way more markdown, no numbered sections
        scores['documentation'] += 0.3
    if 'docs' in dirs:
        scores['documentation'] += 0.2  # Strong signal
    # Reference-style keywords (not learning-oriented)
    doc_keywords = ['reference', 'api', 'spec', 'manual', 'handbook', 'guide']
    doc_files = [f for f in files if any(kw in f.lower() for kw in doc_keywords) and f.endswith('.md')]
    if len(doc_files) >= 2:
        scores['documentation'] += 0.1

    # Web app detection
    if 'index.html' in files or 'index.tsx' in files:
        scores['webapp'] += 0.3
    if 'public' in dirs or 'src' in dirs:
        scores['webapp'] += 0.1
    if any(f in files for f in ['webpack.config.js', 'vite.config.js', 'next.config.js']):
        scores['webapp'] += 0.2

    # Monorepo detection
    pkg_json_count = len([f for f in files if f == 'package.json'])
    py_project_count = len([f for f in files if f == 'pyproject.toml'])
    if pkg_json_count > 1 or py_project_count > 1:
        scores['monorepo'] += 0.4
    if 'pnpm-workspace.yaml' in files or 'lerna.json' in files:
        scores['monorepo'] += 0.3

    # Determine winner
    best_type = max(scores, key=scores.get)
    confidence = scores[best_type]

    # Return type, confidence, and file counts
    return best_type, confidence, {
        'python_files': py_files,
        'javascript_files': js_files,
        'markdown_files': md_files,
        'package_json_count': pkg_json_count,
        'pyproject_toml_count': py_project_count,
        'total_files': len(files),
    }

if __name__ == '__main__':
    import sys

    if len(sys.argv) < 2:
        print("Usage: python detect_project_type.py <project_path>")
        sys.exit(1)

    project_path = sys.argv[1]
    proj_type, confidence, details = detect_project_type(project_path)

    print(f"Type: {proj_type}")
    print(f"Confidence: {confidence:.1%}")
    print(f"Details: {json.dumps(details, indent=2)}")

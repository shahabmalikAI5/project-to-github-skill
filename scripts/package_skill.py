#!/usr/bin/env python3
"""
Package the project-to-github skill into a distributable .skill file.
A .skill file is a zip archive containing the skill and all its resources.
"""

import os
import shutil
import json
from pathlib import Path
from datetime import datetime

def package_skill(skill_dir: str, output_dir: str = None) -> str:
    """
    Package the skill into a .skill file.

    Args:
        skill_dir: Path to the skill directory
        output_dir: Directory to save the .skill file (defaults to skill_dir)

    Returns:
        Path to the created .skill file
    """
    skill_path = Path(skill_dir)

    if not skill_path.exists():
        raise FileNotFoundError(f"Skill directory not found: {skill_dir}")

    # Read SKILL.md to get metadata
    skill_md = skill_path / "SKILL.md"
    if not skill_md.exists():
        raise FileNotFoundError(f"SKILL.md not found in {skill_dir}")

    # Parse SKILL.md frontmatter for name and description
    with open(skill_md, 'r') as f:
        content = f.read()
        if content.startswith('---'):
            parts = content.split('---', 2)
            frontmatter = parts[1]
            # Extract name and description
            name = None
            description = None
            for line in frontmatter.split('\n'):
                if line.startswith('name:'):
                    name = line.split(':', 1)[1].strip()
                elif line.startswith('description:'):
                    description = line.split(':', 1)[1].strip()

            if not name:
                raise ValueError("Could not find 'name' in SKILL.md frontmatter")

    # Determine output directory
    if output_dir is None:
        output_dir = skill_dir
    else:
        os.makedirs(output_dir, exist_ok=True)

    # Create package file name
    package_name = f"{name}.skill"
    package_path = Path(output_dir) / package_name

    # Create metadata file
    metadata = {
        "name": name,
        "description": description,
        "version": "1.0.0",
        "created": datetime.now().isoformat(),
        "author": "shahabmalikAI5"
    }

    # Create temporary directory for packaging
    temp_dir = Path(skill_dir) / ".skill_temp"
    if temp_dir.exists():
        shutil.rmtree(temp_dir)
    temp_dir.mkdir()

    try:
        # Copy all files to temp directory (excluding .git, .skill_temp, etc.)
        exclude_dirs = {'.git', '.skill_temp', '__pycache__', '.pytest_cache', '.venv', 'venv'}
        exclude_files = {'.DS_Store', '*.pyc'}

        for item in skill_path.rglob('*'):
            # Skip excluded directories
            if any(part in exclude_dirs for part in item.relative_to(skill_path).parts):
                continue

            # Skip excluded file patterns
            if any(item.name.endswith(pattern.replace('*', '')) for pattern in exclude_files):
                continue

            # Copy files
            if item.is_file():
                rel_path = item.relative_to(skill_path)
                temp_file = temp_dir / rel_path
                temp_file.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(item, temp_file)

        # Add metadata file
        with open(temp_dir / 'metadata.json', 'w') as f:
            json.dump(metadata, f, indent=2)

        # Create zip archive
        shutil.make_archive(str(package_path.with_suffix('')), 'zip', temp_dir)

        # Rename to .skill
        zip_path = package_path.with_suffix('.zip')
        if zip_path.exists():
            zip_path.rename(package_path)

        print(f"✓ Skill packaged successfully: {package_path}")
        print(f"  Name: {name}")
        print(f"  Size: {package_path.stat().st_size / 1024:.1f} KB")

        return str(package_path)

    finally:
        # Clean up temporary directory
        if temp_dir.exists():
            shutil.rmtree(temp_dir)

if __name__ == '__main__':
    import sys

    if len(sys.argv) < 2:
        # Default to current directory's parent (skill directory)
        skill_dir = str(Path(__file__).parent.parent)
    else:
        skill_dir = sys.argv[1]

    output_dir = sys.argv[2] if len(sys.argv) > 2 else None

    try:
        result = package_skill(skill_dir, output_dir)
        print(f"Package saved to: {result}")
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)

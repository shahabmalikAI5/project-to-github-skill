#!/usr/bin/env python3
"""
Generate naming suggestions for projects based on type and analysis.
"""

import json
import re
from typing import List, Dict, Any

def suggest_names(project_analysis: Dict[str, Any]) -> List[str]:
    """
    Generate 5 naming suggestions based on project analysis.
    """
    proj_type = project_analysis.get('type', 'general')
    description = project_analysis.get('description', '')
    modules = project_analysis.get('modules', [])

    suggestions = []

    # Extract key words from description
    description_lower = description.lower()
    words = re.findall(r'\b[a-z]{3,}\b', description_lower)
    key_words = [w for w in words if w not in ['the', 'and', 'for', 'with', 'from']][:3]

    # Type-specific naming patterns
    if proj_type == 'python':
        base_names = [
            f"{'-'.join(key_words[:2])}-toolkit" if len(key_words) >= 2 else "python-tools",
            f"{modules[0] if modules else 'utility'}-system",
            "data-processing-suite",
            f"{key_words[0]}-automation" if key_words else "python-automation",
            f"{key_words[0]}-framework" if key_words else "python-framework",
        ]

    elif proj_type == 'nodejs':
        base_names = [
            f"{'-'.join(key_words[:2])}-app" if len(key_words) >= 2 else "web-app",
            "javascript-toolkit",
            f"{modules[0] if modules else 'utility'}-service",
            f"{key_words[0]}-platform" if key_words else "app-platform",
            "fullstack-solution",
        ]

    elif proj_type == 'skill':
        base_names = [
            f"{'-'.join(key_words[:2])}-skill" if len(key_words) >= 2 else "claude-skill",
            f"{key_words[0]}-assistant" if key_words else "ai-assistant",
            "advanced-agent",
            "automation-skill",
            "utility-helper",
        ]

    elif proj_type == 'mcp':
        base_names = [
            f"{'-'.join(key_words[:2])}-mcp" if len(key_words) >= 2 else "tools-server",
            "mcp-integration",
            f"{key_words[0]}-connector" if key_words else "service-connector",
            "claude-integration",
            "protocol-server",
        ]

    elif proj_type == 'tutorial':
        base_names = [
            f"{'-'.join(key_words[:2])}-guide" if len(key_words) >= 2 else "learning-guide",
            f"{modules[0] if modules else 'tutorial'}-course",
            "complete-handbook",
            "step-by-step-tutorial",
            "mastery-guide",
        ]

    elif proj_type == 'documentation':
        base_names = [
            f"{'-'.join(key_words[:2])}-handbook" if len(key_words) >= 2 else "documentation",
            "knowledge-base",
            "reference-guide",
            "technical-docs",
            "best-practices-guide",
        ]

    elif proj_type == 'webapp':
        base_names = [
            f"{'-'.join(key_words[:2])}-app" if len(key_words) >= 2 else "web-application",
            "interactive-dashboard",
            "responsive-platform",
            "modern-ui",
            "feature-rich-app",
        ]

    elif proj_type == 'monorepo':
        base_names = [
            f"{'-'.join(key_words[:2])}-monorepo" if len(key_words) >= 2 else "unified-platform",
            "multi-package-suite",
            "integrated-ecosystem",
            "platform-foundation",
            "service-platform",
        ]

    else:  # General/default
        base_names = [
            f"{'-'.join(key_words[:2])}-project" if len(key_words) >= 2 else "project",
            "awesome-project",
            "toolkit",
            "utilities",
            "solutions",
        ]

    # Clean up and make unique
    seen = set()
    for name in base_names:
        clean_name = name.lower().replace('_', '-').replace(' ', '-')
        # Remove consecutive hyphens
        clean_name = re.sub(r'-+', '-', clean_name)
        # Remove leading/trailing hyphens
        clean_name = clean_name.strip('-')

        if clean_name not in seen and len(clean_name) > 2:
            seen.add(clean_name)
            suggestions.append(clean_name)

    # Ensure we have 5 suggestions
    while len(suggestions) < 5:
        suggestions.append(f"project-{len(suggestions) + 1}")

    return suggestions[:5]

if __name__ == '__main__':
    import sys

    if len(sys.argv) < 2:
        print("Usage: python suggest_names.py <analysis_json>")
        sys.exit(1)

    try:
        analysis = json.loads(sys.argv[1])
    except json.JSONDecodeError:
        print("Error: Invalid JSON input")
        sys.exit(1)

    suggestions = suggest_names(analysis)
    print(json.dumps(suggestions, indent=2))

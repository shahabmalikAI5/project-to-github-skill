# Skill Workflow

Complete workflow for uploading Claude Skills to GitHub.

## Detection

Recognized by:
- `SKILL.md` file (required)
- `references/` directory with documentation
- `scripts/` directory with implementation
- `.skill` file (packaged skill)

## Analysis

For Skills, the skill analyzes:

1. **SKILL.md structure**
   - Frontmatter (name, description, compatibility)
   - Main instructions and capability overview
   - Complexity and scope

2. **References directory**
   - Number and types of reference files
   - Documentation quality and completeness

3. **Scripts directory**
   - Helper scripts and their purposes
   - Dependencies and complexity

4. **Assets (if any)**
   - Templates, icons, configurations
   - External resources

## Naming Suggestions

**Skill naming patterns:**

- `my-skill-v1` → `advanced-data-analyzer`, `document-summarizer-pro`, `code-reviewer`
- `helper` → `productivity-assistant`, `workflow-optimizer`, `task-automator`
- `tool` → `pdf-converter`, `code-formatter`, `api-tester`

## Documentation Generated

### README.md
```markdown
# Skill Name

Brief description of what the skill does.

## What This Skill Does

- Feature 1
- Feature 2
- Feature 3

## When to Use

Describe when users should invoke this skill.

## Features

- Advanced feature A
- Advanced feature B

## Installation

Instructions for installing the skill.

## Quick Start

Example of using the skill:
```
/skill-name your-input
```

## How It Works

Explain the workflow and approach.

## Customization

How users can customize behavior.

## Examples

Multiple examples of skill usage.

## Contributing

Guidelines for improving the skill.

## License
MIT
```

### CONTRIBUTING.md
```markdown
# Contributing to This Skill

## Skill Development

### File Structure
- SKILL.md - Main skill definition
- references/ - Additional documentation
- scripts/ - Helper implementations
- assets/ - Templates and resources

### Making Changes

1. Edit SKILL.md for instructions
2. Update references/ for detailed docs
3. Add scripts/ if new functionality
4. Test with: `/skill-name test-input`
5. Submit improvements

### Best Practices

- Keep SKILL.md under 500 lines
- Use progressive disclosure
- Reference docs clearly
- Test edge cases
- Document complex logic

## Reporting Issues

Description → Steps to reproduce → Expected vs actual

## Feature Requests

What you want → Why you want it → How it helps
```

## Intelligent Commits

Skills are grouped by:

### Small Skill (Core only, <50 lines)
```
Commit 1: Skill foundation
  - SKILL.md with core functionality
  - Basic description and usage

Commit 2: Documentation and examples
  - README with examples
  - CONTRIBUTING guide
```

### Medium Skill (With helpers, 50-200 lines)
```
Commit 1: Skill structure
  - SKILL.md with main instructions

Commit 2: References and documentation
  - references/ with detailed workflows
  - Setup and troubleshooting guides

Commit 3: Scripts and utilities
  - scripts/ with helper implementations
  - Examples and templates
```

### Complex Skill (Advanced features, 200+ lines)
```
Commit 1: Skill core
  - SKILL.md with primary workflow

Commit 2: Reference documentation
  - references/ with detailed guides
  - Workflow examples

Commit 3: Supporting scripts
  - scripts/ implementations
  - Helper functions

Commit 4: Assets and examples
  - assets/ templates and configs
  - Full usage examples
  - README and contributing guides
```

## Example Commit Messages

```
feat: Add advanced data analyzer skill

SKILL.md:
- Analyze data structures and patterns
- Generate insights and recommendations
- Suggest improvements
- Detailed workflow for different data types

This skill helps users understand complex datasets quickly.

Co-Authored-By: Claude Haiku 4.5 <noreply@anthropic.com>

---

docs: Add skill documentation and examples

- README with full feature list
- CONTRIBUTING guide for developers
- Example workflows for common use cases
- Setup instructions

Improve usability for new users.

Co-Authored-By: Claude Haiku 4.5 <noreply@anthropic.com>

---

refactor: Improve skill structure and progressive disclosure

- Reorganize SKILL.md for clarity
- Add table of contents to long sections
- Link to references/ appropriately
- Better step-by-step guidance

Make skill more accessible.

Co-Authored-By: Claude Haiku 4.5 <noreply@anthropic.com>
```

## GitHub Configuration

**For Skills:**
- `.gitignore`: Skill-specific patterns
- Default branch: `main`
- Branch protection: Require PR reviews
- Topics: `claude-skill`, `automation`, specific domain

## Skill .gitignore

```
# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db

# Skill-specific
.skill/
dist/
build/
*.pyc
__pycache__/

# Logs
*.log
.claude/

# Testing
.test_outputs/
debug/
```

## Workflow Summary

```
Skill Upload Flow:
  1. Detect: Identify as Claude Skill (SKILL.md structure)
  2. Analyze: Review instructions, references, scripts
  3. Suggest: 5 names based on skill functionality
  4. Rename: Skill folder
  5. Generate: README, CONTRIBUTING, setup docs
  6. Initialize: git init
  7. Smart Commits: Group by core → references → scripts → assets
  8. Create: GitHub repo (automated or manual)
  9. Configure: Skill .gitignore, branch protection
  10. Push: All files and documentation
  11. Success: Show GitHub URL and installation instructions
```

## Type-Specific .gitignore

```
# Skill packaging
*.skill
skill-dist/
build/

# Development
.skill_dev/
test_outputs/
debug_logs/

# Python (if scripts use Python)
__pycache__/
*.pyc
.venv/
venv/

# Node (if scripts use Node)
node_modules/
package-lock.json

# IDE
.vscode/
.idea/
*.swp

# OS
.DS_Store
```

## Publishing Options

After uploading to GitHub:

1. **Share GitHub URL** - Users clone and install
2. **Package as .skill file** - Use skill-creator's packaging
3. **Submit to skill registry** - If Anthropic has one
4. **Publish documentation** - ReadTheDocs or GitHub Pages

## Common Skill Issues

**Issue:** SKILL.md too long (>500 lines)
**Solution:** Move details to references/, link clearly

**Issue:** Unclear when to use skill
**Solution:** Add "When to Use" section with specific trigger phrases

**Issue:** Missing examples
**Solution:** Add example workflows in README and CONTRIBUTING

**Issue:** Dependencies unclear
**Solution:** List in frontmatter `compatibility:` field

## Next Steps After Upload

1. Create skill installation instructions
2. Document trigger phrases for better discovery
3. Setup skill badge for README
4. Link to skill from portfolio/website
5. Get feedback and iterate

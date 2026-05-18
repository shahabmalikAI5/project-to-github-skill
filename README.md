# Project-to-GitHub Skill

**Universal automation for uploading ANY project type to GitHub.**

## Overview

This skill automates the complete workflow for uploading projects to GitHub:
- Auto-detects project type (Python, Node.js, Skill, MCP, Agent, Tutorial, etc.)
- Analyzes project structure and purpose
- Suggests meaningful names
- Generates type-appropriate documentation
- Creates intelligent commits
- Sets up GitHub repos with branch protection
- Handles both new and existing repositories

## Project Structure

```
project-to-github/
├── SKILL.md                    # Main skill definition (lean, progressive disclosure)
├── evals/
│   └── evals.json             # Test cases for evaluation
├── references/                # Detailed workflows by project type
│   ├── python_workflow.md
│   ├── nodejs_workflow.md
│   ├── skill_workflow.md
│   ├── mcp_workflow.md
│   ├── agent_workflow.md
│   ├── tutorial_workflow.md
│   ├── docs_workflow.md
│   ├── webapp_workflow.md
│   ├── monorepo_workflow.md
│   ├── setup.md
│   ├── troubleshooting.md
│   └── git_concepts.md
└── scripts/                   # Reusable analysis and generation tools
    ├── detect_project_type.py
    ├── analyze_project.py
    ├── suggest_names.py
    ├── generate_docs.py
    └── create_commits.py
```

## Design Principles

### 1. Progressive Disclosure
- **SKILL.md:** Quick overview, key capabilities, how to invoke (lean)
- **references/:** Detailed workflows loaded as needed
- **scripts/:** Heavy lifting done in reusable scripts

### 2. Project Type Detection
Automatically identifies:
- **Python:** pyproject.toml, setup.py, .py files
- **Node.js:** package.json, .js/.ts files
- **Skill:** SKILL.md, references/, scripts/
- **MCP:** FastMCP or MCP SDK structure
- **Agent:** Agent config files
- **Tutorial:** .md-heavy with code examples
- **Documentation:** Pure .md files
- **Web App:** HTML, React, Vue, frameworks
- **Monorepo:** Multiple package managers
- And more...

### 3. Type-Specific Workflows
Each project type has:
- Custom analysis strategy
- Appropriate documentation templates
- Logical commit grouping
- Type-specific .gitignore

### 4. User Approval at Every Step
- Type detection (confirm)
- Naming suggestions (pick)
- Documentation (review/edit)
- Commit messages (approve/edit)
- Git commands (confirm before execute)

## Test Cases

Three evaluation scenarios:

1. **Python Package** (`eval-1`)
   - Detect: Python project with multiple modules
   - Output: Renamed project, Python docs, 4 commits, GitHub repo

2. **Skill** (`eval-2`)
   - Detect: Claude Skill (SKILL.md structure)
   - Output: Renamed skill, skill docs, 3 commits, GitHub repo

3. **Tutorial** (`eval-3`)
   - Detect: Tutorial/guide (markdown-heavy)
   - Output: Renamed tutorial, tutorial docs, 2 commits, GitHub repo

## Evaluation Method

Using local `claude -p` (not subagents):

```bash
# Run test cases with the skill
claude -p "Your test prompt here"

# The skill will:
# 1. Process the test case
# 2. Show outputs inline
# 3. Allow for quick feedback
```

## Implementation TODO

- [ ] Create `references/python_workflow.md`
- [ ] Create `references/nodejs_workflow.md`
- [ ] Create `references/skill_workflow.md`
- [ ] Create `references/mcp_workflow.md`
- [ ] Create `references/agent_workflow.md`
- [ ] Create `references/tutorial_workflow.md`
- [ ] Create `references/docs_workflow.md`
- [ ] Create `references/webapp_workflow.md`
- [ ] Create `references/monorepo_workflow.md`
- [ ] Create `references/setup.md`
- [ ] Create `references/troubleshooting.md`
- [ ] Create `references/git_concepts.md`
- [ ] Create `scripts/detect_project_type.py`
- [ ] Create `scripts/analyze_project.py`
- [ ] Create `scripts/suggest_names.py`
- [ ] Create `scripts/generate_docs.py`
- [ ] Create `scripts/create_commits.py`
- [ ] Run test cases with `claude -p`
- [ ] Collect feedback
- [ ] Iterate and improve

## Key Decisions

1. **Progressive Disclosure:** SKILL.md stays <300 lines, details in references/
2. **Project Type Agnostic:** Handles any project type
3. **Local Evaluation:** Use `claude -p` for quick iteration
4. **User Approval:** Every major step asks for confirmation
5. **Smart Defaults:** Type-aware docs, commits, and configuration

## Next Steps

1. Create reference files for each project type
2. Create analysis and generation scripts
3. Run test cases locally with `claude -p`
4. Iterate based on feedback
5. Optimize skill description for better triggering
6. Package final skill


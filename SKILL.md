---
name: project-to-github
description: Universal project-to-GitHub automation for ANY project type. Handles Python packages, Node.js apps, Skills, MCPs, Agents, Tutorials, Documentation, Software, ML projects, and more. Auto-detects project type, analyzes structure, suggests names, generates appropriate documentation, creates intelligent commits, sets up GitHub repos with branch protection, and pushes everything. Use when uploading ANY type of project to GitHub — whether it's a new project needing setup or an existing project needing updates. Triggers on "upload to GitHub", "push to GitHub", "set up GitHub repo", "I have a project", or project paths.
compatibility: Requires git, GitHub CLI (gh), SSH key configured
---

# Universal Project-to-GitHub Automation

Automate uploading and updating ANY type of project to GitHub — from coding projects to skills, tutorials, MCPs, and documentation.

## Quick Overview

**New Project?** → Detect Type → Analyze → Naming → Docs → Commits → GitHub → Push  
**Existing Project?** → Pull → Commit → Push

## Supported Project Types

✅ **Coding Projects:** Python, JavaScript/Node.js, Go, Rust, Java, C++, PHP, Ruby, etc.  
✅ **Claude Ecosystem:** Skills, Commands, Agents, MCPs (FastMCP, MCP SDK)  
✅ **Content:** Tutorials, Blogs, Guides, Technical Documentation  
✅ **Applications:** Web apps (React, Vue), Desktop, Mobile, Full-stack  
✅ **Data & ML:** Datasets, Models, Research projects, Pipelines  
✅ **Other:** Any mixed-type project, monorepos, libraries, frameworks

## When to Use

- 📦 Upload a new local project to GitHub (first time)
- 🔄 Push updates to an existing GitHub project
- 📚 Publish tutorials, guides, or documentation
- 🛠️ Release a skill, MCP, or Claude tool
- 🎯 Organize a project before public release
- 💾 Batch upload multiple projects with consistent standards

## Workflow at a Glance

### New Repositories (First Time)

1. **Detect Type** — What kind of project is this? (Python, Node, Skill, Tutorial, etc.)
2. **Analyze** — Scan structure, files, and purpose
3. **Suggest Names** — 5 options for project name based on type
4. **Rename** — Apply your chosen name to project folder
5. **Generate Docs** — Type-appropriate documentation (README, quickstart, contributing, module docs)
6. **Initialize Git** — `git init` (checks if global config exists; prompts for local config if needed)
7. **Smart Commits** — Intelligent grouping into 3-5 commits with approved messages
8. **Create Repo** — New GitHub repository (automated or manual)
9. **Configure** — Set main branch, enable branch protection
10. **Push** — Add SSH remote and push everything

### Existing Repositories (Updates)

1. **Detect** — Verify it's already on GitHub
2. **Pull** — Get latest changes
3. **Commit** — Create commit for changes
4. **Push** — Send to GitHub

## Key Capabilities

### 1. Automatic Project Type Detection

Recognizes:
- **Python:** `pyproject.toml`, `setup.py`, `requirements.txt`, `.py` files
- **Node.js:** `package.json`, `.js`, `.ts`, `.jsx`, `.tsx` files
- **Skill:** `SKILL.md`, `references/`, `scripts/`, `.skill` files
- **MCP:** FastMCP/Anthropic structure, MCP SDK layout
- **Agent:** Agent configuration files, prompt structure
- **Tutorial:** Heavy `.md` files, code examples, minimal code
- **Documentation:** Pure `.md`, no code files
- **Go:** `go.mod`, `.go` files
- **Rust:** `Cargo.toml`, `.rs` files
- **Web App:** `index.html`, `src/`, framework configs
- **Monorepo:** Multiple package configurations
- **Mixed:** Multi-language projects

### 2. Type-Specific Analysis

**Python Project:**
```
Analyzes: Classes, functions, imports, docstrings
Generates: README, QUICKSTART, CONTRIBUTING, module docs
Commits: Config → Core features → Tests → Docs
```

**Skill:**
```
Analyzes: SKILL.md structure, references/, scripts/
Generates: SKILL.md validation, reference docs, usage guide
Commits: Skill structure → References → Scripts → Docs
```

**Tutorial:**
```
Analyzes: .md structure, code examples, learning flow
Generates: Overview, prerequisites, learning path
Commits: Content → Examples → Assets
```

**MCP Server:**
```
Analyzes: Tool definitions, implementation, architecture
Generates: README, Tool reference, Setup guide
Commits: Server setup → Tools implementation → Docs
```

### 3. Smart Commit Strategy

Based on project size and type:
- 2-3 files → 2 commits (config + content)
- 4-6 files → 3-4 commits (logical grouping)
- 7+ files → 5 commits (detailed breakdown)

Adjusts for project type (code vs docs vs mixed)

### 4. Type-Appropriate Documentation

**Python/Node Package:**
- README (features, installation, usage)
- QUICKSTART (get running in 2 min)
- CONTRIBUTING (dev setup, guidelines)
- Module/component docs

**Skill:**
- README (what the skill does)
- Setup/installation
- Workflow documentation
- Advanced features guide

**Tutorial:**
- Overview (what you'll learn)
- Prerequisites
- Learning path (step-by-step)
- Troubleshooting

**MCP Server:**
- README (server description)
- Tool reference (all available tools)
- Installation guide
- Example usage

**Documentation:**
- Table of contents
- Navigation structure
- Search-friendly organization

### 5. User Approval at Every Step

- **Type:** Confirm detected project type
- **Naming:** Suggestions → You pick
- **Docs:** Generated → You review/edit
- **Commits:** Messages → You approve/edit
- **Commands:** Git commands → You confirm

### 6. GitHub Configuration

Automatically:
- Sets `main` as default branch
- Enables branch protection (requires PR reviews)
- Configures appropriate `.gitignore` for project type
- Validates repository settings

---

## Complete Execution Workflow

When user invokes `/project-to-github`, follow this exact workflow:

### STEP 1: Verify Prerequisites
```
Verify:
✓ SSH key exists: ssh -T git@github.com
✓ Git configured: git config --global user.name/email
✓ Project exists at provided path

If any fail → Guide to references/setup.md
```

### STEP 2: Detect Repo Status (New or Existing?)
```bash
Check for .git folder:
  - .git + remote exists → Run EXISTING REPO WORKFLOW
  - .git but no remote → Run NEW REPO WORKFLOW
  - No .git → Run NEW REPO WORKFLOW (needs git init)
```

### STEP 3: NEW REPO WORKFLOW

#### 3a: Detect Project Type
```bash
$ python3 scripts/detect_project_type.py <project_path>

Output: {type, confidence, details}

If confidence < 60%:
  Ask: "I detected <type> (60% confidence). Is this correct?"
  → User confirms or specifies different type
```

#### 3b: Analyze Project Structure
```bash
$ python3 scripts/analyze_project.py <project_path> <type>

Output: {description, modules, dependencies, has_tests, has_docs}

Display to user:
"Project Analysis:
• Type: <type>
• Files: <count>
• Modules: [list]
• Has tests: yes/no
• Has docs: yes/no"
```

#### 3c: Suggest 5 Project Names
```bash
$ python3 scripts/suggest_names.py '<analysis_json>'

Output: [5 suggestions]

Display to user:
"I suggest these 5 names:
1. <name1> ← Recommended
2. <name2>
3. <name3>
4. <name4>
5. <name5>

Which do you prefer? (1-5 or type your own)"

User input → chosen_name
Then: mv <old_folder> <chosen_name>
```

#### 3d: Generate Documentation
```bash
$ python3 scripts/generate_docs.py <chosen_name> <type> '<analysis_json>'

Output: README.md, CONTRIBUTING.md, (+ type-specific docs)

Display to user:
"Generated documentation:
─────────────
<First 30 lines of README>
─────────────

Does this look good?
(1) Yes, save it
(2) Edit this
(3) Skip documentation"

If option 2 (edit):
  Show full README
  Get user edits
  Apply changes

Save all docs to project folder
```

#### 3e: Create Smart Commit Strategy
```bash
$ python3 scripts/create_commits.py <project_path> <type>

Output: [{name, message, files}, ...]

For EACH commit:
  Display:
  "─────────────────────────
  Commit <N>: <name>
  
  Message:
  <commit message>
  
  Files:
  <file list>
  ─────────────────────────
  
  Approve this commit?
  (1) Yes
  (2) Edit message
  (3) Skip"

If option 2 (edit):
  Show full message
  Get user edits
  Update message

Store all approved commits
```

#### 3f: Initialize Git & Create Commits
```bash
Verify git config:
  $ git config --global user.name
  $ git config --global user.email
  
If missing:
  Ask: "Set git config for this project?"
  $ git config user.name "<name>"
  $ git config user.email "<email>"

$ git init
$ git add .

For EACH approved commit:
  $ git commit -m "<message>"
  Display: "✓ Commit <N> created: <name>"
```

#### 3g: Create GitHub Repository
```
Ask user:
"How should I create the GitHub repository?

1. AUTOMATED (using gh CLI)
   - Requires: GitHub CLI installed
   - Fastest option

2. MANUAL (you create on GitHub.com)
   - More control
   - Requires opening browser

Choose (1 or 2):"

If option 1 (automated):
  Ask: "Repository name?" → Use: <chosen_name>
  Ask: "Visibility?" (Public/Private) → Public
  Ask: "License?" (MIT/Apache/GPL/None) → MIT
  Ask: "Description?" → Use: <project_description>
  
  $ gh repo create <name> \
    --public \
    --source=. \
    --remote=origin \
    --description "<desc>"
  
  If fails:
    Offer option 2 (manual)

If option 2 (manual):
  Display:
  "Go to https://github.com/new
  
  Fill in:
  • Repository name: <chosen_name>
  • Description: <description>
  • Visibility: Public
  • License: MIT
  
  ✓ Create repository
  
  Press ENTER when done..."
  
  Get GitHub username:
  "What's your GitHub username?"
  → Input: <username>
  
  $ git remote add origin git@github.com:<username>/<repo_name>.git
```

#### 3h: Configure GitHub Settings
```bash
$ git branch -M main

If gh CLI available:
  $ gh repo edit --default-branch main
  $ gh repo edit --add-topic "<topic1>" --add-topic "<topic2>"
  
  Try to enable branch protection:
  $ gh api repos/<user>/<repo>/branches/main/protection \
    -X PUT \
    -f required_pull_request_reviews='{"dismiss_stale_reviews":true}'
```

#### 3i: Push to GitHub
```
Display: "Pushing <N> commits to GitHub..."

$ git push -u origin main

If push fails:
  → Run: $ git pull origin main --rebase
  → Retry: $ git push origin main
  
Display: "✓ Successfully pushed <N> commits to GitHub!"
```

#### 3j: Success Summary
```
Display:
"
╔════════════════════════════════════════╗
║  ✓ PROJECT SUCCESSFULLY UPLOADED       ║
╚════════════════════════════════════════╝

Repository: https://github.com/<user>/<repo>
Branch: main (default)
Commits: <N> pushed
Protection: ✓ Enabled (requires PR reviews)

Quick start for others:
$ git clone git@github.com:<user>/<repo>.git
$ cd <repo>

Next steps:
1. Visit: https://github.com/<user>/<repo>
2. Add collaborators in Settings
3. Setup CI/CD (GitHub Actions)
4. Enable additional features

"
```

---

### STEP 4: EXISTING REPO WORKFLOW

#### 4a: Verify Remote Connection
```bash
$ git remote -v

If no origin:
  Ask: "Add GitHub remote?"
  Get username: "<user>/<repo>"
  $ git remote add origin git@github.com:<user>/<repo>.git

Verify: $ git pull origin main
Display: "✓ Connected to remote repository"
```

#### 4b: Pull Latest Changes
```bash
$ git pull origin main

Display: "✓ Latest changes pulled"
```

#### 4c: Detect Changes & Get Description
```bash
$ git status

Display modified/new files to user

Ask: "What changes are you making?"
Example: "Added user authentication", "Fixed bug in API", "Updated docs"

User input → change_description
```

#### 4d: Auto-Generate Commit Message
```
Analyze change_description:
• Extract key words
• Determine type (feat/fix/docs/refactor/test)
• Create message

Display to user:
"Proposed commit message:

<generated message>

Approve? (1) Yes (2) Edit (3) Custom"

If option 2 (edit):
  Show message for editing
  Get user edits
  
If option 3 (custom):
  Ask user to write message
```

#### 4e: Stage, Commit, Push
```bash
$ git status

Display: "Files to commit:"
<list of modified/new files>

Ask: "Stage all changes? (yes/no)"

If yes:
  $ git add .
  
$ git commit -m "<approved_message>"

Display: "✓ Commit created"

$ git push origin main

Display: "✓ Changes pushed to GitHub"
Show link: "https://github.com/<user>/<repo>/commit/<hash>"
```

---

## How to Use

### New Project
```bash
/project-to-github /path/to/your/project
```

### Existing Project Update
```bash
/project-to-github
# Skill detects local repo and offers update workflow
```

## Prerequisites (One-Time Setup)

✅ SSH key configured (`~/.ssh/id_ed25519`)  
✅ Git installed and working  
✅ GitHub SSH auth working (`ssh -T git@github.com`)  

**Git user config:**
- **If global config exists:** Just run skill, uses global config
  ```bash
  git config --global user.name  # Should show your name
  git config --global user.email # Should show your email
  ```
- **If global config missing:** Skill will ask for local config before `git init`

Optional (for automated repo creation):
- GitHub CLI: `gh auth login`

## Example Outputs

### Python Project → GitHub
```
✓ Project type: Python Package
✓ Project renamed: ml_experiment → neural-net-research
✓ Documentation generated: README, QUICKSTART, CONTRIBUTING, 3 module docs
✓ 4 commits created with messages
✓ GitHub repo: https://github.com/shahabmalikAI5/neural-net-research
✓ Branch protection: Enabled
✓ Pushed successfully
```

### Skill → GitHub
```
✓ Project type: Claude Skill
✓ Project renamed: my-skill-v1 → advanced-data-analyzer
✓ Documentation generated: Setup guide, workflow docs, tool reference
✓ 3 commits created (Skill → References → Scripts)
✓ GitHub repo: https://github.com/shahabmalikAI5/advanced-data-analyzer
✓ Branch protection: Enabled
✓ Pushed successfully
```

### Tutorial → GitHub
```
✓ Project type: Tutorial/Guide
✓ Project renamed: python_tutorial_draft → python-web-scraping-guide
✓ Documentation generated: Overview, learning path, prerequisites
✓ 2 commits (Content → Examples)
✓ GitHub repo: https://github.com/shahabmalikAI5/python-web-scraping-guide
✓ Pushed successfully
```

### Existing Project Update
```
✓ Detected existing repo: interactive-oop-labs
✓ Changes pulled
✓ Commit: "docs: Add module documentation"
✓ Pushed to GitHub
✓ Link: https://github.com/shahabmalikAI5/interactive-oop-labs
```

## Detailed Workflows by Type

For step-by-step details on your specific project type:

- **Python Package** → `references/python_workflow.md`
- **Node.js Project** → `references/nodejs_workflow.md`
- **Skill** → `references/skill_workflow.md`
- **MCP Server** → `references/mcp_workflow.md`
- **Agent** → `references/agent_workflow.md`
- **Tutorial** → `references/tutorial_workflow.md`
- **Documentation** → `references/docs_workflow.md`
- **Web App** → `references/webapp_workflow.md`
- **Monorepo** → `references/monorepo_workflow.md`

## Tips

1. Have project path ready or invoke from within project directory
2. Review naming suggestions — they become your GitHub URL
3. Edit commit messages if they don't match your intent
4. Branch protection prevents accidental commits to `main`
5. Always use SSH URLs, not HTTPS
6. For monorepos, specify which part to upload

## Next: Get Started

```bash
# Option 1: New project
/project-to-github /mnt/d/Data_all/my-project

# Option 2: Existing project (from within repo)
cd /mnt/d/Data_all/existing-project
/project-to-github

# Option 3: Update description
/project-to-github "Add new feature X to existing project"
```

## Troubleshooting

**SSH not working?** → Read `references/troubleshooting.md`  
**Git config missing?** → Read `references/setup.md`  
**GitHub CLI issues?** → Read `references/troubleshooting.md`  
**Wrong project type detected?** → Specify in initial prompt  

---

*This skill handles any project type you throw at it — from tiny scripts to large frameworks, from documentation to ML models. If it's a project and you want it on GitHub, this skill can help.*

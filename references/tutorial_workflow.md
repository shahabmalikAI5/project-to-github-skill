# Tutorial/Guide Workflow

Complete workflow for uploading tutorials, guides, and educational content to GitHub.

## Detection

Recognized by:
- Majority of files are `.md` (markdown)
- Minimal code files or code examples only
- Hierarchical structure (01_intro.md, 02_setup.md, etc.)
- README with learning objectives
- examples/ or code/ directory (optional)

## Analysis

For tutorials, the skill analyzes:

1. **Content structure**
   - Number of sections/chapters
   - Learning progression
   - Depth and complexity

2. **Code examples**
   - Type of code (Python, JavaScript, etc.)
   - Integration with content
   - Completeness

3. **Learning objectives**
   - What readers will learn
   - Target audience level
   - Prerequisites

4. **Assets**
   - Diagrams, images
   - Code examples
   - Practice exercises

## Naming Suggestions

**Tutorial naming patterns:**

- `python_tutorial_draft` → `python-web-scraping-guide`, `machine-learning-fundamentals`, `async-python-tutorial`
- `web_dev` → `complete-web-development-path`, `frontend-bootcamp`, `full-stack-javascript`
- `guide` → `docker-deployment-guide`, `kubernetes-for-beginners`, `git-mastery-handbook`

## Documentation Generated

### README.md
```markdown
# Tutorial Name

Brief overview of what readers will learn.

## What You'll Learn

- Concept 1
- Concept 2
- Concept 3

## Prerequisites

- Required knowledge
- Tools to install
- Experience level

## Course Structure

1. **Section 1: Introduction** (10 min)
   - What and why
   - Learning objectives

2. **Section 2: Fundamentals** (30 min)
   - Core concepts
   - Basic examples

3. **Section 3: Practical Application** (45 min)
   - Real-world examples
   - Hands-on exercises

4. **Section 4: Advanced Topics** (60 min)
   - Complex scenarios
   - Optimization

## Time Required

Estimated completion: 2-3 hours

## Getting Started

1. Read prerequisites
2. Start with 01_introduction.md
3. Work through each section
4. Complete practice exercises
5. Explore advanced topics

## Code Examples

All code is in `examples/` directory.
To run: `python examples/example_name.py`

## Tips for Learning

- Take notes as you go
- Type out code examples
- Experiment with variations
- Complete all exercises

## Feedback

Have suggestions? Open an issue or submit a PR!

## License
CC-BY-4.0 (Creative Commons)
```

### LEARNING_PATH.md
```markdown
# Learning Path

## Step 1: Prerequisites (15 min)
- Check knowledge requirements
- Install necessary tools
- Set up development environment

## Step 2: Fundamentals (45 min)
Read: 01_introduction.md, 02_concepts.md, 03_setup.md

Key concepts to understand:
- [ ] Concept A
- [ ] Concept B
- [ ] Concept C

## Step 3: Hands-On Practice (90 min)
Complete exercises in:
- examples/01_basic_example.py
- examples/02_intermediate.py
- examples/03_project.py

## Step 4: Projects (60+ min)
Build your own:
- Project idea from 04_projects.md
- Get feedback
- Iterate

## Step 5: Advanced Topics (60+ min)
Explore:
- 05_advanced_techniques.md
- 06_optimization.md
- 07_best_practices.md

## Step 6: Next Steps
- Apply learning to your projects
- Share what you learned
- Help others learn
```

## Intelligent Commits

Tutorials are grouped by:

### Short Tutorial (5-10 sections)
```
Commit 1: Content foundation
  - 01_intro.md through 03_main_concepts.md
  - Basic structure and learning path

Commit 2: Examples and exercises
  - examples/ directory
  - Code that goes with lessons

Commit 3: Documentation
  - README with learning objectives
  - Contributing guidelines
```

### Medium Tutorial (10-20 sections)
```
Commit 1: Introduction and fundamentals
  - 01-04 sections
  - Core concepts
  - Learning path structure

Commit 2: Intermediate content
  - 05-12 sections
  - Practical applications
  - More complex examples

Commit 3: Advanced topics and projects
  - 13-20 sections
  - Project ideas
  - Further learning resources

Commit 4: Examples and documentation
  - examples/ directory with complete code
  - README and learning path guide
  - Contributing guidelines
```

### Comprehensive Tutorial (20+ sections)
```
Commit 1: Course structure and fundamentals
  - Intro, prerequisites, basic concepts
  - Learning objectives and path

Commit 2: Core content sections 1
  - First half of main concepts
  - Detailed explanations

Commit 3: Core content sections 2
  - Second half of main concepts
  - Transitions to practical

Commit 4: Practical applications
  - Real-world examples
  - Use cases and scenarios
  - Hands-on exercises

Commit 5: Advanced topics
  - Optimization and best practices
  - Further learning paths
  - Project ideas

Commit 6: Code examples and assets
  - examples/ with runnable code
  - Diagrams and images
  - Supporting files

Commit 7: Documentation
  - README with complete overview
  - Contributing guide
  - License and attribution
```

## Example Commit Messages

```
content: Add introduction and fundamental concepts

- 01_introduction.md: What, why, prerequisites
- 02_core_concepts.md: Essential ideas explained
- 03_setup.md: Installation and configuration
- Learning path overview

Establish foundation for learners.

Co-Authored-By: Claude Haiku 4.5 <noreply@anthropic.com>

---

content: Add practical examples and exercises

- examples/ directory with runnable code
- 04_hands_on.md: Step-by-step practice
- 05_exercises.md: Independent practice problems
- 06_projects.md: Capstone project ideas

Enable hands-on learning experience.

Co-Authored-By: Claude Haiku 4.5 <noreply@anthropic.com>

---

docs: Add README, learning path, and contributing guide

- README with course overview and structure
- LEARNING_PATH.md for guided progression
- CONTRIBUTING.md for community contributions
- Setup instructions and prerequisites

Improve accessibility and clarity.

Co-Authored-By: Claude Haiku 4.5 <noreply@anthropic.com>
```

## GitHub Configuration

**For Tutorials:**
- `.gitignore`: Minimal (mostly just OS files)
- Default branch: `main`
- Branch protection: Recommend PR reviews
- Topics: `tutorial`, `learning`, `education`, domain-specific

## Tutorial .gitignore

```
# OS
.DS_Store
Thumbs.db

# IDE
.vscode/
.idea/
*.swp
*.swo

# Temporary
*.tmp
.cache/

# Build artifacts (if any)
build/
dist/

# Language-specific (if code examples)
__pycache__/
node_modules/
*.pyc
```

## Workflow Summary

```
Tutorial Upload Flow:
  1. Detect: Identify as Tutorial (markdown-heavy, learning structure)
  2. Analyze: Review content progression and learning objectives
  3. Suggest: 5 tutorial names based on topic and level
  4. Rename: Tutorial folder
  5. Generate: README with overview, LEARNING_PATH guide
  6. Initialize: git init
  7. Smart Commits: Group by foundation → core → practical → advanced → examples → docs
  8. Create: GitHub repo (automated or manual)
  9. Configure: Tutorial .gitignore, branch protection
  10. Push: All content and examples
  11. Success: Show GitHub URL with learning path
```

## Quality Checklist

- [ ] Learning objectives clear
- [ ] Prerequisites stated
- [ ] Progressive difficulty
- [ ] Code examples run without errors
- [ ] Exercises have solutions
- [ ] Time estimates accurate
- [ ] Links to external resources work
- [ ] Code follows best practices

## Publishing Options

After uploading to GitHub:

1. **GitHub Pages** - Host interactive tutorial site
2. **ReadTheDocs** - Beautiful documentation hosting
3. **Hosted Jupyter** - Interactive notebooks (if applicable)
4. **Medium/Dev.to** - Share summary article
5. **YouTube** - Video walkthroughs (optional)

## Common Tutorial Issues

**Issue:** Content too scattered
**Solution:** Use numbered sections (01_, 02_, etc.) with clear learning path

**Issue:** Code examples don't work
**Solution:** Test every example before uploading, include setup instructions

**Issue:** Too fast progression
**Solution:** Add more intermediate sections, break concepts into smaller chunks

**Issue:** Missing context
**Solution:** Add "Why you need to know this" for each section

## Next Steps After Upload

1. Add interactive elements (live code playgrounds)
2. Create companion video series
3. Set up discussion forum/community
4. Collect feedback and iterate
5. Translate to other languages

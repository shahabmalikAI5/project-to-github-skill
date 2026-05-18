# Documentation Project Workflow

Complete workflow for uploading pure documentation and knowledge bases to GitHub.

## Detection

Recognized by:
- All or nearly all files are `.md` (markdown)
- NO code files or minimal example code
- Clear documentation structure
- Often: `docs/`, `wiki/`, or root-level `.md` files
- Likely: Table of contents, navigation structure

## Analysis

For documentation projects, the skill analyzes:

1. **Content organization**
   - Directory structure
   - Filing and categorization
   - Cross-references and links

2. **Documentation scope**
   - Breadth (how many topics)
   - Depth (detail level)
   - Completeness

3. **Audience**
   - Target readers
   - Prerequisite knowledge
   - Use cases

## Naming Suggestions

**Documentation naming patterns:**

- `docs_draft` → `system-design-handbook`, `api-documentation`, `developer-guide`
- `knowledge_base` → `engineering-practices-wiki`, `architecture-decisions`, `ops-runbook`
- `notes` → `kubernetes-best-practices`, `security-guidelines`, `deployment-manual`

## Documentation Generated

### README.md
```markdown
# Documentation Name

Overview and guide to this documentation.

## Contents

- [Getting Started](docs/01_getting_started.md)
- [Concepts](docs/02_concepts.md)
- [How-To Guides](docs/03_guides.md)
- [Reference](docs/04_reference.md)
- [FAQ](docs/05_faq.md)

## Quick Links

[Link 1](link) | [Link 2](link) | [Link 3](link)

## For First-Time Readers

Start here: [docs/01_getting_started.md](docs/01_getting_started.md)

## By Role

- **Users**: Read [User Guide](docs/03_guides.md)
- **Developers**: Read [Developer Guide](docs/02_concepts.md)
- **Operators**: Read [Operations Manual](docs/ops_manual.md)

## Contributing

Help us improve this documentation!
See [Contributing Guide](CONTRIBUTING.md)

## License
CC-BY-4.0
```

### CONTRIBUTING.md
```markdown
# Contributing to This Documentation

## How to Help

- Improve existing sections
- Add missing information
- Fix typos and errors
- Add examples and clarifications
- Suggest better organization

## Process

1. Fork the repository
2. Create a branch for your changes
3. Edit .md files
4. Check formatting and links
5. Submit a pull request

## Style Guide

- Use clear, concise language
- Add examples where helpful
- Keep lines under 80 characters
- Use relative links for internal references
- Add tables of contents to long documents

## Testing Links

Before submitting:
```bash
# Check for broken links
markdown-link-check *.md
```

## Topics Welcome

- New sections
- Better explanations
- Real-world examples
- Clarifications for difficult concepts
```

## Intelligent Commits

Documentation is grouped by:

### Small Doc (10-20 pages)
```
Commit 1: Core documentation
  - All main .md files
  - Basic structure

Commit 2: Organization and contributing
  - README and navigation
  - Contributing guidelines
```

### Medium Doc (20-50 pages)
```
Commit 1: Core concepts
  - Introduction and fundamentals
  - Essential reference material

Commit 2: How-to guides and FAQ
  - Step-by-step procedures
  - Common questions answered

Commit 3: Organization and metadata
  - Complete README and index
  - Contributing and license
```

### Comprehensive Doc (50+ pages)
```
Commit 1: Foundational content
  - Introduction and overview
  - Core concepts
  - Essential definitions

Commit 2: Reference material
  - API documentation
  - Configuration reference
  - Technical specifications

Commit 3: How-to guides
  - Step-by-step procedures
  - Common workflows
  - Troubleshooting

Commit 4: Advanced topics
  - Best practices
  - Architecture decisions
  - Advanced configurations

Commit 5: Organization and navigation
  - README with complete index
  - Site navigation structure
  - Contributing guidelines
```

## Example Commit Messages

```
docs: Add core concept documentation

- Introduction and overview
- Fundamental concepts
- Essential terminology
- Quick reference

Establish foundation for learning.

Co-Authored-By: Claude Haiku 4.5 <noreply@anthropic.com>

---

docs: Add how-to guides and FAQ

- Step-by-step procedures
- Common workflows
- Frequently asked questions
- Troubleshooting section

Help users accomplish common tasks.

Co-Authored-By: Claude Haiku 4.5 <noreply@anthropic.com>

---

docs: Add README, index, and contributing guide

- Complete README with navigation
- Table of contents
- Contributing guidelines
- License information

Improve accessibility and structure.

Co-Authored-By: Claude Haiku 4.5 <noreply@anthropic.com>
```

## GitHub Configuration

**For Documentation:**
- `.gitignore`: Minimal
- Default branch: `main`
- Branch protection: Recommend PR reviews
- Topics: `documentation`, `wiki`, `handbook`, domain-specific

## Documentation .gitignore

```
# OS
.DS_Store
Thumbs.db

# IDE
.vscode/
.idea/
*.swp

# Build artifacts (if using doc generators)
build/
dist/
_build/

# Temp
.cache/
tmp/
```

## Workflow Summary

```
Documentation Upload Flow:
  1. Detect: Identify as pure documentation
  2. Analyze: Review structure and organization
  3. Suggest: 5 documentation names
  4. Rename: Documentation folder
  5. Generate: README with index and navigation
  6. Initialize: git init
  7. Smart Commits: Core → Guides → FAQ → Organization
  8. Create: GitHub repo
  9. Configure: Minimal .gitignore
  10. Push: All documentation
  11. Success: Show GitHub URL with navigation
```

## Publishing Options

After uploading to GitHub:

1. **GitHub Pages** - Beautiful hosted site
2. **ReadTheDocs** - Professional documentation hosting
3. **MkDocs** - Static site generator for docs
4. **Sphinx** - Advanced documentation system

## Documentation Quality Checklist

- [ ] Clear structure and navigation
- [ ] Consistent formatting
- [ ] All links working
- [ ] Examples are accurate
- [ ] Up to date
- [ ] Easy to search
- [ ] Accessible to different audiences
- [ ] Mobile-friendly

## Common Documentation Issues

**Issue:** Hard to navigate
**Solution:** Add clear TOC and breadcrumbs

**Issue:** Out of date
**Solution:** Add "last updated" dates, version info

**Issue:** Incomplete
**Solution:** Mark sections as "TODO" with contributor guidelines

**Issue:** Poor search
**Solution:** Use GitHub Pages or ReadTheDocs with search

## Next Steps After Upload

1. Setup GitHub Pages for beautiful hosting
2. Add search functionality
3. Setup automatic link checking
4. Create contributing community
5. Gather feedback for improvements

# Monorepo Workflow

Complete workflow for uploading monorepos to GitHub.

## Detection

Recognized by:
- Multiple `package.json` files (in subdirectories)
- Multiple `pyproject.toml` files
- Workspace configurations:
  - npm workspaces: `"workspaces"` in root package.json
  - Yarn workspaces: `workspaces` in package.json
  - pnpm: `pnpm-workspace.yaml`
  - Lerna: `lerna.json`
  - Python: Poetry workspaces
- Multiple independent projects in one repo

## Analysis

For monorepos, the skill analyzes:

1. **Workspace type**
   - npm, yarn, pnpm, Lerna, Poetry, etc.
   - Workspace structure

2. **Subprojects**
   - Number of packages/projects
   - Relationships and dependencies
   - Purpose of each

3. **Shared resources**
   - Common dependencies
   - Shared utilities
   - Build tooling

4. **Build and test**
   - Workspace build commands
   - Test commands
   - Dependencies between packages

## Naming Suggestions

**Monorepo naming patterns:**

- `mono_project` → `fullstack-platform`, `microservices-monorepo`, `multi-tool-suite`
- `workspace` → `javascript-ecosystem`, `data-tools-suite`, `backend-services`

## Documentation Generated

### README.md
```markdown
# Monorepo Name

Overview of what this monorepo contains.

## Packages

### @org/package-1
Purpose and description.
Location: `packages/package-1`
[Usage instructions]

### @org/package-2
Purpose and description.
Location: `packages/package-2`
[Usage instructions]

### @org/package-3
Purpose and description.
Location: `packages/package-3`
[Usage instructions]

## Quick Start

### Setup

```bash
npm install
npm run build
```

### Development

```bash
npm run dev
```

### Testing

```bash
npm run test
```

## Project Structure

```
├── packages/
│   ├── package-1/      # Package 1
│   ├── package-2/      # Package 2
│   └── package-3/      # Package 3
├── tools/              # Shared utilities
├── docs/               # Documentation
└── package.json        # Workspace root
```

## Workspace Commands

- `npm run build` - Build all packages
- `npm run test` - Test all packages
- `npm run dev` - Start development mode
- `npm run lint` - Lint all packages

## Dependencies

Packages can depend on each other:
```json
{
  "dependencies": {
    "@org/package-1": "*"
  }
}
```

## Contributing

[Contributing guidelines]

## License
MIT
```

### CONTRIBUTING.md
```markdown
# Contributing to Monorepo

## Setup Development Environment

```bash
git clone <repo>
npm install
npm run build
```

## Package Development

To work on a specific package:

```bash
cd packages/package-name
npm run dev
```

## Running Tests

```bash
# All packages
npm run test

# Specific package
cd packages/package-name && npm test
```

## Adding Dependencies

To add a dependency to a specific package:

```bash
npm install -w packages/package-name lodash
```

## Updating Packages

To update all packages:

```bash
npm update
npm run build
npm run test
```

## Pull Requests

Include:
- Which packages changed
- Why changes were needed
- Test results
- Breaking changes (if any)
```

## Intelligent Commits

Monorepos are grouped by:

### Small Monorepo (2-3 packages)
```
Commit 1: Workspace setup
  - Root package.json with workspace config
  - Root tooling and dependencies
  - Shared scripts

Commit 2: Package definitions
  - All package.json files
  - Package-specific dependencies
  - Inter-package dependencies

Commit 3: Implementation
  - Code for all packages
  - Shared utilities
  - Tests

Commit 4: Documentation
  - README with package overview
  - Contributing guide
```

### Large Monorepo (4+ packages)
```
Commit 1: Workspace foundation
  - Root package.json and workspace config
  - Workspace tooling
  - Shared configuration

Commit 2: Package infrastructure
  - All package.json files
  - Package structure
  - Shared tooling

Commit 3: Core packages
  - Main packages implementation
  - Primary functionality

Commit 4: Utility and support packages
  - Shared utilities
  - Helper packages
  - Common components

Commit 5: Tests and tooling
  - Test configuration
  - Shared test utilities
  - Build scripts

Commit 6: Documentation
  - README with full overview
  - Contributing guide
  - Package documentation
```

## Example Commit Messages

```
feat: Initialize monorepo with workspace setup

- Root package.json with npm workspaces
- Shared dependencies and tooling
- Build and test scripts
- Package structure defined

Establish foundation for multi-package development.

Co-Authored-By: Claude Haiku 4.5 <noreply@anthropic.com>

---

feat: Add core packages

- @org/api: Backend API package
- @org/web: Frontend web application
- @org/shared: Shared utilities
- Inter-package dependencies configured

Implement primary packages.

Co-Authored-By: Claude Haiku 4.5 <noreply@anthropic.com>

---

docs: Add monorepo documentation and guidelines

- README with package overview
- Contributing guide with workspace commands
- Development workflow documentation
- Building, testing, and publishing instructions

Improve developer onboarding.

Co-Authored-By: Claude Haiku 4.5 <noreply@anthropic.com>
```

## GitHub Configuration

**For Monorepos:**
- `.gitignore`: Root level, covers all packages
- Default branch: `main`
- Branch protection: Require PR reviews
- Topics: `monorepo`, language-specific, purpose-specific

## Monorepo .gitignore

```
# Dependencies (all packages)
node_modules/
*/node_modules/
yarn.lock
package-lock.json
pnpm-lock.yaml

# Build outputs
dist/
build/
*/dist/
*/build/

# IDE
.vscode/
.idea/
*.swp

# OS
.DS_Store

# Logs
*.log
lerna-debug.log

# Coverage
coverage/
*/coverage/

# Environment
.env
.env.local
```

## Workflow Summary

```
Monorepo Upload Flow:
  1. Detect: Identify monorepo (workspace config)
  2. Analyze: Review packages and relationships
  3. Suggest: 5 monorepo names
  4. Rename: Monorepo folder
  5. Generate: README with package overview, CONTRIBUTING guide
  6. Initialize: git init
  7. Smart Commits: Workspace → Packages → Core → Utilities → Tests → Docs
  8. Create: GitHub repo
  9. Configure: Root .gitignore covering all packages
  10. Push: Full monorepo
  11. Success: Show GitHub URL with package reference
```

## Publishing Options

After uploading to GitHub:

1. **npm** - Publish packages individually
2. **Private npm** - For internal-only packages
3. **GitHub Packages** - GitHub's npm registry

## Common Monorepo Issues

**Issue:** Slow build times
**Solution:** Use incremental builds, cache dependencies

**Issue:** Circular dependencies
**Solution:** Clearly define package boundaries, use dependency graph tools

**Issue:** Version management
**Solution:** Use Lerna or automatic versioning

**Issue:** Unclear package purposes
**Solution:** Clear README for each package with examples

## Next Steps After Upload

1. Setup automated publishing to npm
2. Add GitHub Actions for building all packages
3. Implement automatic versioning and changelog
4. Setup performance monitoring across packages
5. Document inter-package communication patterns

# Agent Workflow

Complete workflow for uploading Claude Agents to GitHub.

## Detection

Recognized by:
- Agent configuration files (system prompts, instructions)
- `agent.yaml` or `agent.json` configuration
- Tool definitions for the agent
- Minimal or no code (mostly configuration/prompts)
- README describing agent behavior

## Analysis

For agents, the skill analyzes:

1. **Agent configuration**
   - System prompt
   - Behavior and personality
   - Tools/capabilities
   - Constraints

2. **Tool requirements**
   - What tools the agent needs
   - Tool specifications
   - Integration points

3. **Use case**
   - What problems it solves
   - Target users
   - Expected interactions

## Naming Suggestions

**Agent naming patterns:**

- `helper` → `code-review-agent`, `research-assistant`, `documentation-writer`
- `bot` → `customer-support-agent`, `data-analyst-agent`, `project-manager-agent`

## Documentation Generated

### README.md
```markdown
# Agent Name

Brief description of what this agent does.

## Capabilities

- Capability 1
- Capability 2
- Capability 3

## How to Use

Invoke the agent with:
```
Use this agent when you need help with [task]
```

## What It Can Do

- Task 1: Detailed explanation
- Task 2: Detailed explanation
- Task 3: Detailed explanation

## Configuration

System prompt and settings:
```
[Key configuration details]
```

## Tools Required

- Tool 1: Purpose
- Tool 2: Purpose
- Tool 3: Purpose

## Limitations

- Cannot do X
- Works best for Y
- Requires Z setup

## Examples

### Example 1: [Task]
Input: "your request"
Output: Agent response

### Example 2: [Task]
Input: "your request"
Output: Agent response

## Performance

- Response time: Fast
- Accuracy: High for X tasks
- Limitations: B with Y

## Development

How to modify or extend the agent.

## License
MIT
```

## Intelligent Commits

Agents are grouped by:

### Simple Agent (Single purpose)
```
Commit 1: Agent configuration
  - agent.yaml/json with system prompt
  - Tool definitions
  - Behavior settings

Commit 2: Documentation
  - README with capabilities and examples
  - Contributing guidelines
```

### Complex Agent (Multiple capabilities)
```
Commit 1: Core agent configuration
  - System prompt and personality
  - Base tool definitions

Commit 2: Advanced capabilities
  - Additional tools and integrations
  - Specialized behaviors
  - Context management

Commit 3: Documentation and examples
  - README with full reference
  - Use case examples
  - Integration guide
  - Contributing guidelines
```

## Example Commit Messages

```
feat: Create code review agent

- System prompt for expert code review
- Tools for analyzing code quality
- Integration with GitHub
- Support for multiple languages

Enable automated code review workflow.

Co-Authored-By: Claude Haiku 4.5 <noreply@anthropic.com>

---

feat: Add advanced analysis and reporting

- Detailed code metrics
- Performance suggestions
- Security vulnerability detection
- Custom rule support

Enhance code review capabilities.

Co-Authored-By: Claude Haiku 4.5 <noreply@anthropic.com>

---

docs: Add comprehensive examples and integration

- README with capabilities and use cases
- Integration guide for CI/CD
- Example interactions
- Troubleshooting guide

Improve accessibility and adoption.

Co-Authored-By: Claude Haiku 4.5 <noreply@anthropic.com>
```

## GitHub Configuration

**For Agents:**
- `.gitignore`: Minimal
- Default branch: `main`
- Branch protection: Require PR reviews
- Topics: `claude-agent`, `automation`, `ai`, purpose-specific

## Agent .gitignore

```
# OS
.DS_Store
Thumbs.db

# IDE
.vscode/
.idea/
*.swp

# Logs
*.log

# Secrets (keep API keys secret!)
.env
.env.local
secrets/
credentials/

# Temp
.cache/
tmp/
```

## Workflow Summary

```
Agent Upload Flow:
  1. Detect: Identify as Claude Agent (config-based)
  2. Analyze: Review system prompt, tools, behavior
  3. Suggest: 5 agent names based on purpose
  4. Rename: Agent folder
  5. Generate: README with capabilities and examples
  6. Initialize: git init
  7. Smart Commits: Configuration → Tools → Documentation
  8. Create: GitHub repo
  9. Configure: Minimal .gitignore
  10. Push: Agent configuration and docs
  11. Success: Show GitHub URL with usage instructions
```

## Publishing Options

After uploading to GitHub:

1. **Share GitHub URL** - Easy access and exploration
2. **Agent Registry** - If Anthropic has one
3. **Integration Guide** - Show how to use in projects
4. **Demo Instance** - Live version to test

## Common Agent Issues

**Issue:** Agent behavior inconsistent
**Solution:** Refine system prompt, add clear constraints

**Issue:** Tools not working as expected
**Solution:** Clearly define tool specifications and outputs

**Issue:** Hard to understand capabilities
**Solution:** Add detailed examples in README

**Issue:** Too many capabilities, unclear focus
**Solution:** Narrow scope, specialize on core use case

## Next Steps After Upload

1. Deploy live demo instance
2. Create integration guide for common platforms
3. Gather feedback and iterate
4. Build example workflows using the agent
5. Document common use cases and limitations

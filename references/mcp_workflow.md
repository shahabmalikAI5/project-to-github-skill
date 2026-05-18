# MCP Server Workflow

Complete workflow for uploading MCP (Model Context Protocol) servers to GitHub.

## Detection

Recognized by:
- FastMCP structure: `mcp/` or FastMCP server imports
- MCP SDK structure: `index.js/ts`, MCP configuration
- Tool definitions and implementations
- `server.py` or `server.ts` for server entry point
- `tools.json` or equivalent tool registry

## Analysis

For MCP servers, the skill analyzes:

1. **Server type**
   - FastMCP (Python)
   - MCP SDK (Node.js/TypeScript)
   - Framework and version

2. **Tools available**
   - Number of tools
   - Tool complexity and purpose
   - Input/output schemas

3. **Architecture**
   - Server structure
   - Integration points
   - External dependencies

## Naming Suggestions

**MCP server naming patterns:**

- `my_tools` → `anthropic-mcp-tools`, `data-processor-mcp`, `api-integration-server`
- `server` → `pdf-extraction-mcp`, `database-query-mcp`, `webhook-server-mcp`

## Documentation Generated

### README.md
```markdown
# MCP Server Name

Description of what tools and services this MCP server provides.

## Tools Available

### Tool 1
Description
Input: JSON schema
Output: Result format

### Tool 2
Description
Input: JSON schema
Output: Result format

## Installation

```bash
# From PyPI (if published)
pip install mcp-server-name

# Or build from source
git clone https://github.com/username/mcp-server-name
cd mcp-server-name
pip install -e .
```

## Configuration

Setup environment variables:
```
MCP_SERVER_API_KEY=your-key
MCP_SERVER_TIMEOUT=30
```

## Integration

Use with Claude:
```
Add to Claude configuration...
```

## Development

Setup: `pip install -e .`
Tests: `pytest`
Build: `python -m build`

## License
MIT
```

### TOOL_REFERENCE.md
```markdown
# Tool Reference

## Available Tools

### tool_name
**Purpose:** What this tool does

**Input:**
```json
{
  "param1": "string - description",
  "param2": "number - description"
}
```

**Output:**
```json
{
  "result": "success result",
  "data": ["items"]
}
```

**Example:**
```
Input: {"param1": "value"}
Output: {"result": "success", "data": [...]}
```

**Error Handling:** How errors are handled

---

[Repeat for each tool]
```

## Intelligent Commits

MCP servers are grouped by:

### Simple Server (2-3 tools)
```
Commit 1: Server setup and configuration
  - server.py/ts entry point
  - Tool definitions

Commit 2: Tool implementations
  - Tool handler functions
  - Utilities and helpers

Commit 3: Documentation and examples
  - README with tool reference
  - Setup instructions
```

### Full Server (4-8 tools)
```
Commit 1: Server architecture
  - Server initialization
  - Configuration and setup
  - Environment handling

Commit 2: Tool definitions
  - Tool schemas
  - Input/output definitions
  - Tool registry

Commit 3: Tool implementations
  - Handler functions
  - Logic and algorithms
  - Error handling

Commit 4: Utilities and integration
  - Helper functions
  - External API integration
  - Middleware

Commit 5: Documentation and examples
  - README with full reference
  - Tool documentation
  - Usage examples
  - Contributing guide
```

## Example Commit Messages

```
feat: Create MCP server with core tools

- FastMCP server initialization
- Tool 1: Functionality A
- Tool 2: Functionality B
- Configuration and environment handling

Provide core functionality for Claude integration.

Co-Authored-By: Claude Haiku 4.5 <noreply@anthropic.com>

---

feat: Add advanced tools and integrations

- Tool 3: Complex processing
- Tool 4: External API integration
- Rate limiting and caching
- Error handling and recovery

Expand server capabilities.

Co-Authored-By: Claude Haiku 4.5 <noreply@anthropic.com>

---

docs: Add comprehensive tool reference and setup

- README with server overview
- TOOL_REFERENCE.md with all tools
- Setup and configuration guide
- Integration examples

Improve usability and adoption.

Co-Authored-By: Claude Haiku 4.5 <noreply@anthropic.com>
```

## GitHub Configuration

**For MCP Servers:**
- `.gitignore`: Language-specific (Python/Node)
- Default branch: `main`
- Branch protection: Require PR reviews
- Topics: `mcp`, `mcp-server`, `claude`, language-specific

## MCP .gitignore

```
# FastMCP (Python)
__pycache__/
*.pyc
.venv/
venv/
dist/
build/
*.egg-info/

# MCP SDK (Node)
node_modules/
dist/
build/
package-lock.json

# IDE
.vscode/
.idea/
*.swp

# OS
.DS_Store

# Env
.env
.env.local
```

## Workflow Summary

```
MCP Server Upload Flow:
  1. Detect: Identify MCP structure (FastMCP or SDK)
  2. Analyze: Review server architecture and tools
  3. Suggest: 5 MCP server names
  4. Rename: Server folder
  5. Generate: README, TOOL_REFERENCE, setup docs
  6. Initialize: git init
  7. Smart Commits: Server → Tools → Integration → Docs
  8. Create: GitHub repo
  9. Configure: Language-specific .gitignore
  10. Push: Full server implementation
  11. Success: Show GitHub URL with tool reference
```

## Publishing Options

After uploading to GitHub:

1. **Submit to Anthropic Registry** - Make discoverable
2. **Publish to PyPI** (FastMCP) - `pip install`
3. **Publish to npm** (MCP SDK) - `npm install`
4. **GitHub Releases** - Package distributions

## Common MCP Issues

**Issue:** Tool schemas unclear
**Solution:** Add detailed input/output examples and descriptions

**Issue:** Setup too complex
**Solution:** Simplify with sensible defaults, clear env var documentation

**Issue:** Tools unreliable
**Solution:** Add comprehensive error handling and logging

**Issue:** Documentation incomplete
**Solution:** Document every tool with examples

## Next Steps After Upload

1. Publish to package registries (PyPI, npm)
2. Submit to Anthropic's MCP registry
3. Write integration guides for Claude
4. Create video tutorial on using the server
5. Gather community feedback

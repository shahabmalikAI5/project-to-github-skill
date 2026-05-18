# Troubleshooting Guide

Common issues and solutions when using the project-to-github skill.

## SSH and Authentication

### "Permission denied (publickey)"

**Symptoms:** SSH connection fails, authentication errors

**Solutions:**

1. Check SSH agent is running:
   ```bash
   ssh-add -l
   # Should show your key fingerprint
   ```

2. Add key to agent:
   ```bash
   eval "$(ssh-agent -s)"
   ssh-add ~/.ssh/id_ed25519
   ```

3. Verify key on GitHub:
   - Go to https://github.com/settings/keys
   - Check your key is listed
   - If missing, add it using `cat ~/.ssh/id_ed25519.pub`

4. Test SSH connection:
   ```bash
   ssh -vT git@github.com
   # Should show successful authentication
   ```

### "Could not read from remote repository"

**Symptoms:** Git operations fail, remote not accessible

**Solutions:**

1. Verify remote URL uses SSH (not HTTPS):
   ```bash
   git remote -v
   # Should show: git@github.com:username/repo.git
   # NOT: https://github.com/username/repo.git
   ```

2. If HTTPS, change to SSH:
   ```bash
   git remote set-url origin git@github.com:username/repo.git
   ```

3. Test connection again:
   ```bash
   ssh -T git@github.com
   ```

## Git Configuration

### "Please tell me who you are"

**Symptoms:** Commit fails with "please tell me who you are" error

**Solutions:**

1. Set global git config:
   ```bash
   git config --global user.name "Your Name"
   git config --global user.email "your@email.com"
   ```

2. Verify it worked:
   ```bash
   git config --global user.name
   git config --global user.email
   ```

### "Git not found"

**Symptoms:** `command not found: git`

**Solutions:**

1. Install git:
   ```bash
   # macOS
   brew install git

   # Ubuntu/Debian
   sudo apt-get install git

   # Windows (using WSL)
   sudo apt-get install git
   ```

2. Verify installation:
   ```bash
   git --version
   ```

## GitHub CLI Issues

### "GitHub CLI not authenticated"

**Symptoms:** `gh` commands fail, "not authenticated"

**Solutions:**

1. Re-authenticate:
   ```bash
   gh auth login
   # Follow prompts
   # - Hostname: github.com
   # - Protocol: SSH (recommended)
   ```

2. Verify auth:
   ```bash
   gh auth status
   # Should show successful authentication
   ```

### "gh command not found"

**Symptoms:** `command not found: gh`

**Solutions:**

1. Install GitHub CLI:
   ```bash
   # macOS
   brew install gh

   # Ubuntu/Debian
   sudo apt install gh

   # Or download from https://github.com/cli/cli
   ```

2. Verify installation:
   ```bash
   gh --version
   ```

## Project Detection Issues

### "Could not detect project type"

**Symptoms:** Skill doesn't recognize project structure

**Solutions:**

1. Verify project structure:
   ```bash
   ls -la
   # Should show appropriate files (package.json, pyproject.toml, etc.)
   ```

2. Manually specify project type:
   ```
   /project-to-github /path "Python"
   # Explicitly state project type if needed
   ```

3. Check for required files:
   - **Python:** `pyproject.toml`, `setup.py`, `.py` files
   - **Node.js:** `package.json`, `.js/.ts` files
   - **Skill:** `SKILL.md`, `references/`, `scripts/`
   - **Documentation:** `.md` files

### "Project folder not found"

**Symptoms:** "Path does not exist" error

**Solutions:**

1. Verify path is correct:
   ```bash
   ls /path/to/project
   # Should list project files
   ```

2. Use absolute path:
   ```
   /project-to-github /mnt/d/Data_all/my-project
   # Not: /project-to-github my-project
   ```

3. From within project:
   ```bash
   cd /path/to/project
   /project-to-github
   # Uses current directory
   ```

## Git Initialization Issues

### ".git already exists"

**Symptoms:** `fatal: Not a git repository` or similar

**Solutions:**

1. Check if git repo exists:
   ```bash
   ls -la .git
   # If exists, it's already initialized
   ```

2. For existing repo, use update workflow:
   ```bash
   cd /path/to/existing/repo
   /project-to-github
   # Skill will detect and offer update workflow
   ```

3. For fresh start, clean git:
   ```bash
   rm -rf .git
   # Then run skill again
   ```

## Repository Creation Issues

### "Repo already exists on GitHub"

**Symptoms:** Error creating repo, repository exists

**Solutions:**

1. Use existing repository:
   - Choose "manual" option when prompted
   - Don't create new repo, use existing one
   - Skill will add remote to existing repo

2. Or delete existing repo:
   - Go to GitHub repository settings
   - Scroll to "Danger Zone"
   - Click "Delete this repository"
   - Confirm
   - Then run skill again to create fresh

### "GitHub CLI creation failed"

**Symptoms:** `gh repo create` fails

**Solutions:**

1. Try manual option:
   ```
   When prompted, choose "Manual" repo creation
   Then create on GitHub.com manually
   ```

2. Verify gh auth:
   ```bash
   gh auth status
   # Should show authenticated
   ```

3. Check permissions:
   - Go to https://github.com/settings/tokens
   - Your personal access token should have repo scopes

## Commit and Push Issues

### "No changes to commit"

**Symptoms:** "nothing to commit" error

**Solutions:**

1. Check what changed:
   ```bash
   git status
   # Should show modified/new files
   ```

2. Ensure files exist:
   ```bash
   ls *.py *.md
   # Should list project files
   ```

3. If truly nothing changed:
   - Skill will skip commit
   - Proceed to next step

### "Push rejected"

**Symptoms:** `git push` fails, refs rejected

**Solutions:**

1. Pull first:
   ```bash
   git pull origin main
   # Get upstream changes
   ```

2. Resolve conflicts if any:
   ```bash
   git status
   # Shows conflicted files
   # Edit files to resolve
   ```

3. Then push:
   ```bash
   git push origin main
   ```

## File and Naming Issues

### "Invalid characters in project name"

**Symptoms:** Name contains spaces, special chars

**Solutions:**

1. Use kebab-case (lowercase with hyphens):
   ```
   my-awesome-project  ✓
   My Awesome Project  ✗
   my_awesome_project  ~ (works, but kebab-case preferred)
   ```

2. Skill will suggest valid names
3. Choose from suggestions

### "File conflicts during rename"

**Symptoms:** Error renaming files

**Solutions:**

1. Check for open file handles:
   ```bash
   lsof +D .
   # Lists open files in directory
   ```

2. Close any editors/terminals:
   - Close VS Code, terminals, file explorers
   - Clear any locks

3. Try again

## Documentation Generation Issues

### "README already exists"

**Symptoms:** "File exists" error

**Solutions:**

1. Keep existing README:
   - When prompted, choose "keep existing"
   - Skill will not overwrite

2. Or backup and regenerate:
   ```bash
   mv README.md README.md.bak
   # Run skill to generate new one
   ```

## Commit Message Issues

### "Commit message too long"

**Symptoms:** Commit message rejected

**Solutions:**

1. Follow format:
   ```
   First line: <70 characters (subject)
   Blank line
   Body: Detailed explanation (optional)
   Co-authored-by: ...
   ```

2. Skill will help format correctly
3. Edit if message needs adjustment

## Performance Issues

### "Skill running very slow"

**Symptoms:** Takes long time to complete

**Solutions:**

1. Check disk space:
   ```bash
   df -h
   # Should have >1GB free
   ```

2. Check internet:
   ```bash
   ping github.com
   # Should respond quickly
   ```

3. Large projects:
   - First-time analysis is slowest
   - Subsequent uses are faster

## General Troubleshooting

### Check prerequisites

```bash
# Verify all prerequisites met
echo "Checking SSH..."
ssh -T git@github.com

echo "Checking Git..."
git --version
git config --global user.name

echo "Checking GitHub CLI..."
gh auth status

echo "Checking project..."
ls -la /path/to/project
```

### Enable verbose mode

When running skill, check verbose output:

```bash
# If available, enable debug/verbose
# /project-to-github /path --debug
# (Check skill documentation for exact flag)
```

### Ask for help

If stuck:
1. Share error message exactly
2. Describe what you were trying to do
3. List your setup (OS, tools versions)
4. Attach any relevant file listings

## Still Stuck?

1. **Check setup.md** - Verify prerequisites
2. **Review skill documentation** - Full workflow guide
3. **Check project structure** - Ensure files are correct
4. **Test manually** - Try git/GitHub operations manually
5. **Ask for support** - Provide full error details

## Getting Logs

If available, get detailed logs:

```bash
# Git verbose logging
GIT_TRACE=1 git push

# SSH verbose
ssh -vvv git@github.com

# GitHub CLI debug
gh api repos/username/reponame --jq .
```

## Common Success Indicators

When everything works:

```
✓ SSH connects successfully
✓ Git config shows your name/email
✓ GitHub CLI authenticated
✓ Project files exist and readable
✓ No .git folder (for new repos)
✓ GitHub account accessible
✓ Enough storage space
✓ Internet connection stable
```

# Setup and Prerequisites

Complete setup guide for using the project-to-github skill.

## One-Time Setup

### 1. SSH Key Generation

Generate your SSH key (if not already done):

```bash
# Generate key
ssh-keygen -t ed25519 -C "your-email@example.com"
# Press Enter for all prompts to use defaults

# Verify key was created
ls ~/.ssh/id_ed25519
```

### 2. Add SSH Key to GitHub

Start SSH agent and add your key:

```bash
# Start SSH agent (Linux/macOS)
eval "$(ssh-agent -s)"

# Add key to agent
ssh-add ~/.ssh/id_ed25519
```

Copy your public key:

```bash
cat ~/.ssh/id_ed25519.pub
```

Add to GitHub:
1. Go to https://github.com/settings/keys
2. Click "New SSH key"
3. Title: "WSL Ed25519" (or your device name)
4. Paste the public key
5. Key type: "Authentication Key"
6. Click "Add SSH key"

Verify connection:

```bash
ssh -T git@github.com
# Should show: "Hi USERNAME! You've successfully authenticated..."
```

### 3. Git Configuration

Configure your git user:

```bash
# Global configuration (one-time)
git config --global user.name "Your Name"
git config --global user.email "your-email@example.com"

# Verify
git config --global --list | grep user
```

### 4. GitHub CLI (Optional)

For automated repository creation:

```bash
# Install (macOS with brew)
brew install gh

# Install (Debian/Ubuntu)
sudo apt install gh

# Authenticate
gh auth login
# Follow prompts, choose SSH as protocol
```

Verify:

```bash
gh auth status
# Should show authentication success
```

## Verification Checklist

Before using the skill, verify:

```bash
# 1. SSH key exists
ls ~/.ssh/id_ed25519
# ✓ File should exist

# 2. SSH agent running and key added
ssh-add -l
# ✓ Should show your key fingerprint

# 3. GitHub SSH connection works
ssh -T git@github.com
# ✓ Should authenticate successfully

# 4. Git configured
git config --global user.name
git config --global user.email
# ✓ Both should return values

# 5. GitHub CLI (optional)
gh auth status
# ✓ Should show "Logged in to github.com as USERNAME"
```

## Per-Project Setup

### After Project Analysis

The skill will guide you through:

1. **Git Initialization**
   - Checks if project already has `.git`
   - Runs `git init` if needed
   - Verifies git config is available

2. **File Preparation**
   - Ensures project folder is ready
   - Verifies file structure
   - Checks for conflicts

3. **GitHub Repo Creation**
   - **Option 1:** Automated with `gh repo create`
   - **Option 2:** Manual - you create on GitHub, skill uses it

## Troubleshooting Setup

### SSH Key Issues

**Problem:** `Permission denied (publickey)`

```bash
# Solution 1: Verify key exists
ls ~/.ssh/id_ed25519

# Solution 2: Restart SSH agent
eval "$(ssh-agent -s)"
ssh-add ~/.ssh/id_ed25519

# Solution 3: Test SSH connection
ssh -vT git@github.com
```

### GitHub Auth Issues

**Problem:** `GitHub CLI not authenticated`

```bash
# Solution: Re-authenticate
gh auth login

# Choose:
# - Hostname: github.com
# - Protocol: SSH (recommended)
# - Method: Web browser
```

### Git Config Issues

**Problem:** `git config user.name returns nothing`

```bash
# Solution: Set global config
git config --global user.name "Your Name"
git config --global user.email "your@email.com"

# Verify
git config --global user.name
```

### Project Already Has Git

**Problem:** Project folder already has `.git`

```bash
# Solution 1: Clean slate
rm -rf .git
# Then run skill again

# Solution 2: Use existing repo
# Skill will detect this and offer update workflow instead
```

## SSH Key Security

**Best Practices:**

1. ✅ Use unique, strong passphrase when generating
2. ✅ Never share your private key (~/.ssh/id_ed25519)
3. ✅ Only share public key (~/.ssh/id_ed25519.pub)
4. ✅ Rotate keys annually
5. ✅ Use different keys for different devices
6. ✅ Add SSH key to agent for convenience

**Keeping Secure:**

```bash
# Keep private key read-only
chmod 600 ~/.ssh/id_ed25519

# Keep public key accessible
chmod 644 ~/.ssh/id_ed25519.pub

# Check SSH agent status regularly
ssh-add -l
```

## Windows/WSL Setup

If using Windows with WSL:

1. **Generate key in WSL terminal:**
   ```bash
   ssh-keygen -t ed25519 -C "your-email@example.com"
   ```

2. **Add to GitHub from WSL** (copy output of):
   ```bash
   cat ~/.ssh/id_ed25519.pub
   ```

3. **Verify SSH works:**
   ```bash
   ssh -T git@github.com
   ```

4. **Git config in WSL:**
   ```bash
   git config --global user.name "Your Name"
   git config --global user.email "your@email.com"
   ```

## macOS Setup

If using macOS:

1. **Use Keychain for SSH passphrase:**
   ```bash
   # Edit ~/.ssh/config
   Host github.com
     AddKeysToAgent yes
     UseKeychain yes
     IdentityFile ~/.ssh/id_ed25519
   ```

2. **Add key to Keychain:**
   ```bash
   ssh-add --apple-use-keychain ~/.ssh/id_ed25519
   ```

## Linux Setup

If using Linux:

1. **Ensure SSH agent runs on login:**
   ```bash
   # Add to ~/.bashrc or ~/.zshrc
   eval "$(ssh-agent -s)"
   ssh-add ~/.ssh/id_ed25519
   ```

2. **Or use systemd:**
   ```bash
   # Enable ssh-agent as service
   systemctl --user enable ssh-agent
   systemctl --user start ssh-agent
   ```

## Ready to Use

Once setup is complete and verified, you can use the skill:

```bash
# New project
/project-to-github /path/to/project

# Or existing project
/project-to-github
```

## Getting Help

If setup is stuck, check:

1. **SSH Connection:** `ssh -vT git@github.com`
2. **Git Config:** `git config --global --list`
3. **GitHub CLI:** `gh auth status`
4. **File Permissions:** `ls -la ~/.ssh/`

See `troubleshooting.md` for common issues and solutions.

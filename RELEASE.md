# vclient Release Guide

Step-by-step instructions to release vclient to PyPI and Homebrew.

---

## Part 1: Release to PyPI (pip)

### Prerequisites
1. Create a PyPI account: https://pypi.org/account/register/
2. Create an API token: https://pypi.org/manage/account/token/

### Step 1: Build the Package

```bash
# Install build tools
pip install build twine

# Build wheel and source distribution
python -m build

# Verify files
ls -lh dist/
# Should show:
# - vclient-0.2.0-py3-none-any.whl
# - vclient-0.2.0.tar.gz
```

### Step 2: Upload to PyPI

```bash
# Option A: Interactive (prompts for username/password)
twine upload dist/*

# Option B: Using API token (recommended)
twine upload dist/* \
  --username __token__ \
  --password pypi-YOUR_API_TOKEN_HERE

# Option C: Using .pypirc config file
# Create ~/.pypirc:
cat > ~/.pypirc << 'EOF'
[distutils]
index-servers = pypi

[pypi]
repository = https://upload.pypi.org/legacy/
username = __token__
password = pypi-YOUR_API_TOKEN_HERE
EOF

chmod 600 ~/.pypirc
twine upload dist/*
```

### Step 3: Verify PyPI Upload

After upload completes:
```bash
# Check PyPI page
open https://pypi.org/project/vclient/

# Users can now install with:
pip install vclient
vclient --help
```

---

## Part 2: Release to Homebrew

### Prerequisites
1. GitHub account
2. Repository with a GitHub release (with binary attached)

### Step 1: Create GitHub Release with Binary

```bash
# Tag the release
git tag v0.2.0
git push origin v0.2.0

# Create GitHub release with binary attachment
gh release create v0.2.0 dist/vclient \
  --title "vclient v0.2.0" \
  --notes "Auto-discover API schemas and generate type-safe clients in 6 languages"
```

**Verify on GitHub:**
```bash
open https://github.com/yc-trails/dynamic-api-adapter/releases/tag/v0.2.0
```

### Step 2: Get Binary SHA256 Checksum

```bash
# From the binary you just built
shasum -a 256 dist/vclient > /tmp/vclient.sha256
cat /tmp/vclient.sha256

# Example output:
# abc123def456...  dist/vclient
# Copy the hash (first part)
```

### Step 3: Create Homebrew Tap Repository

Create a new **public** GitHub repository named `homebrew-vclient`:

```bash
# Option A: Via GitHub UI
# 1. Go to https://github.com/new
# 2. Name: homebrew-vclient
# 3. Description: "Homebrew tap for vclient"
# 4. Public repository
# 5. Create

# Option B: Via gh CLI
gh repo create homebrew-vclient --public --source=. --remote=origin --push
```

### Step 4: Update Homebrew Formula

Clone your new tap repository and add the formula:

```bash
# Clone the new tap repo (or create locally)
mkdir ~/homebrew-vclient
cd ~/homebrew-vclient
git init

# Create the formula structure
mkdir -p Formula
cat > Formula/vclient.rb << 'FORMULA'
class Vclient < Formula
  desc "Auto-discover API schemas and generate type-safe clients in 6 languages"
  homepage "https://github.com/yc-trails/dynamic-api-adapter"
  
  # macOS Intel (x86_64)
  url "https://github.com/yc-trails/dynamic-api-adapter/releases/download/v0.2.0/vclient-0.2.0-macos-x86_64.tar.gz"
  sha256 "REPLACE_WITH_X86_64_SHA256"
  
  on_arm do
    # macOS Apple Silicon (arm64)
    url "https://github.com/yc-trails/dynamic-api-adapter/releases/download/v0.2.0/vclient-0.2.0-macos-arm64.tar.gz"
    sha256 "REPLACE_WITH_ARM64_SHA256"
  end

  version "0.2.0"

  def install
    bin.install "vclient"
  end

  test do
    system "#{bin}/vclient", "--help"
  end
end
FORMULA
```

Replace the SHA256 checksums:
```bash
# For your binary
shasum -a 256 dist/vclient
# Copy the hash and replace REPLACE_WITH_SHA256
```

### Step 5: Push Formula to Tap Repository

```bash
cd ~/homebrew-vclient

git add Formula/vclient.rb
git commit -m "Add vclient formula v0.2.0"
git remote add origin https://github.com/YOUR_USERNAME/homebrew-vclient.git
git branch -M main
git push -u origin main
```

### Step 6: Users Can Now Install

After your tap is public, users can install with:

```bash
# Tap your repository
brew tap YOUR_USERNAME/vclient

# Install vclient
brew install vclient

# Verify
vclient --help
```

---

## Complete Release Checklist

- [ ] **Update version** in `setup.py` and `pyproject.toml`
- [ ] **Build package**: `python -m build`
- [ ] **Test locally**: `pip install dist/vclient-*.whl`
- [ ] **Run tests**: `pytest tests/`
- [ ] **Build binary**: `./build.sh` (or `pyinstaller ...`)
- [ ] **Test binary**: `dist/vclient --help`
- [ ] **Create GitHub release** with binary attached
- [ ] **Get SHA256** of binary
- [ ] **Create Homebrew tap** repo on GitHub
- [ ] **Add formula** to `Formula/vclient.rb` with correct SHA256
- [ ] **Push formula** to tap repo
- [ ] **Upload to PyPI**: `twine upload dist/*`
- [ ] **Announce release** on your repo README

---

## After Release

### PyPI
Users can install with:
```bash
pip install vclient
```

Check: https://pypi.org/project/vclient/

### Homebrew
Users can install with:
```bash
brew tap your-username/vclient
brew install vclient
```

Check: https://github.com/your-username/homebrew-vclient

---

## Updating Future Versions

When you release v0.2.1:

```bash
# 1. Update version in setup.py and pyproject.toml to 0.2.1
# 2. Build and test
python -m build
pip install dist/vclient-0.2.1-*.whl

# 3. Create Git tag and GitHub release
git tag v0.2.1
git push origin v0.2.1
gh release create v0.2.1 dist/vclient --notes "Changelog here"

# 4. Get new SHA256
shasum -a 256 dist/vclient

# 5. Update Homebrew formula
cd ~/homebrew-vclient
# Edit Formula/vclient.rb with new version and SHA256
git add Formula/vclient.rb
git commit -m "Update vclient to v0.2.1"
git push

# 6. Upload to PyPI
twine upload dist/*
```

---

## Troubleshooting

### PyPI Upload Issues

**Error: "Invalid distribution"**
```bash
twine check dist/*
# Fix any issues, rebuild
python -m build
```

**Error: "Already exists"**
```bash
# Version already on PyPI, increment version number
# Edit setup.py: version = "0.2.1"
python -m build
twine upload dist/*
```

### Homebrew Issues

**Formula not found**
```bash
# Make sure tap is correctly named: homebrew-vclient
brew tap YOUR_USERNAME/vclient
# Not: brew tap YOUR_USERNAME/homebrew-vclient
```

**SHA256 mismatch**
```bash
# Recalculate SHA256 of your binary
shasum -a 256 dist/vclient
# Update Formula/vclient.rb
# Push changes
```

**Binary not executing**
```bash
# Make sure binary is marked executable in formula
def install
  bin.install "vclient"
  # Homebrew auto-makes it executable
end
```

---

## Support

- **PyPI Help**: https://packaging.python.org/tutorials/packaging-projects/
- **Homebrew Docs**: https://docs.brew.sh/Formula-Cookbook
- **twine**: https://twine.readthedocs.io/

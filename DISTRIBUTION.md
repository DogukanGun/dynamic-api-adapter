# vclient Distribution Guide

This guide explains how to package and distribute vclient as a standalone CLI tool.

## Current Status

✅ **vclient** is ready to distribute:
- **Standalone executable**: `dist/vclient` (8.8 MB, no Python required)
- **Python package**: `pip install vclient`
- **Homebrew formula**: Ready for `brew install vclient`
- **Linux apt**: Ready for `apt install vclient`

---

## Distribution Methods

### 1. GitHub Releases (Easiest)

Create binary releases for all platforms:

```bash
# Build for your current platform
./build.sh

# The output will be in dist/vclient-0.2.0-{platform}-{arch}/
# Upload to GitHub Releases:
# https://github.com/yc-trails/dynamic-api-adapter/releases

# Users install with:
# wget https://github.com/.../releases/download/v0.2.0/vclient-0.2.0-macos-arm64.tar.gz
# tar xzf vclient-0.2.0-macos-arm64.tar.gz
# sudo mv vclient /usr/local/bin/
```

**Platforms to build for:**
- macOS (Intel x86_64)
- macOS (Apple Silicon arm64)
- Linux (x86_64)
- Linux (ARM64)
- Windows (x86_64)

Use GitHub Actions to automate multi-platform builds.

---

### 2. Homebrew (macOS)

After publishing a GitHub release:

```bash
# Create a Homebrew tap repository
# https://github.com/yc-trails/homebrew-vclient

# Update Formula/vclient.rb with:
# - Download URL from your GitHub release
# - SHA256 checksum of the binary

# Users install with:
brew tap yc-trails/vclient
brew install vclient
```

**Generate SHA256 checksum:**
```bash
shasum -a 256 dist/vclient-0.2.0-macos-arm64.tar.gz
```

**Formula template location:**
```
https://github.com/yc-trails/homebrew-vclient/blob/main/Formula/vclient.rb
```

---

### 3. Linux APT (Ubuntu/Debian)

Two options:

#### Option A: PPA (Personal Package Archive)
```bash
# Create a PPA on Launchpad
# https://launchpad.net/

# Build .deb package
mkdir -p vclient_0.2.0-1_amd64
mkdir -p vclient_0.2.0-1_amd64/usr/local/bin
mkdir -p vclient_0.2.0-1_amd64/DEBIAN

cp dist/vclient vclient_0.2.0-1_amd64/usr/local/bin/
chmod +x vclient_0.2.0-1_amd64/usr/local/bin/vclient

# Create control file
cat > vclient_0.2.0-1_amd64/DEBIAN/control << 'EOF'
Package: vclient
Version: 0.2.0-1
Architecture: amd64
Maintainer: YC Trails <dev@example.com>
Description: Auto-discover API schemas and generate type-safe clients
Homepage: https://github.com/yc-trails/dynamic-api-adapter
EOF

dpkg-deb --build vclient_0.2.0-1_amd64
```

#### Option B: Snap (Universal Linux)
```bash
# Create snapcraft.yaml
mkdir snap
cat > snap/snapcraft.yaml << 'EOF'
name: vclient
version: '0.2.0'
summary: Auto-discover API schemas and generate clients
description: vclient generates type-safe API clients in 6 languages

parts:
  vclient:
    plugin: dump
    source: https://github.com/yc-trails/dynamic-api-adapter/releases/download/v0.2.0/vclient-0.2.0-linux-x86_64.tar.gz
    source-type: tar
    organize:
      vclient: bin/vclient

apps:
  vclient:
    command: bin/vclient
EOF

# Build and publish
snapcraft
snap push vclient_0.2.0_amd64.snap
```

Users install with:
```bash
snap install vclient
vclient --help
```

---

### 4. PyPI (Python Package Index)

For Python users who want to `pip install`:

```bash
# Ensure you have build tools
pip install build twine

# Build package
python -m build

# Upload to PyPI (requires credentials)
twine upload dist/*.whl dist/*.tar.gz
```

Users install with:
```bash
pip install vclient
vclient infer https://api.example.com
```

---

### 5. Docker

For containerized deployment:

```dockerfile
FROM python:3.12-slim

RUN pip install vclient

ENTRYPOINT ["vclient"]
CMD ["--help"]
```

Build and publish:
```bash
docker build -t yc-trails/vclient:0.2.0 .
docker push yc-trails/vclient:0.2.0
```

Users run with:
```bash
docker run yc-trails/vclient:0.2.0 infer https://api.example.com
```

---

## Recommended Distribution Strategy

**Phase 1 (MVP):**
1. ✅ Create standalone executable with PyInstaller
2. ✅ Test on macOS and Linux
3. Publish to GitHub Releases (manual builds)

**Phase 2 (Growth):**
1. Add GitHub Actions for automated multi-platform builds
2. Create Homebrew tap
3. Publish to PyPI

**Phase 3 (Scale):**
1. Create Linux PPA or Snap
2. Add Docker images
3. Windows Chocolatey package

---

## Build Checklist

Before releasing a new version:

```bash
# 1. Update version in setup.py and pyproject.toml
VERSION="0.2.0"

# 2. Build standalone executable
./build.sh

# 3. Test on different platforms
dist/vclient infer https://be.vyonica.com --max-endpoints 2

# 4. Create GitHub release
gh release create v${VERSION} dist/vclient-${VERSION}-*

# 5. Update Homebrew formula
# Edit Formula/vclient.rb with new SHA256

# 6. Tag and push
git tag v${VERSION}
git push origin v${VERSION}
```

---

## Installation Instructions by Platform

See [INSTALL.md](INSTALL.md) for user-facing instructions.

---

## Quick Reference

| Platform | Method | Command |
|---|---|---|
| macOS | Homebrew | `brew install yc-trails/vclient/vclient` |
| Linux | Snap | `snap install vclient` |
| Linux | APT | `sudo apt install vclient` |
| Any OS | pip | `pip install vclient` |
| Any OS | Docker | `docker run yc-trails/vclient:0.2.0` |
| Any OS | Binary | Download from GitHub Releases |

---

## Testing Distribution

After publishing, test all installation methods:

```bash
# Test Homebrew
brew tap yc-trails/vclient
brew install vclient
vclient --help

# Test pip
pip install vclient
vclient --help

# Test binary
wget https://github.com/.../releases/download/v0.2.0/vclient-0.2.0-macos-arm64.tar.gz
tar xzf vclient-0.2.0-macos-arm64.tar.gz
./vclient --help

# Test Docker
docker run yc-trails/vclient:0.2.0 --help
```

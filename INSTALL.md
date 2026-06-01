# Installing vclient

`vclient` is available for macOS, Linux, and Windows. Choose your preferred installation method:

## Quick Install (Recommended)

### macOS (Homebrew)
```bash
brew tap yc-trails/tools
brew install vclient
```

### Linux (APT)
```bash
# Ubuntu/Debian
sudo apt-key adv --keyserver keyserver.ubuntu.com --recv-keys YOUR_GPG_KEY
sudo add-apt-repository ppa:yc-trails/vclient
sudo apt update
sudo apt install vclient
```

### Windows (Chocolatey)
```powershell
choco install vclient
```

---

## From Release Binary

Download the latest release for your OS:

### macOS
```bash
# Intel (x86_64)
wget https://github.com/yc-trails/dynamic-api-adapter/releases/download/v0.2.0/vclient-0.2.0-macos-x86_64.tar.gz
tar xzf vclient-0.2.0-macos-x86_64.tar.gz
sudo mv vclient /usr/local/bin/

# Apple Silicon (arm64)
wget https://github.com/yc-trails/dynamic-api-adapter/releases/download/v0.2.0/vclient-0.2.0-macos-arm64.tar.gz
tar xzf vclient-0.2.0-macos-arm64.tar.gz
sudo mv vclient /usr/local/bin/
```

### Linux
```bash
# Ubuntu/Debian (x86_64)
wget https://github.com/yc-trails/dynamic-api-adapter/releases/download/v0.2.0/vclient-0.2.0-linux-x86_64.tar.gz
tar xzf vclient-0.2.0-linux-x86_64.tar.gz
sudo mv vclient /usr/local/bin/

# Ubuntu/Debian (ARM64)
wget https://github.com/yc-trails/dynamic-api-adapter/releases/download/v0.2.0/vclient-0.2.0-linux-arm64.tar.gz
tar xzf vclient-0.2.0-linux-arm64.tar.gz
sudo mv vclient /usr/local/bin/
```

### Windows
```powershell
# Download from releases page and add to PATH, or:
# Extract to C:\Program Files\vclient\
setx PATH "%PATH%;C:\Program Files\vclient"
```

---

## From Source (Python)

### Using pip
```bash
pip install vclient
```

### Using Poetry
```bash
git clone https://github.com/yc-trails/dynamic-api-adapter
cd dynamic-api-adapter
poetry install
poetry run vclient --version
```

### Using setuptools (Development)
```bash
git clone https://github.com/yc-trails/dynamic-api-adapter
cd dynamic-api-adapter
pip install -e .
vclient --version
```

---

## Verify Installation

```bash
vclient --version
vclient --help
```

Expected output:
```
Usage: vclient [OPTIONS] COMMAND [ARGS]...

  Dynamic API Adapter CLI — Auto-discover APIs and generate type-safe clients

Commands:
  infer    Discover endpoints and infer schema from a live API
  codegen  Generate clients from an existing schema file
```

---

## Troubleshooting

### Command not found
Make sure `/usr/local/bin` is in your `$PATH`:
```bash
echo $PATH
```

If not, add it:
```bash
export PATH="/usr/local/bin:$PATH"
# Add to ~/.bashrc or ~/.zshrc to make it permanent
```

### Permission denied
```bash
chmod +x /usr/local/bin/vclient
```

### macOS: "cannot be opened because the developer cannot be verified"
```bash
xattr -d com.apple.quarantine /usr/local/bin/vclient
```

---

## Building from Source (Advanced)

To build a standalone executable for your platform:

```bash
./build.sh
# Output: dist/vclient-0.2.0-{platform}-{arch}/vclient
```

The resulting binary has **no Python dependencies** — it's fully standalone.

---

## Next Steps

```bash
# Try it out with a public API
vclient infer https://be.vyonica.com --max-endpoints 5

# See all options
vclient infer --help
vclient codegen --help
```

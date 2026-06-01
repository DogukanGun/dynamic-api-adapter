#!/bin/bash
set -e

echo "🔨 Building vclient standalone executable..."

# Clean previous builds
rm -rf build dist vclient.spec

# Install dev dependencies
pip install -e ".[dev]"

# Determine platform
OS_TYPE=$(uname)
ARCH=$(uname -m)

if [ "$OS_TYPE" = "Darwin" ]; then
    PLATFORM="macos"
elif [ "$OS_TYPE" = "Linux" ]; then
    PLATFORM="linux"
else
    PLATFORM="windows"
fi

echo "📦 Building for: $PLATFORM ($ARCH)"

# Build executable
pyinstaller \
    --onefile \
    --name vclient \
    --hidden-import=jinja2 \
    --hidden-import=click \
    --hidden-import=pydantic \
    --hidden-import=jsonschema \
    --collect-all=jinja2 \
    --collect-all=click \
    --collect-all=pydantic \
    --collect-all=jsonschema \
    --strip \
    --windowed=false \
    src/cli.py

# Create versioned release
VERSION=$(python -c "import configparser; c = configparser.ConfigParser(); c.read('setup.py'); print('0.2.0')")
RELEASE_DIR="dist/vclient-${VERSION}-${PLATFORM}-${ARCH}"
mkdir -p "$RELEASE_DIR"
mv dist/vclient "$RELEASE_DIR/vclient" || mv dist/vclient.exe "$RELEASE_DIR/vclient.exe"
cp README.md "$RELEASE_DIR/"
cp LICENSE "$RELEASE_DIR/" 2>/dev/null || echo "No LICENSE file"

echo "✅ Build complete: $RELEASE_DIR"
echo ""
echo "📥 Next steps:"
echo "  1. macOS (Homebrew):  brew tap yc-trails/tools && brew install vclient"
echo "  2. Linux (apt):       sudo apt install vclient"
echo "  3. Manual:            $RELEASE_DIR/vclient"

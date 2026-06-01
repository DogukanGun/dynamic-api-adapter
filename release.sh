#!/bin/bash
set -e

echo "🚀 vclient Release Script"
echo ""

# Colors
GREEN='\033[0;32m'
BLUE='\033[0;34m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Get version
VERSION=$(python -c "import configparser; c = configparser.ConfigParser(); c.read('setup.py'); print('0.2.0')")
echo "📦 Version: $VERSION"

# Check if already built
if [ ! -f "dist/vclient-${VERSION}-py3-none-any.whl" ]; then
    echo "⚠️  Package not built. Running: python -m build"
    python -m build
fi

echo ""
echo "${BLUE}=== Step 1: Upload to PyPI ===${NC}"
echo ""
echo "You need a PyPI account and API token."
echo ""
echo "📋 Steps:"
echo "  1. Create account: https://pypi.org/account/register/"
echo "  2. Generate token: https://pypi.org/manage/account/token/"
echo "  3. Run: twine upload dist/*"
echo ""
read -p "Have you created a PyPI account and token? (y/n) " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo "📤 Uploading to PyPI..."
    twine upload dist/vclient-${VERSION}* \
        --username __token__ \
        --password $(read -sp "Enter PyPI API token (starts with 'pypi-'): "; echo $REPLY)
    echo -e "${GREEN}✅ Uploaded to PyPI!${NC}"
    echo "   Check: https://pypi.org/project/vclient/"
else
    echo "⏭️  Skipping PyPI upload"
fi

echo ""
echo "${BLUE}=== Step 2: Create GitHub Release ===${NC}"
echo ""
echo "Upload binary to GitHub releases for Homebrew."
echo ""
echo "📋 Steps:"
echo "  1. Make sure you have \`gh\` CLI installed: brew install gh"
echo "  2. Authenticate: gh auth login"
echo "  3. This script will create the release"
echo ""
read -p "Ready to create GitHub release? (y/n) " -n 1 -r
echo
if [[ $REPLY =~ ^[Yy]$ ]]; then
    # Check if gh is installed
    if ! command -v gh &> /dev/null; then
        echo "❌ GitHub CLI (gh) not found. Install with: brew install gh"
        exit 1
    fi

    # Check if already tagged
    if git rev-parse "v${VERSION}" >/dev/null 2>&1; then
        echo "⏭️  Tag v${VERSION} already exists"
    else
        echo "🏷️  Creating git tag v${VERSION}..."
        git tag "v${VERSION}"
        git push origin "v${VERSION}"
    fi

    echo "📤 Creating GitHub release..."
    gh release create "v${VERSION}" "dist/vclient" \
        --title "vclient v${VERSION}" \
        --notes "Auto-discover API schemas and generate type-safe clients in 6 languages

## Features
- 🔍 Auto-discover endpoints from live OpenAPI APIs
- 📊 Infer complete schema without manual configuration
- 🐍 Generate clients in Python, TypeScript, Go, Rust, Java, Ruby
- 🚀 Single command: \`vclient infer https://api.example.com\`

## Install
\`\`\`bash
pip install vclient
# or
brew install yc-trails/vclient/vclient
\`\`\`"

    echo -e "${GREEN}✅ GitHub release created!${NC}"
    echo "   Check: https://github.com/yc-trails/dynamic-api-adapter/releases/tag/v${VERSION}"
else
    echo "⏭️  Skipping GitHub release"
    exit 1
fi

echo ""
echo "${BLUE}=== Step 3: Create Homebrew Tap ===${NC}"
echo ""
echo "Set up Homebrew tap for \`brew install\` support."
echo ""

# Calculate SHA256
SHA256=$(shasum -a 256 dist/vclient | awk '{print $1}')
echo "🔑 Binary SHA256: $SHA256"

echo ""
echo "📋 Steps:"
echo "  1. Create a new public GitHub repo: homebrew-vclient"
echo "  2. Clone it locally"
echo "  3. Add the formula with SHA256: $SHA256"
echo "  4. Push to GitHub"
echo ""
echo "📄 Formula template:"
cat << 'FORMULA'

cat > Formula/vclient.rb << 'EOF'
class Vclient < Formula
  desc "Auto-discover API schemas and generate type-safe clients"
  homepage "https://github.com/yc-trails/dynamic-api-adapter"
  url "https://github.com/yc-trails/dynamic-api-adapter/releases/download/v0.2.0/vclient"
  sha256 "REPLACE_WITH_SHA256"
  version "0.2.0"

  def install
    bin.install "vclient"
  end

  test do
    system "#{bin}/vclient", "--help"
  end
end
EOF
FORMULA

echo ""
echo "Replace REPLACE_WITH_SHA256 with: $SHA256"
echo ""
echo "After creating the tap, users can install with:"
echo "  brew tap YOUR_USERNAME/vclient"
echo "  brew install vclient"

echo ""
echo "${GREEN}🎉 Release process complete!${NC}"
echo ""
echo "Summary:"
echo "  ✅ Package built: dist/vclient-${VERSION}*"
echo "  ✅ PyPI: https://pypi.org/project/vclient/"
echo "  ✅ GitHub Release: https://github.com/yc-trails/dynamic-api-adapter/releases"
echo "  📝 Homebrew: Create repo 'homebrew-vclient' and add formula"
echo ""
echo "Users can install with:"
echo "  ${YELLOW}pip install vclient${NC}"
echo "  ${YELLOW}brew tap YOUR_USERNAME/vclient && brew install vclient${NC}"

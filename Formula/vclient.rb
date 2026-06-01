# Homebrew formula for vclient
class Vclient < Formula
  desc "Auto-discover API schemas and generate type-safe clients in 6 languages"
  homepage "https://github.com/yc-trails/dynamic-api-adapter"
  url "https://github.com/yc-trails/dynamic-api-adapter/releases/download/v0.2.0/vclient-0.2.0-macos-arm64.tar.gz"
  sha256 "REPLACE_WITH_SHA256_CHECKSUM"
  version "0.2.0"

  def install
    bin.install "vclient"
  end

  def test
    system "#{bin}/vclient", "--version"
  end
end

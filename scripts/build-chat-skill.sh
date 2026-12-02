#!/usr/bin/env bash
# Builds the zip that claude.ai chat users upload in Customize, Skills.
set -euo pipefail
cd "$(dirname "$0")/.."
mkdir -p dist
rm -f dist/command-centre-skill.zip
(cd skills && zip -qr ../dist/command-centre-skill.zip command-centre)
echo "dist/command-centre-skill.zip"

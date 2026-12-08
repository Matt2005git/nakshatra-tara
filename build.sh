#!/bin/bash
# Rebuild the app from source and refresh index.html at the repo root.
# Needs Node 18+ and pnpm (npm i -g pnpm). Run from the repo root: bash build.sh
set -e
ROOT="$(cd "$(dirname "$0")" && pwd)"
cd "$ROOT/app"
pnpm install --frozen-lockfile
rm -rf dist bundle.html
pnpm exec parcel build index.html --dist-dir dist --no-source-maps
pnpm exec html-inline dist/index.html > bundle.html
cp bundle.html "$ROOT/index.html"
cd "$ROOT"
python3 add_pwa.py index.html
if [ "$(grep -c manifest.webmanifest index.html)" -lt 1 ]; then echo "App tags missing from index.html"; exit 1; fi
echo "Built index.html ($(du -h index.html | cut -f1)). Next: python3 tests/smoke_test.py, then commit and push."

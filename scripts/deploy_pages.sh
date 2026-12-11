#!/bin/zsh
# Build the docs with executed tutorials and publish the HTML to the gh-pages branch.
# Source goes to main with a normal git push; this script only replaces the built site.
set -e
cd "$(dirname "$0")/.."
REPO=https://github.com/aburnim/prototype-dpdb-docs.git
BASE_URL=/prototype-dpdb-docs conda run -n dpdb-docs npx myst build --html --execute
touch _build/html/.nojekyll
cd _build/html
rm -rf .git
git init -q -b gh-pages
git add -A
git commit -q -m "Deploy docs preview $(date +%F)"
git push -q -f "$REPO" gh-pages
rm -rf .git
echo "Published: https://aburnim.github.io/prototype-dpdb-docs/"

#!/bin/bash
# Puts finished videos on a throwaway branch (one commit, replaced each time, so main stays small) and prints their links.
# bash host.sh <branch, e.g. glow-guess-media> path/a.mp4 path/b.mp4 ...   Send all of a run's videos in ONE call. Never use main as the branch.
set -e
BR=$1; shift; [[ $BR == *-media ]] || { echo "branch must end in -media"; exit 1; }
ROOT="$(cd "$(dirname "$0")" && pwd)"; T=$(mktemp -d); R=$(git -C "$ROOT" remote get-url origin); for f in "$@"; do cp "$f" $T/; done
cd $T; git init -q -b $BR; git add .; git -c user.name="Your Stuff Hates You" -c user.email=noreply@anthropic.com commit -qm "Videos waiting for upload"; H=$(git rev-parse HEAD); git remote add origin "$R"; git push -qf origin $BR
for f in *; do echo "https://raw.githubusercontent.com/yasminexlazrak/your-stuff-hates-you/$H/$f"; done

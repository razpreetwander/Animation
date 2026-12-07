#!/usr/bin/env bash
# X SUPREME Animation Studio — Skill Linker & Environment Setup
# Links every skill in skills/ into .agents/skills/ (Antigravity) and ~/.claude/skills/ (Claude Code),
# and optionally runs kit/setup.sh. Re-run with --links-only after adding new skills.
#   ./install.sh                # link skills + run kit/setup.sh
#   ./install.sh --voice        # link skills + install Kokoro TTS & Parakeet alignment (~1 GB models)
#   ./install.sh --links-only   # only refresh .agents/skills/ and ~/.claude/skills/ symlinks
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

link_into() {
  local dest="$1" rel_prefix="$2"
  mkdir -p "$dest"
  for d in "$ROOT"/skills/*/; do
    local name target
    name=$(basename "$d")
    if [ -e "$dest/$name" ] && [ ! -L "$dest/$name" ]; then
      echo "skip $name: $dest/$name already exists and is not a symlink"
      continue
    fi
    if [ -n "$rel_prefix" ]; then
      target="${rel_prefix}${name}"
    else
      target="${d%/}"
    fi
    ln -sfn "$target" "$dest/$name"
  done
}

# Workspace Antigravity skill discovery (.agents/skills/<name> -> ../../skills/<name>)
link_into "$ROOT/.agents/skills" "../../skills/"
echo "linked all skills into .agents/skills/"

# Global Claude Code skill discovery (~/.claude/skills/<name>)
CLAUDE_DEST="${CLAUDE_SKILLS_DIR:-$HOME/.claude/skills}"
link_into "$CLAUDE_DEST" ""
echo "linked all skills into $CLAUDE_DEST"

if [ "${1:-}" = "--links-only" ]; then
  echo "links updated (--links-only)"
  exit 0
fi

bash "$ROOT/kit/setup.sh" "$@"

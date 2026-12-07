#!/usr/bin/env bash
set -euo pipefail

TARGET_DIR="${1:-$HOME/.agents/skills}"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

mkdir -p "$TARGET_DIR"

for skill_dir in "$SCRIPT_DIR/skills/security"/* "$SCRIPT_DIR/skills/design"/* "$SCRIPT_DIR/skills/deploy"/*; do
  [ -d "$skill_dir" ] || continue
  name="$(basename "$skill_dir")"
  rm -rf "$TARGET_DIR/$name"
  cp -R "$skill_dir" "$TARGET_DIR/$name"
done

for motion_skill in "$SCRIPT_DIR/skills/motion/emilkowalski-skills"/*; do
  [ -d "$motion_skill" ] || continue
  name="$(basename "$motion_skill")"
  rm -rf "$TARGET_DIR/$name"
  cp -R "$motion_skill" "$TARGET_DIR/$name"
done

echo "Installed all design_skill_dev skills into $TARGET_DIR"

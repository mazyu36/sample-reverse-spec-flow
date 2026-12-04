#!/bin/bash
set -euo pipefail

if [ -d "$SKILLS_SRC" ]; then
  mkdir -p "$SPEC_REPO/.agents/skills"
  cp -R "$SKILLS_SRC/." "$SPEC_REPO/.agents/skills/"
  echo "  placed   : .agents/skills/（共通の検証・監査スキル）"
fi

# プロバイダーとモデルは利用者が選ぶため、.codex/config.toml は配置しない。

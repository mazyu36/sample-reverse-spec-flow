#!/bin/bash
set -euo pipefail

if [ -d "$SKILLS_SRC" ]; then
  mkdir -p "$SPEC_REPO/.agents/skills"
  cp -R "$SKILLS_SRC/." "$SPEC_REPO/.agents/skills/"
  echo "  placed   : .agents/skills/（共通の検証・監査スキル）"
fi

mkdir -p "$WROOT/03-audit/codex-container"
cp "$HOST_DIR/container-run.py" "$WROOT/03-audit/codex-container/container-run.py"
cp "$HOST_DIR/container.Dockerfile" "$WROOT/03-audit/codex-container/container.Dockerfile"
echo "  placed   : spec-extraction/03-audit/codex-container/（明示的なDocker実行）"

# プロバイダーとモデルは利用者が選ぶため、.codex/config.toml は配置しない。

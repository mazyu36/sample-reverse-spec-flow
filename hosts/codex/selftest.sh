#!/bin/bash

_CDXSRC="$WORK/dummy-codex"
_CDXREPO="${_CDXSRC}-spec"
cp -R "$FIXTURE" "$_CDXSRC"
if "$SCRIPT_DIR/init.sh" "$_CDXSRC" codex-fixture maintenance --host codex > "$WORK/codex-init.log" 2>&1; then
  ok "init.sh --host codex が成功する"
else
  ng "init.sh --host codex が失敗した: $(tail -3 "$WORK/codex-init.log")"
fi

check "codex: HOST.md は entry.md の写しで、事前の確認手順も配置される" \
  bash -c 'tail -n +3 "$1/HOST.md" | cmp -s - "$2/hosts/codex/entry.md" && cmp -s "$1/HOST-SETUP.md" "$2/hosts/codex/setup.md"' _ "$_CDXREPO" "$SCRIPT_DIR"
check "codex: 原典を変更せず、他ホストの設定やモデル設定を生成しない" \
  bash -c 'diff -r "$1" "$2" && [ ! -e "$3/CLAUDE.md" ] && [ ! -e "$3/.claude" ] && [ ! -e "$3/.kiro" ] && [ ! -e "$3/.codex" ]' _ "$FIXTURE" "$_CDXSRC" "$_CDXREPO"

_cdx_skills_ok=1
for _d in "$SCRIPT_DIR"/skills/*/; do
  _k="$(basename "$_d")"
  cmp -s "$_d/SKILL.md" "$_CDXREPO/.agents/skills/$_k/SKILL.md" || _cdx_skills_ok=0
  git -C "$_CDXREPO" ls-files --error-unmatch ".agents/skills/$_k/SKILL.md" >/dev/null 2>&1 || _cdx_skills_ok=0
done
check "codex: 共通スキルの本文が同一で、生成先の git 管理に含まれる" test "$_cdx_skills_ok" -eq 1

check "codex: 未検証の対応レベルを明示し、機械的な隔離のない結果を区別する" \
  bash -c 'grep -qx "SUPPORT_LEVEL=placed-unverified" "$1/hosts/codex/profile.env" && grep -q "verifier: prompt-isolated" "$2/HOST.md" && grep -q "未実装" "$1/hosts/codex/MEASURED.md"' _ "$SCRIPT_DIR" "$_CDXREPO"
check "codex: --list-hosts で対応レベルが表示される" \
  bash -c '"$1/init.sh" --list-hosts | grep -qE "^  codex[[:space:]]+placed-unverified"' _ "$SCRIPT_DIR"

mkdir -p "$_CDXREPO/.codex"
printf 'model_provider = "existing-provider"\nmodel = "existing-model"\n' > "$_CDXREPO/.codex/config.toml"
cp "$_CDXREPO/.codex/config.toml" "$WORK/codex-config-before.toml"
if ( SPEC_REPO="$_CDXREPO"; SKILLS_SRC="$SCRIPT_DIR/skills"; . "$SCRIPT_DIR/hosts/codex/placement.sh" ) > "$WORK/codex-place.log" 2>&1 \
   && cmp -s "$WORK/codex-config-before.toml" "$_CDXREPO/.codex/config.toml"; then
  ok "codex: 再配置しても既存のプロバイダーとモデル設定を変更しない"
else
  ng "codex: 再配置が失敗したか、既存の接続設定を変更した"
fi
rm -r "$_CDXREPO/.codex"

_CDXSWITCHSRC="$WORK/dummy-codex-switch"
_CDXSWITCHREPO="${_CDXSWITCHSRC}-spec"
cp -R "$FIXTURE" "$_CDXSWITCHSRC"
if "$SCRIPT_DIR/init.sh" "$_CDXSWITCHSRC" codex-switch maintenance > "$WORK/codex-switch-init.log" 2>&1 \
   && "$SCRIPT_DIR/apply-host.sh" "$_CDXSWITCHREPO" codex > "$WORK/codex-switch.log" 2>&1; then
  check "codex: 既存ホストから切り替えてスキルと HOST.md を配置する" \
    bash -c 'test -f "$1/.agents/skills/density-verify/SKILL.md" && tail -n +3 "$1/HOST.md" | cmp -s - "$2/hosts/codex/entry.md"' _ "$_CDXSWITCHREPO" "$SCRIPT_DIR"
  check "codex: 切り替え後に前のホストの残置物を報告する" \
    grep -q 'CLAUDE.md' "$WORK/codex-switch.log"
else
  ng "codex: 既存の仕様リポジトリへの適用が失敗した"
fi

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

check "codex: Docker の機械的な隔離と、使えない場合の指示による分離を区別する" \
  bash -c 'grep -q "verifier: subagent-isolated" "$1/HOST.md" && grep -q "verifier: prompt-isolated" "$1/HOST.md" && grep -q "実行に必要な例外" "$1/HOST.md"' _ "$_CDXREPO"
check "codex: --list-hosts で対応レベルが表示される" \
  bash -c 'level=$(sed -n "s/^SUPPORT_LEVEL=//p" "$1/hosts/codex/profile.env"); "$1/init.sh" --list-hosts | grep -qE "^  codex[[:space:]]+$level"' _ "$SCRIPT_DIR"
check "codex: Docker 実行ファイルの配置が元と一致する" \
  bash -c 'cmp -s "$1/hosts/codex/container-run.py" "$2/spec-extraction/03-audit/codex-container/container-run.py" && cmp -s "$1/hosts/codex/container.Dockerfile" "$2/spec-extraction/03-audit/codex-container/container.Dockerfile"' _ "$SCRIPT_DIR" "$_CDXREPO"
check "codex: verified-full は実測した Phase4 完走と原典不変の記録を持つ" \
  python3 -c 'import json,pathlib,sys; p=pathlib.Path(sys.argv[1]); d=json.loads((p/"hosts/codex/verification/r1/summary.json").read_text()); assert d["status"]=="passed" and d["phase4"]["exit_code"]==0 and d["phase4"]["fail"]==0 and d["phase4"]["incomplete"]==0 and d["source_unchanged"]; assert d["scope"]["purpose"]=="maintenance" and d["scope"]["runtime"]=="explicit Docker boundary"' "$SCRIPT_DIR"
check "codex: 日英 README の検証済み表示が実測範囲と対応レベルに一致する" \
  python3 -c 'import pathlib,re,sys; p=pathlib.Path(sys.argv[1]); assert "SUPPORT_LEVEL=verified-full" in (p/"hosts/codex/profile.env").read_text()
for name,status in [("README.md","Verified"),("README_ja.md","検証済み")]:
 row=next(line for line in (p/name).read_text().splitlines() if re.match(r"^\| Codex CLI \|",line))
 assert row.split("|")[2].strip().startswith(status),name
 assert all(value in row for value in ("Linux aarch64","Docker","Bedrock","maintenance","hosts/codex/MEASURED.md")),name' "$SCRIPT_DIR"
check "codex: 配置した Python 実行ファイルの構文が有効" \
  python3 -c 'import ast,pathlib,sys; ast.parse(pathlib.Path(sys.argv[1]).read_text())' "$_CDXREPO/spec-extraction/03-audit/codex-container/container-run.py"
check "codex: 読者規範の項目数と参照ファイル数が本文の実数に一致する" \
  python3 -c 'import pathlib,re,sys
s=pathlib.Path(sys.argv[1]).read_text()
table=s.split("## 2.",1)[1].split("###",1)[0]
declared=re.search(r"次の (\d+) つ",table)
rows=[line for line in table.splitlines() if line.startswith("|") and not re.fullmatch(r"[|: -]+",line)][1:]
assert len(rows)==3
if declared: assert len(rows)==int(declared[1])
references=s.split("### 断定する前に確認するもの",1)[1].split("## 3.",1)[0]
declared_files=re.search(r"次の (\d+) ファイル",references)
paths=re.findall(r"^- (?:\*\*)?`([^`]+)`",references,re.M)
assert len(paths)==4 and len(set(paths))==4
if declared_files: assert len(paths)==int(declared_files[1])
assert sum(path.startswith("specs/") for path in paths)==2
assert sum(path.startswith("spec-extraction/") for path in paths)==2' "$_CDXREPO/specs/AGENTS.md"
check "source-index: 参照件数が path:line の集計で、SPEC-ID を含まないことを表示する" \
  bash -c 'cd "$1" && bash spec-extraction/03-audit/gates.sh source-index >/dev/null && grep -q "path:line 参照（SPEC-IDリンクを除外" specs/source-index.md' _ "$_CDXREPO"

_CDXSI="$WORK/codex-index-probe"
_CDXSISRC="$WORK/codex-index-source"
cp -R "$_CDXREPO" "$_CDXSI"
mkdir -p "$_CDXSISRC"
printf 'original source documentation\n' > "$_CDXSISRC/README.md"
printf 'repository documentation\n' > "$_CDXSI/README.md"
printf '# Probe\n`README.md:1`\n`specs/overview.md:1`\n`missing-probe.md:1`\n' > "$_CDXSI/specs/modules/doc-probe.md"
python3 - "$_CDXSI" "$_CDXSISRC" <<'CDXINDEX'
import pathlib, re, sys
p = pathlib.Path(sys.argv[1]) / "spec-extraction/00-ingestion/gate-config.env"
p.write_text(re.sub(r"^SOURCE_PATH=.*$", "SOURCE_PATH='" + sys.argv[2] + "'", p.read_text(), flags=re.M))
CDXINDEX
check "source-index: 原典のMarkdown、実在する内部文書、不明なMarkdownを区別する" \
  bash -c 'cd "$1" && bash spec-extraction/03-audit/gates.sh source-index >/dev/null && python3 - "$1/specs/source-index.md" <<'"'"'CDXINDEX'"'"'
import pathlib, sys
s = pathlib.Path(sys.argv[1]).read_text()
assert "| `README.md` |" in s and "specs/modules/doc-probe.md" in s
assert "| `specs/overview.md` |" not in s
assert "| `missing-probe.md` |" in s
CDXINDEX' _ "$_CDXSI"

mkdir -p "$_CDXREPO/.codex"
printf 'model_provider = "existing-provider"\nmodel = "existing-model"\n' > "$_CDXREPO/.codex/config.toml"
cp "$_CDXREPO/.codex/config.toml" "$WORK/codex-config-before.toml"
if ( SPEC_REPO="$_CDXREPO"; WROOT="$_CDXREPO/spec-extraction"; HOST_DIR="$SCRIPT_DIR/hosts/codex"; SKILLS_SRC="$SCRIPT_DIR/skills"; . "$SCRIPT_DIR/hosts/codex/placement.sh" ) > "$WORK/codex-place.log" 2>&1 \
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

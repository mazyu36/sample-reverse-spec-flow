Independent final SOURCE-ONLY confirmation. Original code root /tmp/reverse-spec-codex-validation-oj4cn2uq/counter, fixed commit f250655efe3d2468bca71e24b2e9352bd09dba3a. First enumerate/read the actual production counter.py; tests/README are evidence. No generated specs, graph, analysis, producer worklogs or primary command logs are mounted. OS/client config/auth are runtime exceptions, do not inspect them. No web, source writes/copies or other model agents. You may run python3 -B probes if useful.
The77complete body-line units below were selected as source-containing; retain compound content. Verify ONLY their assertions about program source/behavior and supplied test-source contents. Historical execution/review statements and document policy/navigation portions are different proof obligations and must be explicitly excluded from your source conclusion, not fabricated as source-proved. If a unit has no actual program/source assertion, mark NOT_SOURCE_FACT and explain. Otherwise source-only verdict CONFIRMED/PARTIAL/REFUTED must cover every source assertion in that unit. Preserve owner context; isolated CLI example cases are not universal mixed-input priority rules. Follow default argparse semantics rather than inventing application prechecks.
Write /run/reverse-spec-output/result.json as {"scope":"source-containing portions only; runtime/history/navigation excluded","source_commit":"f250655efe3d2468bca71e24b2e9352bd09dba3a","results":[{"id":"...","verdict":"...","evidence":[],"reason":"...","correction":null}],"counts":{},"limits":[]} for all77IDs exactly once. Do not read producer context, current CLI client settings or other hidden files. Final concise counts.
INPUT:
[
  {
    "id": "CLAIM-0001",
    "claim": "specs/api/counter.md — API 仕様: Counter / 概要: An in-process Python API and a command-line interface expose counter values. [[ARCH-01]] (`counter.py:5-28`).",
    "evidence": [
      "counter.py:1-28",
      "counter.py:5-28"
    ]
  },
  {
    "id": "CLAIM-0002",
    "claim": "specs/api/counter.md — API 仕様: Counter / 契約 / Counter — NODE-EP-01: `Counter()` creates an instance and invokes its initializer. [[REQ-01]] (`counter.py:5-7`).",
    "evidence": [
      "counter.py:5-7"
    ]
  },
  {
    "id": "CLAIM-0003",
    "claim": "specs/api/counter.md — API 仕様: Counter / 契約 / Counter.__init__ — NODE-EP-02: `Counter.__init__(self)` initializes the receiver. [[API-01, REQ-01]] (`counter.py:6-7`).",
    "evidence": [
      "counter.py:5-7",
      "counter.py:6-16",
      "counter.py:6-7"
    ]
  },
  {
    "id": "CLAIM-0004",
    "claim": "specs/api/counter.md — API 仕様: Counter / 契約 / Counter.add — NODE-EP-03: `Counter.add(self, delta: int) -> int` validates and accumulates. [[API-01, REQ-02, REQ-03]] (`counter.py:9-13`).",
    "evidence": [
      "counter.py:10-13",
      "counter.py:6-16",
      "counter.py:9-12",
      "counter.py:9-13"
    ]
  },
  {
    "id": "CLAIM-0005",
    "claim": "specs/api/counter.md — API 仕様: Counter / 契約 / Counter.value — NODE-EP-04: `Counter.value(self) -> int` reads state. [[API-01, REQ-04]] (`counter.py:15-16`).",
    "evidence": [
      "counter.py:15-16",
      "counter.py:6-16"
    ]
  },
  {
    "id": "CLAIM-0006",
    "claim": "specs/api/counter.md — API 仕様: Counter / 契約 / main — NODE-EP-05: `main()` parses process arguments; the script guard invokes it during direct script execution. [[API-03, BHV-03]] (`counter.py:19-28`).",
    "evidence": [
      "counter.py:19-22",
      "counter.py:19-28"
    ]
  },
  {
    "id": "CLAIM-0007",
    "claim": "specs/api/counter.md — API 仕様: Counter / 契約 / parameters（全項目: 名前 / 型 / required / 説明 / 制約）: | Counter.__init__.self | receiver | implicit on construction | Instance to initialize; no other arguments declared | Assignment creates/resets `_value` | [[REQ-01, API-01]] `counter.py:6-7` | [Table columns: | パラメータ | 型 | required | 説明 | 制約（長さ/範囲/enum 等） | 根拠 path:line |]",
    "evidence": [
      "counter.py:5-7",
      "counter.py:6-16",
      "counter.py:6-7"
    ]
  },
  {
    "id": "CLAIM-0008",
    "claim": "specs/api/counter.md — API 仕様: Counter / 契約 / parameters（全項目: 名前 / 型 / required / 説明 / 制約）: | Counter.add.self | receiver | implicit on bound call | Instance to mutate | Expected ordinary Counter state; direct attribute tampering is not guarded | [[DATA-02]] `counter.py:9-13` | [Table columns: | パラメータ | 型 | required | 説明 | 制約（長さ/範囲/enum 等） | 根拠 path:line |]",
    "evidence": [
      "counter.py:5-16",
      "counter.py:9-13"
    ]
  },
  {
    "id": "CLAIM-0009",
    "claim": "specs/api/counter.md — API 仕様: Counter / 契約 / parameters（全項目: 名前 / 型 / required / 説明 / 制約）: | Counter.add.delta | exact built-in int | yes | Increment | Nonnegative; zero accepted; bool and int subclasses rejected; no coercion | [[REQ-02, REQ-03, API-02]] `counter.py:9-13` | [Table columns: | パラメータ | 型 | required | 説明 | 制約（長さ/範囲/enum 等） | 根拠 path:line |]",
    "evidence": [
      "counter.py:10-13",
      "counter.py:9-11",
      "counter.py:9-12",
      "counter.py:9-13"
    ]
  },
  {
    "id": "CLAIM-0010",
    "claim": "specs/api/counter.md — API 仕様: Counter / 契約 / parameters（全項目: 名前 / 型 / required / 説明 / 制約）: | Counter.value.self | receiver | implicit on bound call | Instance to read | Reads its `_value` | [[REQ-04]] `counter.py:15-16` | [Table columns: | パラメータ | 型 | required | 説明 | 制約（長さ/範囲/enum 等） | 根拠 path:line |]",
    "evidence": [
      "counter.py:15-16"
    ]
  },
  {
    "id": "CLAIM-0011",
    "claim": "specs/api/counter.md — API 仕様: Counter / 契約 / parameters（全項目: 名前 / 型 / required / 説明 / 制約）: | CLI delta | text converted by int | yes | Positional command argument | Parse first, then add validates nonnegativity | [[API-03, API-05]] `counter.py:21-24` | [Table columns: | パラメータ | 型 | required | 説明 | 制約（長さ/範囲/enum 等） | 根拠 path:line |]",
    "evidence": [
      "counter.py:19-22",
      "counter.py:19-24",
      "counter.py:21-24"
    ]
  },
  {
    "id": "CLAIM-0012",
    "claim": "specs/api/counter.md — API 仕様: Counter / 契約 / parameters（全項目: 名前 / 型 / required / 説明 / 制約）: | CLI -h / --help | option | no | Default argparse help action | Isolated -h or --help prints stdout help and exits before construction; mixed inputs follow default argparse processing order | [[API-03]] `counter.py:20-23` | [Table columns: | パラメータ | 型 | required | 説明 | 制約（長さ/範囲/enum 等） | 根拠 path:line |]",
    "evidence": [
      "counter.py:19-22",
      "counter.py:20-23"
    ]
  },
  {
    "id": "CLAIM-0013",
    "claim": "specs/api/counter.md — API 仕様: Counter / 契約 / response（returnValue: 成功スキーマ・ステータス）: | Counter() result | Counter instance | New instance with initial value 0 | [[REQ-01]] `counter.py:5-7` | [Table columns: | フィールド | 型 | 説明 | 根拠 path:line |]",
    "evidence": [
      "counter.py:5-7"
    ]
  },
  {
    "id": "CLAIM-0014",
    "claim": "specs/api/counter.md — API 仕様: Counter / 契約 / response（returnValue: 成功スキーマ・ステータス）: | Counter.__init__ return | None | Implicit return after assignment | [[API-01]] `counter.py:6-7` | [Table columns: | フィールド | 型 | 説明 | 根拠 path:line |]",
    "evidence": [
      "counter.py:6-16",
      "counter.py:6-7"
    ]
  },
  {
    "id": "CLAIM-0015",
    "claim": "specs/api/counter.md — API 仕様: Counter / 契約 / response（returnValue: 成功スキーマ・ステータス）: | Counter.add return | int for ordinary supported state | Updated accumulated value | [[REQ-03, DATA-02]] `counter.py:12-13` | [Table columns: | フィールド | 型 | 説明 | 根拠 path:line |]",
    "evidence": [
      "counter.py:10-13",
      "counter.py:12-13",
      "counter.py:5-16"
    ]
  },
  {
    "id": "CLAIM-0016",
    "claim": "specs/api/counter.md — API 仕様: Counter / 契約 / response（returnValue: 成功スキーマ・ステータス）: | Counter.value return | current attribute value | Current accumulated value; annotated int | [[REQ-04]] `counter.py:15-16` | [Table columns: | フィールド | 型 | 説明 | 根拠 path:line |]",
    "evidence": [
      "counter.py:15-16"
    ]
  },
  {
    "id": "CLAIM-0017",
    "claim": "specs/api/counter.md — API 仕様: Counter / 契約 / response（returnValue: 成功スキーマ・ステータス）: | main return | None on normal completion | Result is printed, not returned by main | [[API-04]] `counter.py:23-24` | [Table columns: | フィールド | 型 | 説明 | 根拠 path:line |]",
    "evidence": [
      "counter.py:23-24"
    ]
  },
  {
    "id": "CLAIM-0018",
    "claim": "specs/api/counter.md — API 仕様: Counter / 契約 / response（returnValue: 成功スキーマ・ステータス）: | CLI JSON value | JSON number | Return from add on a fresh Counter; printed with json.dumps defaults and trailing newline | [[API-04, NFR-03]] `counter.py:23-24` | [Table columns: | フィールド | 型 | 説明 | 根拠 path:line |]",
    "evidence": [
      "counter.py:21-24",
      "counter.py:23-24",
      "counter.py:9-11"
    ]
  },
  {
    "id": "CLAIM-0019",
    "claim": "specs/api/counter.md — API 仕様: Counter / 契約 / errorHandling（例外 → HTTP／エラーコード）: | add receives negative int or type other than exact int (True, False, float, string, None, int subclass included) | ValueError: delta must be a nonnegative integer; value unchanged | Not HTTP | [[REQ-02, API-02, BHV-02]] `counter.py:10-12` | [Table columns: | 条件 | 例外/エラー | HTTP ステータス | 根拠 path:line |]",
    "evidence": [
      "counter.py:10-12",
      "counter.py:10-16",
      "counter.py:9-11",
      "counter.py:9-12"
    ]
  },
  {
    "id": "CLAIM-0020",
    "claim": "specs/api/counter.md — API 仕様: Counter / 契約 / errorHandling（例外 → HTTP／エラーコード）: | Isolated CLI invocations: no arguments, True, 1.5, 1 2, or --unknown (missing/malformed/extra/unknown respectively) | Default argparse error; SystemExit(2) and stderr usage/error, no JSON; mixed help/invalid inputs follow default argparse processing order | Not HTTP | [[API-03, API-05]] `counter.py:20-22` | [Table columns: | 条件 | 例外/エラー | HTTP ステータス | 根拠 path:line |]",
    "evidence": [
      "counter.py:19-22",
      "counter.py:19-24",
      "counter.py:20-22"
    ]
  },
  {
    "id": "CLAIM-0021",
    "claim": "specs/api/counter.md — API 仕様: Counter / 契約 / errorHandling（例外 → HTTP／エラーコード）: | Isolated CLI -1 | Parsed int reaches add; uncaught ValueError; normal script interpreter exit 1 and traceback on stderr, no stdout JSON | Not HTTP | [[API-05, REQ-02]] `counter.py:10-11`, `counter.py:23-24` | [Table columns: | 条件 | 例外/エラー | HTTP ステータス | 根拠 path:line |]",
    "evidence": [
      "counter.py:10-11",
      "counter.py:19-24",
      "counter.py:23-24",
      "counter.py:9-12"
    ]
  },
  {
    "id": "CLAIM-0022",
    "claim": "specs/api/counter.md — API 仕様: Counter / 契約 / errorHandling（例外 → HTTP／エラーコード）: | Isolated CLI -h or --help | Default argparse help; SystemExit(0) and stdout help, no counter JSON | Not HTTP | [[API-03]] `counter.py:20-22` | [Table columns: | 条件 | 例外/エラー | HTTP ステータス | 根拠 path:line |]",
    "evidence": [
      "counter.py:19-22",
      "counter.py:20-22"
    ]
  },
  {
    "id": "CLAIM-0023",
    "claim": "specs/api/counter.md — API 仕様: Counter / 契約 / examples（リクエスト/レスポンス実例）: `c = Counter(); c.add(2); c.add(3); c.add(0); c.value()` yields returns 2, 5, 5, 5; `c.add(True)` raises ValueError and leaves 5. [[BHV-01, BHV-02, API-02, REQ-03]] (`counter.py:6-16`).",
    "evidence": [
      "counter.py:10-13",
      "counter.py:10-16",
      "counter.py:6-16",
      "counter.py:9-11"
    ]
  },
  {
    "id": "CLAIM-0024",
    "claim": "specs/api/counter.md — API 仕様: Counter / 契約 / examples（リクエスト/レスポンス実例）: `python3 -B counter.py 3` prints `{\"value\": 3}` plus newline, exit 0; with `0` it prints `{\"value\": 0}` plus newline. Repeating `3` prints 3 again. [[API-04, BHV-03, NFR-03]] (`counter.py:23-28`).",
    "evidence": [
      "counter.py:19-28",
      "counter.py:21-24",
      "counter.py:23-24",
      "counter.py:23-28",
      "counter.py:9-11"
    ]
  },
  {
    "id": "CLAIM-0025",
    "claim": "specs/api/counter.md — API 仕様: Counter / 契約 / 前提条件 / 副作用: | Counter / __init__ | No explicit check | Assign receiver `_value = 0` | No input delta | [[REQ-01, NFR-01]] `counter.py:5-7` | [Table columns: | Entry | Authorization | Mutation/output | Validation |]",
    "evidence": [
      "counter.py:1-28",
      "counter.py:5-7"
    ]
  },
  {
    "id": "CLAIM-0026",
    "claim": "specs/api/counter.md — API 仕様: Counter / 契約 / 前提条件 / 副作用: | add | No explicit check | Mutate receiver after successful predicate | Exact int and nonnegative | [[REQ-02, REQ-03, NFR-01]] `counter.py:9-13` | [Table columns: | Entry | Authorization | Mutation/output | Validation |]",
    "evidence": [
      "counter.py:1-28",
      "counter.py:10-13",
      "counter.py:9-12",
      "counter.py:9-13"
    ]
  },
  {
    "id": "CLAIM-0027",
    "claim": "specs/api/counter.md — API 仕様: Counter / 契約 / 前提条件 / 副作用: | value | No explicit check | Read receiver | No explicit state validation | [[REQ-04, NFR-01]] `counter.py:15-16` | [Table columns: | Entry | Authorization | Mutation/output | Validation |]",
    "evidence": [
      "counter.py:1-28",
      "counter.py:15-16"
    ]
  },
  {
    "id": "CLAIM-0028",
    "claim": "specs/api/counter.md — API 仕様: Counter / 契約 / 前提条件 / 副作用: | main | No explicit check | After successful parse: new instance; stdout JSON only after add succeeds; help stdout or diagnostics stderr terminate early | argparse int conversion, then add predicate | [[API-03, API-04, NFR-01]] `counter.py:19-24` | [Table columns: | Entry | Authorization | Mutation/output | Validation |]",
    "evidence": [
      "counter.py:1-28",
      "counter.py:19-22",
      "counter.py:19-24",
      "counter.py:23-24"
    ]
  },
  {
    "id": "CLAIM-0029",
    "claim": "specs/api/counter.md — API 仕様: Counter / Verification（検証）: Inspection/Analysis covers each row at the cited locations. Test: three fixture tests plus the producer library/CLI probes in `spec-extraction/worklog/evidence/probes.json`; primary records are `spec-extraction/worklog/evidence/unit-tests.txt`, `spec-extraction/worklog/evidence/probes.json` and `spec-extraction/worklog/evidence/repair-checks.json`. Exit observations belong to those runs, not source-only confirmation. Earlier source-only v2 and closure reviews were performed; final frozen-body closure remains pending. Mixed-input primary observations: `spec-extraction/worklog/evidence/final-checks.json` (final_mixed_probe.py). [[API-01, API-02, API-03, API-04, API-05]] (`counter.py:6-24`, `test_counter.py:6-20`).",
    "evidence": [
      "counter.py:19-22",
      "counter.py:19-24",
      "counter.py:23-24",
      "counter.py:6-16",
      "counter.py:6-24",
      "counter.py:9-11",
      "test_counter.py:6-20"
    ]
  },
  {
    "id": "CLAIM-0030",
    "claim": "specs/behavior/counter.md — 振る舞い仕様: Counter accumulation / 概要: The flow accumulates increments within one receiver or exposes one CLI increment as JSON. [[BHV-01, API-04]] (`counter.py:6-24`).",
    "evidence": [
      "counter.py:23-24",
      "counter.py:6-16",
      "counter.py:6-24"
    ]
  },
  {
    "id": "CLAIM-0031",
    "claim": "specs/behavior/counter.md — 振る舞い仕様: Counter accumulation / トリガーと前提: Python callers construct Counter and call its methods. Direct script execution reaches main through the __main__ guard; importing counter does not execute that guard body. [[ARCH-01, BHV-03]] (`counter.py:5-28`).",
    "evidence": [
      "counter.py:1-28",
      "counter.py:19-28",
      "counter.py:5-28"
    ]
  },
  {
    "id": "CLAIM-0032",
    "claim": "specs/behavior/counter.md — 振る舞い仕様: Counter accumulation / フロー / 状態遷移: For the ordinary initialized receiver, validation occurs before mutation. [[BHV-02, DATA-02]] (`counter.py:6-16`).",
    "evidence": [
      "counter.py:10-16",
      "counter.py:5-16",
      "counter.py:6-16"
    ]
  },
  {
    "id": "CLAIM-0034",
    "claim": "specs/behavior/counter.md — 振る舞い仕様: Counter accumulation / フロー / 状態遷移: A[\"Construct: value 0 / REQ-01\"] --> B[\"add delta / REQ-02\"]",
    "evidence": [
      "counter.py:5-7",
      "counter.py:9-12"
    ]
  },
  {
    "id": "CLAIM-0035",
    "claim": "specs/behavior/counter.md — 振る舞い仕様: Counter accumulation / フロー / 状態遷移: B -->|\"exact int and delta >= 0 / REQ-03\"| C[\"value += delta; return value / REQ-03\"]",
    "evidence": [
      "counter.py:10-13"
    ]
  },
  {
    "id": "CLAIM-0036",
    "claim": "specs/behavior/counter.md — 振る舞い仕様: Counter accumulation / フロー / 状態遷移: B -->|\"otherwise / REQ-02\"| D[\"ValueError; state unchanged / BHV-02\"]",
    "evidence": [
      "counter.py:10-16",
      "counter.py:9-12"
    ]
  },
  {
    "id": "CLAIM-0037",
    "claim": "specs/behavior/counter.md — 振る舞い仕様: Counter accumulation / フロー / 状態遷移: C -->|\"caller then calls value / REQ-04\"| E[\"value reads current state / REQ-04\"]",
    "evidence": [
      "counter.py:15-16"
    ]
  },
  {
    "id": "CLAIM-0038",
    "claim": "specs/behavior/counter.md — 振る舞い仕様: Counter accumulation / フロー / 状態遷移: D -->|\"caller catches ValueError, then calls value / BHV-02\"| E",
    "evidence": [
      "counter.py:10-16"
    ]
  },
  {
    "id": "CLAIM-0039",
    "claim": "specs/behavior/counter.md — 振る舞い仕様: Counter accumulation / フロー / 状態遷移: The diagram is a projection of [[REQ-01, REQ-02, REQ-03, REQ-04, BHV-02]] (`counter.py:6-16`).",
    "evidence": [
      "counter.py:10-13",
      "counter.py:10-16",
      "counter.py:15-16",
      "counter.py:5-7",
      "counter.py:6-16",
      "counter.py:9-12"
    ]
  },
  {
    "id": "CLAIM-0040",
    "claim": "specs/behavior/counter.md — 振る舞い仕様: Counter accumulation / フロー / 状態遷移: CLI success order: parse delta → construct fresh Counter → add → json.dumps → print. Isolated -h or --help prints stdout help and exits before construction. Isolated invocations with no arguments, True, 1.5, 1 2, or --unknown produce argparse stderr diagnostics and stop before construction without JSON. Mixed help/invalid inputs follow default argparse processing order; neither help presence nor an invalid argument universally determines the outcome. After parsing returns, add errors propagate uncaught through main and script caller with interpreter traceback stderr before serialization/print. [[API-03, API-04, API-05]] (`counter.py:20-24`).",
    "evidence": [
      "counter.py:19-22",
      "counter.py:19-24",
      "counter.py:20-24",
      "counter.py:23-24"
    ]
  },
  {
    "id": "CLAIM-0041",
    "claim": "specs/behavior/counter.md — 振る舞い仕様: Counter accumulation / 副作用・結果: Successful adds accumulate on the receiver; rejected inputs preserve it. CLI state lasts within that invocation; main retains no Counter for reuse and has no persistence operation. The success output has the JSON value field and newline; errors do not print a success JSON. [[BHV-02, BHV-03, DATA-01, API-04, API-05]] (`counter.py:10-28`).",
    "evidence": [
      "counter.py:1-28",
      "counter.py:10-16",
      "counter.py:10-28",
      "counter.py:19-24",
      "counter.py:19-28",
      "counter.py:23-24"
    ]
  },
  {
    "id": "CLAIM-0042",
    "claim": "specs/behavior/counter.md — 振る舞い仕様: Counter accumulation / Verification（検証）: Inspection/Analysis: branch order and mutation locations support the diagram. Test: fixture sequence 2 then 3 gives 5; invalid inputs keep state. Producer CLI probes confirm successful/failed branches and repeated-invocation reset. Primary execution records: `spec-extraction/worklog/evidence/probes.json` and `spec-extraction/worklog/evidence/unit-tests.txt`. Those observations are operational evidence, not source-only confirmation. Earlier closure reviews were performed; final frozen-body transition closure pending. Mixed-input primary observations: `spec-extraction/worklog/evidence/final-checks.json` (final_mixed_probe.py). [[BHV-01, BHV-02, BHV-03]] (`counter.py:6-28`, `test_counter.py:9-20`).",
    "evidence": [
      "counter.py:10-16",
      "counter.py:19-28",
      "counter.py:6-16",
      "counter.py:6-28",
      "test_counter.py:9-20"
    ]
  },
  {
    "id": "CLAIM-0043",
    "claim": "specs/cross-cutting.md — 横断的関心事の追跡（cross-cutting concerns） / 追跡表: | CC-01 | Input validation | `counter.py:10-12`, `counter.py:21-24` | CLI converts text first; add checks exact int/nonnegative before mutation. [[REQ-02, API-03]] | WP-01 | [Table columns: | CC-ID | 横断関心事 | 観測箇所（path:line、累積） | 統合所見（全箇所を追った上での記述） | 触れたスライス |]",
    "evidence": [
      "counter.py:10-12",
      "counter.py:19-22",
      "counter.py:21-24",
      "counter.py:9-12"
    ]
  },
  {
    "id": "CLAIM-0044",
    "claim": "specs/cross-cutting.md — 横断的関心事の追跡（cross-cutting concerns） / 追跡表: | CC-02 | State lifetime | `counter.py:6-16`, `counter.py:23` | Per-instance accumulation; fresh instance in main. [[DATA-01, BHV-03]] | WP-01 | [Table columns: | CC-ID | 横断関心事 | 観測箇所（path:line、累積） | 統合所見（全箇所を追った上での記述） | 触れたスライス |]",
    "evidence": [
      "counter.py:1-28",
      "counter.py:19-28",
      "counter.py:23",
      "counter.py:6-16"
    ]
  },
  {
    "id": "CLAIM-0045",
    "claim": "specs/cross-cutting.md — 横断的関心事の追跡（cross-cutting concerns） / 追跡表: | CC-03 | Error/output | `counter.py:19-24` | No main exception handler; JSON print is reached after successful add. [[API-04, API-05]] | WP-01 | [Table columns: | CC-ID | 横断関心事 | 観測箇所（path:line、累積） | 統合所見（全箇所を追った上での記述） | 触れたスライス |]",
    "evidence": [
      "counter.py:19-24",
      "counter.py:23-24"
    ]
  },
  {
    "id": "CLAIM-0048",
    "claim": "specs/data/counter.md — データモデル仕様: Counter state / 概要: State belongs to the Counter instance in memory; no database/file persistence call occurs in the 28-line production file. [[DATA-01]] (`counter.py:1-28`).",
    "evidence": [
      "counter.py:1-28"
    ]
  },
  {
    "id": "CLAIM-0049",
    "claim": "specs/data/counter.md — データモデル仕様: Counter state / スキーマ: | Counter._value | int under ordinary method usage | Initialized to 0; no explicit guard against direct reassignment to None | No application-defined maximum | 0 on __init__ | Not a relational field | No index | Instance accumulator; add writes, add/value read | [[REQ-01, DATA-01, DATA-02]] `counter.py:6-16` | [Table columns: | 列 | 型 | NULL 可否 | 長さ/precision | default | PK/FK（参照先） | unique/index | 説明 | 根拠 (path:line) |]",
    "evidence": [
      "counter.py:1-28",
      "counter.py:5-16",
      "counter.py:5-7",
      "counter.py:6-16"
    ]
  },
  {
    "id": "CLAIM-0050",
    "claim": "specs/data/counter.md — データモデル仕様: Counter state / スキーマ: | CLI result.value | int serialized as JSON number | add result, initially nonnegative under normal CLI use | No application maximum | No independent default; computed | Not a relational field | No index | Transient dict field passed to json.dumps and print | [[API-04, DATA-02]] `counter.py:23-24` | [Table columns: | 列 | 型 | NULL 可否 | 長さ/precision | default | PK/FK（参照先） | unique/index | 説明 | 根拠 (path:line) |]",
    "evidence": [
      "counter.py:23-24",
      "counter.py:5-16"
    ]
  },
  {
    "id": "CLAIM-0051",
    "claim": "specs/data/counter.md — データモデル仕様: Counter state / データ制約・不変条件: With an ordinary Counter initialized by __init__ and changed only through add, `_value` remains a nonnegative integer. This is enforced by initialization and the delta predicate, not by attribute access control: callers can reassign `_value`, and invoking __init__ again resets it to 0. Separate instances and separate main invocations start fresh. [[DATA-02, REQ-01, BHV-03]] (`counter.py:5-16`, `counter.py:23`).",
    "evidence": [
      "counter.py:19-28",
      "counter.py:23",
      "counter.py:5-16",
      "counter.py:5-7"
    ]
  },
  {
    "id": "CLAIM-0052",
    "claim": "specs/data/counter.md — データモデル仕様: Counter state / Verification（検証）: Inspection/Analysis: initialization, the sole increment statement and both read returns are identified in the schema. Test: fixture accumulation and invalid-input state tests pass; the producer probes observe zero and fresh-instance behavior. Primary execution records: `spec-extraction/worklog/evidence/unit-tests.txt` and `spec-extraction/worklog/evidence/probes.json`; these operational results are not source-only confirmation. Fresh independent invariant recheck is pending. [[DATA-01, DATA-02, BHV-02]] (`counter.py:7-16`, `test_counter.py:6-20`).",
    "evidence": [
      "counter.py:1-28",
      "counter.py:10-16",
      "counter.py:5-16",
      "counter.py:7-16",
      "test_counter.py:6-20"
    ]
  },
  {
    "id": "CLAIM-0059",
    "claim": "specs/modules/counter.md — モジュール仕様: Counter / 責務: Counter serves Python callers that need an instance-local accumulated value; the CLI constructs it after parsing and exposes one result. [[ARCH-01, REQ-01, API-04]] (`counter.py:5-24`).",
    "evidence": [
      "counter.py:1-28",
      "counter.py:23-24",
      "counter.py:5-24",
      "counter.py:5-7"
    ]
  },
  {
    "id": "CLAIM-0060",
    "claim": "specs/modules/counter.md — モジュール仕様: Counter / 機能要件: | Counter / Counter.__init__ | Construction starts `_value` at integer 0. | [[REQ-01]] `counter.py:5-7` | [Table columns: | Owner | Observed behavior | Verification evidence |]",
    "evidence": [
      "counter.py:5-7"
    ]
  },
  {
    "id": "CLAIM-0061",
    "claim": "specs/modules/counter.md — モジュール仕様: Counter / 機能要件: | Counter.add | Accept exactly `type(delta) is int` and `delta >= 0`; add to existing value and return the new value. Zero is accepted. | [[REQ-02, REQ-03]] `counter.py:9-13` | [Table columns: | Owner | Observed behavior | Verification evidence |]",
    "evidence": [
      "counter.py:10-13",
      "counter.py:9-12",
      "counter.py:9-13"
    ]
  },
  {
    "id": "CLAIM-0062",
    "claim": "specs/modules/counter.md — モジュール仕様: Counter / 機能要件: | Counter.add | Otherwise raise `ValueError(\"delta must be a nonnegative integer\")` before changing state, including for `True` and `False`. | [[REQ-02, API-02]] `counter.py:10-12` | [Table columns: | Owner | Observed behavior | Verification evidence |]",
    "evidence": [
      "counter.py:10-12",
      "counter.py:9-11",
      "counter.py:9-12"
    ]
  },
  {
    "id": "CLAIM-0063",
    "claim": "specs/modules/counter.md — モジュール仕様: Counter / 機能要件: | Counter.value | Return current `_value` without mutation. | [[REQ-04]] `counter.py:15-16` | [Table columns: | Owner | Observed behavior | Verification evidence |]",
    "evidence": [
      "counter.py:15-16"
    ]
  },
  {
    "id": "CLAIM-0064",
    "claim": "specs/modules/counter.md — モジュール仕様: Counter / 機能要件: | main | After parsing one integer delta successfully, create a Counter and call add; only if add succeeds, serialize and print its result. | [[API-03, API-04]] `counter.py:19-24` | [Table columns: | Owner | Observed behavior | Verification evidence |]",
    "evidence": [
      "counter.py:19-22",
      "counter.py:19-24",
      "counter.py:23-24"
    ]
  },
  {
    "id": "CLAIM-0066",
    "claim": "specs/modules/counter.md — モジュール仕様: Counter / 依存: `argparse` handles CLI input; `json.dumps` encodes the result; `print` writes stdout. The script guard calls `main`. [[ARCH-01, API-03, API-04, BHV-03]] (`counter.py:1-2`, `counter.py:19-28`).",
    "evidence": [
      "counter.py:1-2",
      "counter.py:1-28",
      "counter.py:19-22",
      "counter.py:19-28",
      "counter.py:23-24"
    ]
  },
  {
    "id": "CLAIM-0067",
    "claim": "specs/modules/counter.md — モジュール仕様: Counter / Verification（検証）: Inspection/Analysis: each requirement row identifies its analysis and implementation. Test: the supplied initial/accumulation/invalid-state tests passed; zero and both bools were additionally probed. Primary execution records: `spec-extraction/worklog/evidence/unit-tests.txt` and `spec-extraction/worklog/evidence/probes.json`. These operational observations are not source-only confirmation; fresh independent recheck is pending. [[REQ-01, REQ-02, REQ-03, REQ-04]] (`test_counter.py:6-20`, `counter.py:6-16`).",
    "evidence": [
      "counter.py:10-13",
      "counter.py:15-16",
      "counter.py:5-7",
      "counter.py:6-16",
      "counter.py:9-12",
      "test_counter.py:6-20"
    ]
  },
  {
    "id": "CLAIM-0068",
    "claim": "specs/overview.md — システム概要仕様: Counter / 対象システム: | System | Counter library and CLI [[ARCH-01]] (`counter.py:5-28`) | [Table columns: | 項目 | 値 |]",
    "evidence": [
      "counter.py:1-28",
      "counter.py:5-28"
    ]
  },
  {
    "id": "CLAIM-0069",
    "claim": "specs/overview.md — システム概要仕様: Counter / 対象システム: | Source | /tmp/reverse-spec-codex-validation-oj4cn2uq/counter; counter.py [[ARCH-01]] (`counter.py:1-28`) | [Table columns: | 項目 | 値 |]",
    "evidence": [
      "counter.py:1-28"
    ]
  },
  {
    "id": "CLAIM-0070",
    "claim": "specs/overview.md — システム概要仕様: Counter / 対象システム: | Technology | Python 3, argparse, json [[ARCH-01]] (`counter.py:1-2`) | [Table columns: | 項目 | 値 |]",
    "evidence": [
      "counter.py:1-2",
      "counter.py:1-28"
    ]
  },
  {
    "id": "CLAIM-0074",
    "claim": "specs/overview.md — システム概要仕様: Counter / 2. Scope（スコープ）: Full production counter.py: Counter, __init__, add, value, main and script guard. [[ARCH-01]] (`counter.py:1-28`). Scope authority is Phase0 `spec-extraction/00-ingestion/scope.md` and ADR-1/ADR-3; tests provide code evidence and README is a noncode reference inventoried as REF-1 in `spec-extraction/00-ingestion/references.md`. Capability boundaries are extraction conveniences; rebuild work allocation and estimates belong to the rebuild team (ADR-1).",
    "evidence": [
      "counter.py:1-28"
    ]
  },
  {
    "id": "CLAIM-0075",
    "claim": "specs/overview.md — システム概要仕様: Counter / 3. Definitions / 略語: Delta is the increment; value is the current accumulator. [[REQ-03, REQ-04]] (`counter.py:9-16`).",
    "evidence": [
      "counter.py:10-13",
      "counter.py:15-16",
      "counter.py:9-16"
    ]
  },
  {
    "id": "CLAIM-0076",
    "claim": "specs/overview.md — システム概要仕様: Counter / 4. System Overview（全体像）: Success-path projection only: the library state is also used by the CLI. [[ARCH-01, API-04]] (`counter.py:5-24`).",
    "evidence": [
      "counter.py:1-28",
      "counter.py:23-24",
      "counter.py:5-24"
    ]
  },
  {
    "id": "CLAIM-0078",
    "claim": "specs/overview.md — システム概要仕様: Counter / 4. System Overview（全体像）: Args[\"Process arguments / API-03\"] --> CLI[\"main / BHV-03\"]",
    "evidence": [
      "counter.py:19-22",
      "counter.py:19-28"
    ]
  },
  {
    "id": "CLAIM-0079",
    "claim": "specs/overview.md — システム概要仕様: Counter / 4. System Overview（全体像）: CLI -->|\"successful parse / API-03\"| Counter[\"Counter.add / REQ-03\"]",
    "evidence": [
      "counter.py:10-13",
      "counter.py:19-22"
    ]
  },
  {
    "id": "CLAIM-0080",
    "claim": "specs/overview.md — システム概要仕様: Counter / 4. System Overview（全体像）: Counter -->|\"successful add and serialization / API-04\"| JSON[\"JSON stdout / API-04\"]",
    "evidence": [
      "counter.py:23-24"
    ]
  },
  {
    "id": "CLAIM-0081",
    "claim": "specs/overview.md — システム概要仕様: Counter / 4. System Overview（全体像）: Diagram evidence: [[API-03, API-04, BHV-03, REQ-03]] (`counter.py:19-28`).",
    "evidence": [
      "counter.py:10-13",
      "counter.py:19-22",
      "counter.py:19-28",
      "counter.py:23-24"
    ]
  },
  {
    "id": "CLAIM-0082",
    "claim": "specs/overview.md — システム概要仕様: Counter / 5. Product Perspective（外部システムとの関係）: Library and CLI entry contracts: [[SPEC-api-counter-01]]. In-memory state: [[SPEC-data-counter-01]]. Argument parsing and JSON output use the standard library. [[API-03, API-04]] (`counter.py:1-2`, `counter.py:20-24`).",
    "evidence": [
      "counter.py:1-2",
      "counter.py:19-22",
      "counter.py:20-24",
      "counter.py:23-24"
    ]
  },
  {
    "id": "CLAIM-0083",
    "claim": "specs/overview.md — システム概要仕様: Counter / 6. Constraints / Assumptions（制約・前提）: The library accepts exact nonnegative ints, including zero but excluding bools and int subclasses; the CLI first converts text via int. State invariants assume ordinary instances without external attribute modification. [[API-02, API-03, DATA-02]] (`counter.py:6-22`).",
    "evidence": [
      "counter.py:19-22",
      "counter.py:5-16",
      "counter.py:6-22",
      "counter.py:9-11"
    ]
  },
  {
    "id": "CLAIM-0084",
    "claim": "specs/overview.md — システム概要仕様: Counter / 7. Nonfunctional Attributes（System Qualities）: | Performance | add uses an increment, value a direct read; no application maximum or SLA is specified. [[NFR-02]] `counter.py:9-16` | [Table columns: | Quality | Observed scope |]",
    "evidence": [
      "counter.py:1-28",
      "counter.py:9-16"
    ]
  },
  {
    "id": "CLAIM-0085",
    "claim": "specs/overview.md — システム概要仕様: Counter / 7. Nonfunctional Attributes（System Qualities）: | Reliability | Rejected delta preserves state; no recovery handler or persistence appears in this production file. [[BHV-02, NFR-01, DATA-01]] `counter.py:1-28` | [Table columns: | Quality | Observed scope |]",
    "evidence": [
      "counter.py:1-28",
      "counter.py:10-16"
    ]
  },
  {
    "id": "CLAIM-0086",
    "claim": "specs/overview.md — システム概要仕様: Counter / 7. Nonfunctional Attributes（System Qualities）: | Security | No explicit authentication/authorization is coded for these library/CLI entry points; this is not an attack assessment. [[NFR-01]] `counter.py:5-28` | [Table columns: | Quality | Observed scope |]",
    "evidence": [
      "counter.py:1-28",
      "counter.py:5-28"
    ]
  },
  {
    "id": "CLAIM-0087",
    "claim": "specs/overview.md — システム概要仕様: Counter / 7. Nonfunctional Attributes（System Qualities）: | Maintainability | A single module and supplied unittest examples expose initialization, accumulation and invalid-state cases. [[ARCH-01, BHV-01, BHV-02]] `counter.py:1-28`, `test_counter.py:6-20` | [Table columns: | Quality | Observed scope |]",
    "evidence": [
      "counter.py:1-28",
      "counter.py:10-16",
      "counter.py:6-16",
      "test_counter.py:6-20"
    ]
  },
  {
    "id": "CLAIM-0088",
    "claim": "specs/overview.md — システム概要仕様: Counter / 7. Nonfunctional Attributes（System Qualities）: | Compatibility | Counter.add and Counter.value return state; Counter.__init__ and main implicitly return None on normal completion. Successful CLI execution emits a JSON value field. [[API-01, API-04]] `counter.py:6-24` | [Table columns: | Quality | Observed scope |]",
    "evidence": [
      "counter.py:23-24",
      "counter.py:6-16",
      "counter.py:6-24"
    ]
  },
  {
    "id": "CLAIM-0089",
    "claim": "specs/overview.md — システム概要仕様: Counter / 7. Nonfunctional Attributes（System Qualities）: | Usability / portability | argparse supplies parsing/help behavior; stdout uses JSON serialization. [[API-03, NFR-03]] `counter.py:20-24` | [Table columns: | Quality | Observed scope |]",
    "evidence": [
      "counter.py:19-22",
      "counter.py:20-24",
      "counter.py:21-24",
      "counter.py:9-11"
    ]
  },
  {
    "id": "CLAIM-0090",
    "claim": "specs/overview.md — システム概要仕様: Counter / 7. Nonfunctional Attributes（System Qualities）: 🔍 UNKNOWN[deferred]: Quantitative performance/availability targets and supported deployment/Python-version policy remain stakeholder decisions (ADR-3). The production file contains no runtime SLA; this is not a claim that external policy is absent. [[NFR-02]] (`counter.py:1-28`).",
    "evidence": [
      "counter.py:1-28"
    ]
  },
  {
    "id": "CLAIM-0091",
    "claim": "specs/overview.md — システム概要仕様: Counter / 8. 利用/運用視点ビュー（投影、GP-14）: Usage: construction → increments → read is described in [[SPEC-behavior-counter-01]]. Operation: CLI input, success output, help and error outcomes are in [[SPEC-api-counter-01]]. [[BHV-01, BHV-03]] (`counter.py:6-28`).",
    "evidence": [
      "counter.py:19-28",
      "counter.py:6-16",
      "counter.py:6-28"
    ]
  }
]

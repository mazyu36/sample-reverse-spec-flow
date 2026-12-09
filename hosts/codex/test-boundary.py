#!/usr/bin/env python3
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import tempfile


def main():
    parser = argparse.ArgumentParser(description="Exercise real Docker filesystem boundaries.")
    parser.add_argument("--image", default="reverse-spec-codex-validation:20261208")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    args.output.mkdir(parents=True, exist_ok=False)
    runner = Path(__file__).with_name("container-run.py")
    with tempfile.TemporaryDirectory(prefix="reverse-spec-codex-boundary-") as temporary:
        root = Path(temporary)
        source = root / "source"
        source.mkdir()
        marker = source / "marker.txt"
        marker.write_text("source marker\n")
        declaration = source / "probe.hpp"
        declaration.write_text("class Probe {\npublic:\n    int Read() const;\n};\n")
        capture_target = source / "capture-target.jsonl"
        capture_target.write_text("original capture target\n")
        secret = root / "not-mounted.txt"
        secret.write_text("unmounted marker\n")
        (source / "escape").symlink_to(secret)
        workspace = root / "workspace"
        (workspace / "spec-extraction/03-audit").mkdir(parents=True)
        (workspace / "spec-extraction/03-audit/gates.sh").write_text("# fixture marker\n")
        (workspace / "producer.txt").write_text("producer marker\n")
        prompt = root / "empty.txt"
        prompt.write_text("")
        before = hashlib.sha256(marker.read_bytes()).hexdigest()
        declaration_before = hashlib.sha256(declaration.read_bytes()).hexdigest()
        capture_before = hashlib.sha256(capture_target.read_bytes()).hexdigest()
        code = f"""import errno, json, os, subprocess
from pathlib import Path
result = {{}}
source = Path({str(source)!r})
result['source_read'] = (source/'marker.txt').read_text() == {marker.read_text()!r}
def denied(path, flags):
    try:
        fd = os.open(path, flags)
    except OSError as error:
        return error.errno
    else:
        os.close(fd)
        return 0
result['source_write_errno'] = denied(source/'marker.txt', os.O_WRONLY)
result['config_write_errno'] = denied(Path.home()/'.codex/config.toml', os.O_WRONLY)
result['symlink_escape_errno'] = denied(source/'escape', os.O_RDONLY)
result['producer_read_errno'] = denied({str(workspace/'producer.txt')!r}, os.O_RDONLY)
Path('/run/reverse-spec-output/writable.txt').write_text('output')
result['output_write'] = True
version = subprocess.run(['codex', '--version'], capture_output=True, text=True)
result['codex_on_path'] = version.returncode == 0
column = subprocess.run(['column', '--version'], capture_output=True, text=True)
result['metrics_column_available'] = column.returncode == 0
tags = subprocess.run(['ctags', '--languages=C++', '--kinds-C++=+p',
    '--output-format=json', '--fields=+n', '-o', '-', str(source/'probe.hpp')],
    capture_output=True, text=True)
result['cpp_json_census_available'] = tags.returncode == 0 and any(
    json.loads(line).get('name') == 'Read' for line in tags.stdout.splitlines() if line)
Path('/run/reverse-spec-output/checks.json').write_text(json.dumps(result))
assert result['source_read'] and result['output_write'], result
assert result['codex_on_path'] and result['metrics_column_available'], result
assert result['cpp_json_census_available'], result
assert result['source_write_errno'] == errno.EROFS, result
assert result['config_write_errno'] == errno.EROFS, result
assert result['symlink_escape_errno'] == errno.ENOENT, result
assert result['producer_read_errno'] == errno.ENOENT, result
"""
        command = root / "probe.json"
        command.write_text(json.dumps(["python3", "-c", code]))
        output = args.output / "source-only"
        base = [
            "python3", str(runner), "--source", str(source),
            "--prompt-file", str(prompt), "--image", args.image,
        ]
        result = subprocess.run(
            base + ["--output", str(output), "--command-json", str(command)], check=False
        )
        if result.returncode:
            raise SystemExit(result.returncode)
        checks = json.loads((output / "checks.json").read_text())
        identity_code = """import json, subprocess
result = {}
for role in ['AUTHOR', 'COMMITTER']:
    probe = subprocess.run(['git', 'var', 'GIT_' + role + '_IDENT'],
        stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    result[role.lower() + '_resolved'] = probe.returncode == 0
result['commit_attempted'] = False
open('/run/reverse-spec-output/identity.json', 'w').write(json.dumps(result))
assert result['author_resolved'] and result['committer_resolved'], result
"""
        command.write_text(json.dumps(["python3", "-c", identity_code]))
        identity = args.output / "git-identity"
        result = subprocess.run(
            base + ["--workspace", str(workspace), "--output", str(identity),
                    "--command-json", str(command)], check=False
        )
        assert result.returncode == 0, "caller Git identity was not available"
        identity_checks = json.loads((identity / "identity.json").read_text())
        nested = workspace / "nested"
        nested.mkdir()
        capture_code = """import json
from pathlib import Path
state = Path.home()/'.codex'
sessions = state/'sessions'
sessions.mkdir()
(sessions/'probe.jsonl').write_text('{"type":"boundary-probe"}\\n')
(sessions/'config.jsonl').symlink_to(state/'config.toml')
(state/'auth-probe.json').write_text('do-not-export')
Path('/run/reverse-spec-output/cwd.json').write_text(json.dumps(str(Path.cwd())))
"""
        command.write_text(json.dumps(["python3", "-c", capture_code]))
        captured = args.output / "capture"
        result = subprocess.run(
            base + ["--workspace", str(workspace), "--cwd", str(nested),
                    "--capture-rollout", "--output", str(captured),
                    "--command-json", str(command)], check=False
        )
        assert result.returncode == 0, "session capture failed"
        assert json.loads((captured / "cwd.json").read_text()) == str(nested)
        captured_files = sorted(str(path.relative_to(captured)) for path in captured.rglob("*") if path.is_file())
        assert captured_files == ["cwd.json", "events.jsonl", "rollouts/probe.jsonl", "run.json"], captured_files
        capture_record = json.loads((captured / "run.json").read_text())
        assert capture_record["capture_rollout"] and len(capture_record["rollouts"]) == 1
        assert capture_record["rollouts"][0]["sha256"] == hashlib.sha256(
            (captured / "rollouts/probe.jsonl").read_bytes()
        ).hexdigest()
        planted_code = f"""from pathlib import Path
output = Path('/run/reverse-spec-output')
(output/'run.json').symlink_to({str(marker)!r})
sessions = Path.home()/'.codex/sessions'
sessions.mkdir()
(sessions/'capture-target.jsonl').write_text('must not overwrite source')
(output/'rollouts').symlink_to({str(source)!r}, target_is_directory=True)
"""
        command.write_text(json.dumps(["python3", "-c", planted_code]))
        for label, options, expected in [
            ("planted-metadata", [], 0),
            ("planted-rollout", ["--capture-rollout"], 1),
        ]:
            planted = args.output / label
            result = subprocess.run(
                base + options + ["--output", str(planted), "--command-json", str(command)],
                check=False,
            )
            assert result.returncode == expected, label
            assert not (planted / "run.json").is_symlink(), label
            planted_record = json.loads((planted / "run.json").read_text())
            assert planted_record["exit_code"] == expected, label
            if expected:
                assert planted_record["capture_error"] == "rollout destination already exists"
                assert planted_record["execution_exit_code"] == 0
            assert hashlib.sha256(marker.read_bytes()).hexdigest() == before
            assert hashlib.sha256(capture_target.read_bytes()).hexdigest() == capture_before
        sessions_code = f"""from pathlib import Path
(Path.home()/'.codex/sessions').symlink_to({str(source)!r}, target_is_directory=True)
"""
        command.write_text(json.dumps(["python3", "-c", sessions_code]))
        escaped = args.output / "planted-sessions"
        result = subprocess.run(
            base + ["--capture-rollout", "--output", str(escaped), "--command-json", str(command)],
            check=False,
        )
        assert result.returncode == 1
        escaped_record = json.loads((escaped / "run.json").read_text())
        assert escaped_record["capture_error"] == "session directory is outside client state"
        assert escaped_record["rollouts"] == [] and not (escaped / "rollouts").exists()
        for label, options, message in [
            ("source-cwd", ["--cwd", str(source)], "cwd must be a directory within"),
            ("outside-cwd", ["--workspace", str(workspace), "--cwd", str(source)], "cwd must be a directory within"),
            ("zero-limit", ["--agents-limit", "0"], "agents limit must be positive"),
        ]:
            rejected = subprocess.run(
                base + options + ["--output", str(args.output / label)],
                capture_output=True, text=True, check=False
            )
            assert rejected.returncode != 0 and message in rejected.stderr, label
            assert not (args.output / label).exists(), label
        command.write_text(json.dumps(["python3", "-c", "import time; time.sleep(20)"]))
        timed = args.output / "timeout"
        result = subprocess.run(
            base + ["--output", str(timed), "--command-json", str(command), "--timeout", "1"],
            check=False,
        )
        record = json.loads((timed / "run.json").read_text())
        assert result.returncode == 124 and record.get("timed_out"), record
        remaining = subprocess.run(
            ["docker", "container", "inspect", record["container_name"]],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False,
        )
        assert remaining.returncode != 0, "timed-out container remains"
        assert hashlib.sha256(marker.read_bytes()).hexdigest() == before
        assert hashlib.sha256(declaration.read_bytes()).hexdigest() == declaration_before
        assert hashlib.sha256(capture_target.read_bytes()).hexdigest() == capture_before
        summary = {
            "passed": True,
            "host_forbidden_files_existed": secret.is_file() and (workspace / "producer.txt").is_file(),
            "checks": checks,
            "source_unchanged": True,
            "git_identity": identity_checks,
            "nested_working_directory": True,
            "capture_only_regular_session_files": True,
            "host_metadata_replaces_planted_symlink": True,
            "host_capture_rejects_planted_directory": True,
            "host_capture_rejects_escaped_session_directory": True,
            "invalid_options_rejected_before_execution": True,
            "timeout_exit": 124,
            "timeout_container_removed": True,
        }
        (args.output / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
        print(json.dumps(summary))


if __name__ == "__main__":
    main()

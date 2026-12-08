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
        code = f"""import errno, json, os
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
Path('/run/reverse-spec-output/checks.json').write_text(json.dumps(result))
assert result['source_read'] and result['output_write'], result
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
        summary = {
            "passed": True,
            "host_forbidden_files_existed": secret.is_file() and (workspace / "producer.txt").is_file(),
            "checks": checks,
            "source_unchanged": True,
            "timeout_exit": 124,
            "timeout_container_removed": True,
        }
        (args.output / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
        print(json.dumps(summary))


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
import argparse
import hashlib
import json
import os
from pathlib import Path
import platform
import re
import signal
import shutil
import subprocess
import tempfile
import tomllib
import uuid


IMAGE = "reverse-spec-codex-validation:20261208"
CONTAINER_HOME = "/home/me"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def contains(parent, child):
    return child == parent or parent in child.parents


def vendor_root():
    executable = shutil.which("codex")
    if not executable:
        raise ValueError("codex is not installed")
    resolved = Path(executable).resolve()
    target = {
        "aarch64": "aarch64-unknown-linux-musl",
        "x86_64": "x86_64-unknown-linux-musl",
    }.get(platform.machine())
    if not target or platform.system() != "Linux":
        raise ValueError("this runner requires a Linux Codex installation")
    candidates = [resolved.parent.parent]
    candidates += list(resolved.parent.parent.glob("node_modules/@openai/codex-linux-*/vendor"))
    candidates.append(resolved.parent.parent / "vendor")
    for root in candidates:
        if (root / target / "bin/codex").is_file():
            return root, target
    raise ValueError("cannot locate the native Codex vendor directory")


def run(args):
    source = args.source.resolve(strict=True)
    workspace = args.workspace.resolve(strict=True) if args.workspace else None
    output = args.output.resolve()
    if source == Path("/") or not source.is_dir():
        raise ValueError("source must be a directory below the filesystem root")
    if workspace and (contains(source, workspace) or contains(workspace, source)):
        raise ValueError("source and workspace must be disjoint directories")
    if workspace and not (workspace / "spec-extraction/03-audit/gates.sh").is_file():
        raise ValueError("workspace must be an initialized specification repository")
    if contains(source, output) or (workspace and contains(workspace, output)):
        raise ValueError("output must be outside source and workspace")
    if output.exists() and any(output.iterdir()):
        raise ValueError("output must be new or empty")
    artifacts = [path.resolve(strict=True) for path in args.read_dir]
    for path in artifacts:
        if not path.is_dir() or contains(path, source) or contains(path, output):
            raise ValueError("read directories must not contain source or output")
    output.mkdir(parents=True, exist_ok=True)
    output.chmod(0o700)

    config = Path(os.environ.get("CODEX_HOME", str(Path.home() / ".codex"))) / "config.toml"
    config_bytes = config.read_bytes()
    settings = tomllib.loads(config_bytes.decode())
    root, target = vendor_root()
    native = root / target / "bin/codex"
    version = subprocess.check_output([str(native), "--version"], text=True).strip()
    image = subprocess.check_output(
        ["docker", "image", "inspect", args.image, "--format", "{{.Id}}"], text=True
    ).strip()
    prompt = args.prompt_file.read_text()
    if args.command_json:
        execution = json.loads(args.command_json.read_text())
        if not isinstance(execution, list) or not execution or not all(
            isinstance(value, str) for value in execution
        ):
            raise ValueError("command JSON must be a nonempty array of strings")
    else:
        execution = None

    with tempfile.TemporaryDirectory(prefix="reverse-spec-codex-client-") as temporary:
        state = Path(temporary)
        snapshot = state / "config.toml"
        snapshot.write_bytes(config_bytes)
        snapshot.chmod(0o600)
        container = "reverse-spec-codex-" + uuid.uuid4().hex
        command = [
            "docker", "run", "--rm", "--name", container, "--init", "-i",
            "--user", f"{os.getuid()}:{os.getgid()}",
            "--cap-drop", "ALL", "--security-opt", "no-new-privileges",
            "--read-only", "--tmpfs", "/tmp:rw,nosuid,nodev",
            "-e", f"HOME={CONTAINER_HOME}",
        ]

        def mount(origin, destination, readonly=True):
            if "," in str(origin) or "," in str(destination):
                raise ValueError("Docker bind paths cannot contain commas")
            value = f"type=bind,src={origin},dst={destination}"
            command.extend(["--mount", value + (",readonly" if readonly else "")])

        mount(root, "/opt/codex")
        mount(state, f"{CONTAINER_HOME}/.codex", False)
        mount(snapshot, f"{CONTAINER_HOME}/.codex/config.toml")
        aws = Path.home() / ".aws"
        if aws.is_dir():
            mount(aws, f"{CONTAINER_HOME}/.aws")
        if args.credential_bin:
            mount(args.credential_bin.resolve(strict=True), "/usr/local/bin")
        mount(source, source)
        if workspace:
            mount(workspace, workspace, False)
        for artifact in artifacts:
            mount(artifact, artifact)
        mount(output, "/run/reverse-spec-output", False)
        command.extend(["--workdir", str(workspace) if workspace else "/tmp", args.image])

        if execution:
            command.extend(execution)
        else:
            command.extend([
                f"/opt/codex/{target}/bin/codex", "exec",
                "--ephemeral", "--json", "--skip-git-repo-check",
                "--sandbox", "danger-full-access",
                "-c", 'web_search="disabled"',
                "-o", "/run/reverse-spec-output/final.md",
            ])
            for feature in [
                "apps", "plugins", "hooks", "browser_use", "browser_use_external",
                "browser_use_full_cdp_access", "computer_use", "image_generation", "view_image",
            ]:
                command.extend(["--disable", feature])
            for name in settings.get("mcp_servers", {}):
                if not re.fullmatch(r"[A-Za-z0-9_-]+", name):
                    raise ValueError("MCP server name cannot be safely overridden")
                command.extend(["-c", f"mcp_servers.{name}.enabled=false"])
            command.append("-")

        record = {
            "runner_sha256": digest(Path(__file__)),
            "container_home": CONTAINER_HOME,
            "codex_version": version,
            "binary_sha256": digest(native),
            "image_id": image,
            "model": settings.get("model"),
            "model_provider": settings.get("model_provider"),
            "user_config_snapshot_sha256": hashlib.sha256(config_bytes).hexdigest(),
            "prompt_sha256": hashlib.sha256(prompt.encode()).hexdigest(),
            "container_name": container,
            "source": str(source),
            "workspace": str(workspace) if workspace else None,
            "readonly_artifacts": [str(path) for path in artifacts],
            "boundary": "Docker read-only root, source read-only, explicit workspace/output writes, "
            "no added capabilities, no daemon socket, fresh client state, hooks/MCP/apps disabled",
            "client_settings_and_auth": "Read-only client configuration and optional AWS files "
            "remain accessible inside the container; these are runtime inputs, not analysis artifacts.",
        }
        try:
            with (output / "events.jsonl").open("w") as stream:
                result = subprocess.run(
                    command, input=prompt if execution is None else "", text=True,
                    stdout=stream, stderr=subprocess.STDOUT, timeout=args.timeout,
                )
            record["exit_code"] = result.returncode
        except subprocess.TimeoutExpired:
            record["exit_code"] = 124
            record["timed_out"] = True
        except KeyboardInterrupt:
            record["exit_code"] = 130
            record["interrupted"] = True
        finally:
            subprocess.run(
                ["docker", "rm", "-f", container],
                stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=False,
            )
        record["user_config_sha256_after"] = digest(config)
        record["user_config_unchanged_during_run"] = (
            record["user_config_snapshot_sha256"] == record["user_config_sha256_after"]
        )
        (output / "run.json").write_text(json.dumps(record, indent=2) + "\n")
        print(json.dumps({"exit_code": record["exit_code"], "output": str(output)}))
        return record["exit_code"]


def main():
    def interrupted(signum, frame):
        raise KeyboardInterrupt

    signal.signal(signal.SIGTERM, interrupted)
    parser = argparse.ArgumentParser(
        description="Explicit Docker execution; never falls back from a failed native sandbox."
    )
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--workspace", type=Path)
    parser.add_argument("--read-dir", type=Path, action="append", default=[])
    parser.add_argument("--prompt-file", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--credential-bin", type=Path)
    parser.add_argument("--command-json", type=Path)
    parser.add_argument("--image", default=IMAGE)
    parser.add_argument("--timeout", type=int, default=1800)
    args = parser.parse_args()
    raise SystemExit(run(args))


if __name__ == "__main__":
    main()

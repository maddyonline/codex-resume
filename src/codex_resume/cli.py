from __future__ import annotations

import argparse
import os
import shlex
import shutil
import subprocess
import sys
from pathlib import Path
from typing import List


def build_command(
    prompt: str,
    session_id: str | None,
    model: str,
    use_search: bool,
    use_bypass: bool,
    sandbox: str,
    config_overrides: List[str],
) -> List[str]:
    """Compose the underlying codex CLI command."""
    cmd: List[str] = [
        "codex",
        "-m",
        model,
        "-c",
        'model_reasoning_effort="high"',
        "-s",
        sandbox,
    ]

    if use_bypass:
        cmd.append("--dangerously-bypass-approvals-and-sandbox")
    if use_search:
        cmd.append("--search")

    # Additional -c overrides
    for c in config_overrides:
        cmd.extend(["-c", c])

    cmd.extend(["exec", "--skip-git-repo-check", "resume"])
    if session_id:
        cmd.append(session_id)
    else:
        cmd.append("--last")

    cmd.append(prompt)
    return cmd


def main(argv: List[str] | None = None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)

    parser = argparse.ArgumentParser(
        prog="codex-resume",
        description="Resume the most recent Codex session and send a prompt.",
    )
    parser.add_argument("prompt", help="Prompt to send after resuming. Use '-' to read from stdin.")
    parser.add_argument("--id", "-i", dest="session_id", help="Resume this session ID instead of last.")
    parser.add_argument("--model", "-m", default="gpt-5", help="Model to use (default: gpt-5)")
    parser.add_argument("--no-search", action="store_true", help="Disable web search")
    parser.add_argument(
        "--no-bypass",
        action="store_true",
        help="Do not use the dangerous bypass flag",
    )
    parser.add_argument(
        "--sandbox",
        default="danger-full-access",
        choices=["read-only", "workspace-write", "danger-full-access"],
        help="Sandbox mode (default: danger-full-access)",
    )
    parser.add_argument(
        "--config",
        action="append",
        default=[],
        metavar="KEY=VALUE",
        help="Additional -c overrides for Codex (repeatable)",
    )
    parser.add_argument("--api-key", help="OPENAI_API_KEY for this invocation (optional)")
    parser.add_argument("--dry-run", action="store_true", help="Print command and exit")

    args = parser.parse_args(argv)

    if shutil.which("codex") is None:
        print("codex-resume: 'codex' CLI not found on PATH", file=sys.stderr)
        return 127

    prompt = args.prompt
    if prompt == "-":
        prompt = sys.stdin.read()

    # If using --last, check that at least one session exists to give early feedback
    if not args.session_id:
        any_session = list(Path.home().glob(".codex/sessions/*/*/*/*.jsonl"))
        if not any_session:
            print(
                "codex-resume: no previous sessions found in ~/.codex/sessions\n"
                "Start one with: codex -m gpt-5 -c 'model_reasoning_effort=\"high\"' -s danger-full-access "
                "--dangerously-bypass-approvals-and-sandbox --search exec --skip-git-repo-check 'your prompt'",
                file=sys.stderr,
            )
            return 1

    env = os.environ.copy()
    if args.api_key:
        env["OPENAI_API_KEY"] = args.api_key

    if "OPENAI_API_KEY" not in env:
        # Warn but do not fail: codex may be logged in or use other auth
        print("codex-resume: warning: OPENAI_API_KEY not set", file=sys.stderr)

    cmd = build_command(
        prompt=prompt,
        session_id=args.session_id,
        model=args.model,
        use_search=not args.no_search,
        use_bypass=not args.no_bypass,
        sandbox=args.sandbox,
        config_overrides=args.config,
    )

    if args.dry_run:
        print(" ".join(shlex.quote(t) for t in cmd))
        return 0

    proc = subprocess.run(cmd, env=env)
    return proc.returncode


if __name__ == "__main__":
    raise SystemExit(main())


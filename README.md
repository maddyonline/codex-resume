# codex-resume

Tiny CLI wrapper to resume your last Codex session and send a prompt.

- Auto-resume the most recent session (uses `codex exec resume --last`).
- Mirrors a known-good set of flags (`-m gpt-5`, `-c model_reasoning_effort="high"`, `-s danger-full-access`, `--dangerously-bypass-approvals-and-sandbox`, `--search`).
- Works from any shell; requires the `codex` CLI on PATH.

## Install (uv)

Local path:

```
uv tool install -e .
```

From Git:

```
uv tool install git+https://github.com/maddyonline/codex-resume
```

## Usage

```
codex-resume "what is 7+5?"
# or resume a specific session
codex-resume --id 019ab2e6-0d14-73d0-ad1b-fc4b0fed9876 "continue with X"
```

Flags:
- `--id, -i` SESSION_ID: Resume a specific session (otherwise picks `--last`).
- `--model, -m` MODEL: Override model (default: `gpt-5`).
- `--no-search`: Disable web search.
- `--no-bypass`: Do not add the dangerous bypass flag.
- `--sandbox`: One of `read-only|workspace-write|danger-full-access` (default: `danger-full-access`).
- `--config KEY=VALUE`: Repeatable; forwards `-c` overrides to `codex`.
- `--api-key KEY`: Provide an API key just for this invocation.
- `--dry-run`: Print the command that would run.

Environment:
- `OPENAI_API_KEY` must be set or pass `--api-key`.

## Requirements
- Python 3.8+
- `codex` CLI installed and on PATH

## Why resume? (Example)
When you run `codex-resume`, it continues your last interactive session. That means short follow‑ups work without restating context.

```
$ codex-resume "what is 7+5?"
...
session id: 11111111-2222-3333-4444-555555555555
...
12

$ codex-resume "add 5 to that"
...
session id: 11111111-2222-3333-4444-555555555555  # same session
...
17
```

The second command understands "that" refers to the previous result because it’s the same conversation. This works for code edits, shell tasks, or research sessions too—ask incremental questions and keep going.

## License
MIT

## Contributing
See CONTRIBUTING.md.

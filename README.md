# codex-resume

Resume your last Codex session and keep context across short follow‑ups.

Quick example:

```
$ codex-resume "what is 7+5?"
12

$ codex-resume "add 5 to that"
17
```

Why it’s useful: the second command continues the same conversation, so “that” refers to the previous result. Great for incremental coding, shell tasks, or research without re‑prompting.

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
codex-resume "your prompt"
# or resume a specific session
codex-resume --id <SESSION_ID> "continue with X"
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

## License
MIT

## Contributing
See CONTRIBUTING.md.

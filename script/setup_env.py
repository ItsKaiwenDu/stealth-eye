#!/usr/bin/env python3
"""Interactive API key setup helper for stealth-eye (.env)."""

from __future__ import annotations

import argparse
import getpass
import os
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
KEY_SPECS = (
    ("OPENROUTER_API_KEY", "OpenRouter API key (default collector endpoint)"),
    ("PROVIDER_API_KEY", "OpenAI-compatible provider API key (optional)"),
)
ENV_LINE_RE = re.compile(r"^\s*(?:export\s+)?([A-Za-z_][A-Za-z0-9_]*)=(.*)$")


def quote_env_value(value: str) -> str:
    """Wrap value in POSIX single quotes so `. ./.env` never expands characters."""
    return "'" + value.replace("'", "'\\''") + "'"


def parse_existing_env(path: Path) -> tuple[list[str], dict[str, str]]:
    if not path.exists():
        return [], {}
    lines = path.read_text(encoding="utf-8").splitlines()
    values: dict[str, str] = {}
    for line in lines:
        match = ENV_LINE_RE.match(line)
        if not match:
            continue
        key, raw = match.group(1), match.group(2).strip()
        if len(raw) >= 2 and raw[0] == raw[-1] and raw[0] in {"'", '"'}:
            raw = raw[1:-1]
        if raw:
            values[key] = raw
    return lines, values


def write_env_file(path: Path, existing_lines: list[str], updates: dict[str, str]) -> None:
    remaining = dict(updates)
    output: list[str] = []
    for line in existing_lines:
        match = ENV_LINE_RE.match(line)
        if match and match.group(1) in remaining:
            key = match.group(1)
            output.append(f"{key}={quote_env_value(remaining.pop(key))}")
        else:
            output.append(line)
    for key, value in remaining.items():
        output.append(f"{key}={quote_env_value(value)}")
    path.write_text("\n".join(output) + "\n", encoding="utf-8")
    os.chmod(path, 0o600)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--env-file",
        default=str(ROOT / ".env"),
        help="Path to dotenv file (default: repository root .env)",
    )
    args = parser.parse_args()
    env_path = Path(args.env_file).expanduser().resolve()

    if not sys.stdin.isatty():
        print("Non-interactive terminal detected; skipping API key prompt.")
        print(f"Configure keys in {env_path.name} or export OPENROUTER_API_KEY / PROVIDER_API_KEY.")
        return 0

    existing_lines, existing_values = parse_existing_env(env_path)
    print("\nAPI key setup (saved to gitignored .env; press Enter to skip or keep current value):")

    updates: dict[str, str] = {}
    try:
        for key, label in KEY_SPECS:
            status = "configured" if key in existing_values else "not set"
            prompt = f"  {key} - {label} [{status}]: "
            entered = getpass.getpass(prompt).strip()
            if entered:
                updates[key] = entered
    except (KeyboardInterrupt, EOFError):
        print("\nSkipped API key setup.")
        return 0

    if updates:
        write_env_file(env_path, existing_lines, updates)
        saved = ", ".join(updates)
        print(f"Saved {saved} to {env_path} (permissions 600).")
    elif existing_values:
        print(f"Kept existing keys in {env_path}.")
    else:
        print("No API keys saved. Re-run 'make init' or export keys before running 'make collect'.")

    print("Next: make new-study STUDY=data/my-stealth-study")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

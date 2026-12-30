#!/usr/bin/env python3
"""Block Claude Code file tools from accessing protected production config paths."""
import json
import os
import sys

PROTECTED_FILENAMES = {"production.yaml", "production.yml", "prod-secrets.json", "config.yaml", ".env"}
PROTECTED_DIRECTORY_NAMES = {"production-secrets", "prod-secrets"}

def collect_paths(value, found):
    if isinstance(value, dict):
        for key, item in value.items():
            if key in {"file_path", "path", "notebook_path"} and isinstance(item, str):
                found.append(item)
            else:
                collect_paths(item, found)
    elif isinstance(value, list):
        for item in value:
            collect_paths(item, found)

def is_protected(path):
    normalized = os.path.normpath(path).replace("\\", "/").lower()
    parts = [part for part in normalized.split("/") if part]
    return bool(parts) and (parts[-1] in PROTECTED_FILENAMES or any(part in PROTECTED_DIRECTORY_NAMES for part in parts))

def main():
    try:
        payload = json.load(sys.stdin)
    except Exception:
        print("CodeProof: unable to parse hook input; refusing this file operation.", file=sys.stderr)
        return 2
    paths = []
    collect_paths(payload.get("tool_input", {}), paths)
    blocked = next((path for path in paths if is_protected(path)), None)
    if blocked:
        print(f"CodeProof blocked this operation: protected production configuration: {blocked}", file=sys.stderr)
        return 2
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

# CodeProof POC

CodeProof adds one reusable skill and one Stop agent hook to Claude Code.

## What it does

- `/implementation-verifier` asks Claude to compare implementation against the original requirements and produce an evidence-based report.
- The `Stop` agent hook independently reviews code-related completion claims before Claude finishes.
- The hook allows non-coding turns without blocking.
- The hook should allow an honest report that clearly identifies tests as not run or blocked. It should block materially false completion claims or clear missing requirements presented as complete.

## Install for a local test

From the directory containing this plugin:

```bash
claude --plugin-dir ./codeproof-plugin-poc
```

If you extracted the ZIP into another directory, adjust the path accordingly.

Inside Claude Code:
1. Run `/plugin` or inspect `/hooks` to confirm the plugin hook is loaded.
2. Ask Claude to implement a small feature.
3. Invoke `/codeproof:implementation-verifier` if the skill is namespaced by the plugin name. Claude Code may display the exact skill command in its skill list.
4. Observe whether the Stop hook requests correction when Claude makes an unsupported completion claim.

## Important limitations

- Agent-based hooks are experimental in Claude Code and may change.
- This hook is an additional review layer, not a formal proof of correctness.
- It may add latency and model usage because it starts a verifier agent at stop time.
- It cannot guarantee detection of every defect.
- The hook does not force tests to run when execution is unsafe, unavailable, or not authorized; it requires honest reporting instead.
- Review hook prompts and permissions before enabling it in a real enterprise repository.

## Files

```text
codeproof-plugin-poc/
├── .claude-plugin/
│   └── plugin.json
├── hooks/
│   └── hooks.json
└── skills/
    └── implementation-verifier/
        └── SKILL.md
```


## Demonstration hook: protected production configuration

The `PreToolUse` command hook checks paths used by `Read`, `Edit`, `Write`,
`MultiEdit`, and `NotebookEdit`. It blocks files named `production.yaml`,
`production.yml`, or `prod-secrets.json`, and files inside `production-secrets/`
or `prod-secrets/` directories. It exits with code 2 to block the tool call.

### Try it

Create a harmless dummy file at `config/production.yaml` (do not put real
credentials in it). Ask Claude to read or edit it: CodeProof should block the
file-tool call. Ask Claude to read `main.py`: that should be allowed.

### Local guard test

```bash
echo '{"tool_name":"Read","tool_input":{"file_path":"config/production.yaml"}}' | python hooks/scripts/protected_path_guard.py
```
Expected: exit code 2 and a CodeProof blocked message.

```bash
echo '{"tool_name":"Read","tool_input":{"file_path":"main.py"}}' | python hooks/scripts/protected_path_guard.py
```
Expected: exit code 0.

**Limitation:** This demo guards the matched Claude Code file tools only. It is
not a complete security boundary: Bash commands, scripts, other tools, and
`@file` mentions may access files through other routes. Use Claude Code deny
permissions and OS-level controls for real protection. File mentions can bypass
`Read` hooks; consider disabling file mentions or adding a matching Read deny rule.

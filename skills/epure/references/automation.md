# Automation: hook, pre-commit, CI

The scanners are fast (well under a second on a 25,000-word file) and need
only Python 3, so they can run on every edit, every commit or every pull
request. Calibrate the threshold on your own corpus first:

```bash
python3 scripts/slop_scan.py docs/*.md --format json \
  | python3 -c "import json,sys; d=json.load(sys.stdin); d=d if isinstance(d,list) else [d]; [print(r['index'], r['file']) for r in sorted(d, key=lambda r: -r['index'])]"
```

Set the limit a little above your existing human-written documents. Example:
19 French governance templates (Markdown) scored 0.2 to 6.7, while
chatbot-style drafts scored 140 to 243; a limit of 15 separates them with
room to spare.

## Claude Code PostToolUse hook (feedback, never blocking)

`scripts/hook_post_edit.py` reads the hook JSON on stdin, scans the file just
written, and when it finds strong tells (or an index above the limit) prints
them on stderr with exit code 2. Claude Code shows that message to Claude;
the edit itself is not undone. Clean files produce no output. The message
asks for surgical retouches, so the agent fixes spans instead of rewriting
the file.

`.claude/settings.json` (project) — adjust the path to where the skill lives
(`$CLAUDE_PROJECT_DIR/.claude/skills/epure` for a project skill,
`$HOME/.claude/skills/epure` for a personal one):

```json
{
  "hooks": {
    "PostToolUse": [
      {
        "matcher": "Edit|Write|MultiEdit",
        "hooks": [
          {
            "type": "command",
            "command": "EPURE_PATHS=docs/,README.md EPURE_MAX_INDEX=15 python3 \"$CLAUDE_PROJECT_DIR\"/.claude/skills/epure/scripts/hook_post_edit.py",
            "timeout": 20
          }
        ]
      }
    ]
  }
}
```

Environment variables: `EPURE_MAX_INDEX` (default 15),
`EPURE_PATHS` (comma-separated prefixes to watch; empty = all),
`EPURE_OFF=1` (disable without editing settings).

Smoke test, outside the live session (a hook under test must not gate the
session that is testing it):

```bash
echo '{"cwd":"'"$PWD"'","hook_event_name":"PostToolUse","tool_name":"Write","tool_input":{"file_path":"'"$PWD"'/docs/example.md"}}' \
  | python3 .claude/skills/epure/scripts/hook_post_edit.py; echo "exit=$?"
```

Expected: `exit=0` and no output on a clean file; `exit=2` and a short list
of tells on a file with chatbot residue.

## git pre-commit (blocking, opt-in)

```bash
#!/bin/sh
# .git/hooks/pre-commit — refuse a commit whose staged Markdown exceeds the limit
files=$(git diff --cached --name-only --diff-filter=ACM | grep -E '\.(md|mdx)$')
[ -z "$files" ] && exit 0
python3 .claude/skills/epure/scripts/slop_scan.py $files --fail-above 15 >/tmp/slop.txt || {
  cat /tmp/slop.txt; echo "pre-commit: AI-slop index above 15 (see report). Commit with --no-verify to override."; exit 1; }
```

## CI (report only)

```yaml
# .github/workflows/slop.yml
name: slop-report
on: pull_request
jobs:
  scan:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
        with: { fetch-depth: 0 }
      - name: Scan changed docs
        run: |
          files=$(git diff --name-only origin/${{ github.base_ref }}... -- '*.md' '*.mdx')
          [ -z "$files" ] && exit 0
          python3 .claude/skills/epure/scripts/slop_scan.py $files >> "$GITHUB_STEP_SUMMARY"
      - name: Scan changed UI
        run: |
          files=$(git diff --name-only origin/${{ github.base_ref }}... -- '*.tsx' '*.jsx' '*.html' '*.css' '*.vue' '*.svelte')
          [ -z "$files" ] && exit 0
          python3 .claude/skills/epure/scripts/ui_scan.py $files >> "$GITHUB_STEP_SUMMARY"
```

Start report-only. Turn a check into a gate only after a few weeks of
reports show that it fires on real problems and not on your house style.

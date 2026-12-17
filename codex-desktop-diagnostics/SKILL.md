---
name: codex-desktop-diagnostics
description: Diagnose recurring Codex Desktop and Codex CLI local issues such as Remote Control failures, mobile connection "request is not allowed" errors, repeated macOS keychain password prompts, compact/disconnect errors, broken current/codex symlinks, app-server daemon problems, and local network or region reachability problems. Use when the user asks why Codex Desktop, Codex CLI, remote control, mobile linking, compacting, login, app-server, or local Codex state is failing. Before executing, confirm the matched skill, why it matched, what it will do, and the output shape unless the user explicitly asks to run directly.
---

# Codex Desktop Diagnostics
## Confirmation Gate

Before executing this skill's workflow, briefly tell the user:

- the skill name you plan to use;
- why it matched the request;
- what the skill will do;
- the expected output sections or artifact.

Ask for confirmation before doing substantive work unless the user explicitly says “直接用”, “不用确认”, “现在执行”, “马上跑”, or names this exact skill and asks to run it. If multiple skills match, present the top 1-3 choices and recommend one.

Use this skill for Codex Desktop/CLI operational problems. Keep the workflow narrow: inspect local state, identify the likely layer, fix only low-risk local issues, and give the user exact manual steps for OS prompts, VPN, account, or product-side failures.

## Workflow

1. Classify the symptom:
   - Remote Control or mobile linking: app-server daemon, remote-control feature, enrollment, network/region.
   - Repeated password prompt: macOS Keychain permission or Codex credential access.
   - Compact/disconnect/stream errors: network stability, large session/image workload, current service health.
   - Missing `~/.codex/packages/standalone/current/codex`: local package install/symlink.
   - GitHub/Gmail/Drive connector issue: connector auth or tool availability.
2. Inventory local Codex state before changing anything:
   - `~/.codex/config.toml`
   - `~/.codex/state_5.sqlite`
   - `~/.codex/logs_2.sqlite`
   - `~/.codex/app-server-daemon/`
   - `~/.codex/packages/standalone/`
   - current `codex --version` and `codex --help` if the binary exists.
3. For Remote Control, check:
   - `codex features list`
   - `codex remote-control --help`
   - `codex app-server daemon --help`
   - `codex app-server daemon version`
   - `remote_control_enrollments` in `state_5.sqlite`
   - recent daemon/log rows mentioning `remote`, `control`, `allowed`, `enroll`, `websocket`, or `daemon`.
4. For network or compact failures, separate local context pressure from connectivity:
   - Count large active sessions and image-heavy work; suggest batching if the workload is large.
   - Check DNS/reachability only when network access is available or the user approves it.
   - If access to OpenAI domains fails from the Mac, tell the user to put the Mac, not only the phone, on a supported-region full-tunnel network.
5. For macOS Keychain prompts, do not edit credential files by default. Explain that "Always Allow" on the actual macOS prompt is the durable fix; "Allow" is only one-time.
6. Apply only local, reversible fixes when clearly indicated:
   - recreate a missing `current` symlink only after confirming installed standalone releases
   - restart the app-server daemon using Codex commands
   - re-enable remote control using Codex commands
   - back up before editing `config.toml`
7. Finish with:
   - likely cause
   - evidence checked
   - exact fix applied or manual steps needed
   - how to verify
   - what to avoid repeating

## Safety

- Do not delete Codex state, logs, credentials, sessions, or enrollments unless the user explicitly asks and a backup exists.
- Do not paste full auth tokens, account IDs, raw credential files, or private logs into the final answer.
- When the main issue is general local-state bloat, archiving, stale worktrees, or maintenance, focus on cleanup and pruning rather than diagnostics.
- Use connector-specific skills when the symptom is isolated to Gmail, Google Drive, GitHub, or Linear after Codex itself is working.


# Research: sources/base-system/shadow/etc/shadow-maint/groupdel-pre.d/01-kill_group_procs.sh

Source group: `group-004429-4886af950db6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/shadow/etc/shadow-maint/groupdel-pre.d/01-kill_group_procs.sh`

### Purpose
Pre-hook script for group deletion workflow (`groupdel-pre.d`) that force-terminates all running processes still associated with the target group, likely to avoid deletion failures or dangling group references.

### Important Symbols / Configuration
- `SUBJECT`: expected external input (group name being deleted), provided by the caller/framework.
- `GROUPID`: resolved numeric GID via:
  - `awk -F: '$1 == "'"${SUBJECT}"'" { print $3 }' /etc/group`
- Hardcoded `PATH`: ensures standard admin/system binaries are available in hook execution context.
- `/proc/*/status` iteration:
  - extracts `pid` from path
  - skips non-numeric entries and the current script PID (`$$`)
- Group membership check per process:
  - `grep -q '^Groups:.*\b${GROUPID}\b.*' /proc/$pid/status`
- Action:
  - `kill -9 "$pid"` (SIGKILL, non-graceful), logs failure to stderr.

### Dependencies
- Runtime tools: `awk`, `grep`, `kill`, POSIX shell.
- Linux procfs semantics: relies on `/proc/<pid>/status` and `Groups:` line format.
- System files: `/etc/group`.

### Integration Role
- Positioned as an executable in `shadow-maint/groupdel-pre.d/`, so it is part of a pre-delete hook chain for shadow/group management tooling.
- It acts as an enforcement step before group removal, ensuring no live process retains the soon-to-be-removed GID.

### Risks
- **Aggressive termination**: unconditional `SIGKILL` may cause data loss/corruption for affected services/processes.
- **Pattern portability**: `\b` in basic grep regex is implementation-sensitive; behavior may vary across grep variants.
- **Race conditions**: processes can exit/start between scan and kill; handled partially with file existence checks but still inherently racy.
- **Input trust**: assumes `SUBJECT` is safely provided; quoting is mostly careful, but hook environment quality matters.
- **Privilege assumption**: requires sufficient permissions to inspect/kill other users’ processes.

### Study Notes
- Good example of classic admin-hook design: discover target ID, scan kernel state, enforce cleanup.
- The script prefers reliability of group deletion over graceful shutdown behavior.
- If adapting, consider staged signals (`TERM` then `KILL`) and clearer logging/auditing of killed command names.


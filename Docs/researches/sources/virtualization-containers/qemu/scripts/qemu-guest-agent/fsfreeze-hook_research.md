# Research: sources/virtualization-containers/qemu/scripts/qemu-guest-agent/fsfreeze-hook

Source group: `group-036635-d0d5eee28242`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/qemu/scripts/qemu-guest-agent/fsfreeze-hook`

### Purpose
Dispatcher hook script for QEMU Guest Agent (`qemu-ga`) filesystem freeze lifecycle.  
It runs helper executables in `fsfreeze-hook.d` when `qemu-ga` receives:
- `fsfreeze-freeze` (called with `freeze` before freeze)
- `fsfreeze-thaw` (called with `thaw` after thaw)

### Important symbols / configuration
- `LOGFILE=/var/log/qga-fsfreeze-hook.log`
- `FSFREEZE_D=$(dirname -- "$0")/fsfreeze-hook.d`
- `is_ignored_file()`: filters backup/package-manager artifact filenames (`*.bak`, `*.rpmnew`, `*.dpkg-old`, etc.).
- `USE_SYSLOG`: toggles logging backend.
  - Uses logfile if writable.
  - Falls back to `logger -t qemu-ga-freeze-hook` if logfile creation/write fails.

### Dependencies
- POSIX shell (`/bin/sh`)
- Core tools: `dirname`, `date`, `touch`, `printf`, `read`
- Syslog path: `logger`
- External integration scripts: executable files under `fsfreeze-hook.d/`

### Integration role
- Acts as extension point for guest-side pre/post-freeze automation (DB flushes, app quiesce/resume, storage coordination).
- Runs each executable hook in directory order (glob order), skipping ignored/non-executable files.
- Never hard-fails the top-level script (`exit 0`), but logs per-hook success/failure.
- Preserves hook exit code even when output is piped to syslog via a POSIX-compatible FD trick (no `PIPESTATUS`).

### Risks / edge cases
- Always returns success overall, so orchestration relying only on this script exit status won’t detect hook failures.
- Execution order depends on filesystem glob ordering; no explicit ordering control beyond filenames.
- No timeout/isolation: a hanging hook can delay freeze/thaw handling.
- Logging may expose sensitive hook output if scripts print secrets.
- If `fsfreeze-hook.d` missing, script silently exits 0 (intentional but easy to misconfigure unnoticed).

### Study notes
- Good reference for robust POSIX logging fallback and pipeline exit-status capture without Bash features.
- Naming convention in `fsfreeze-hook.d` is the practical mechanism for deterministic sequencing.
- Operationally, monitor `/var/log/qga-fsfreeze-hook.log` or syslog tag `qemu-ga-freeze-hook` to validate hook behavior.


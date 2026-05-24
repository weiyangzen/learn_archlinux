# Research: sources/base-system/shadow/etc/shadow-maint/userdel-pre.d/01-kill_user_procs.sh

Source group: `group-004430-d1e785687220`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/shadow/etc/shadow-maint/userdel-pre.d/01-kill_user_procs.sh`

**Purpose**
- Pre-`userdel` maintenance hook that force-terminates processes owned by the target user (`$SUBJECT`) before account removal.

**Important symbols / behavior**
- `PATH=...`: sets a fixed administrative command path.
- `SUBJECT`: externally provided username (not defined in this file).
- Fast path:
  - Runs `ps -eo user` to check support.
  - Counts exact username matches via `grep -Fx "$SUBJECT" | wc -l`.
  - Exits early if count is `0`.
- Fallback path:
  - Iterates numeric `/proc` entries.
  - Resolves process owner with `stat -c "%U" /proc/$PID`.
  - If owner equals `$SUBJECT`, logs and sends `kill -9 $PID`.

**Dependencies**
- Shell + core utilities: `ps`, `grep`, `wc`, `ls`, `stat`, `kill`.
- Linux `/proc` filesystem presence.
- Caller must export/set `SUBJECT`.

**Integration role**
- Located under `shadow-maint/userdel-pre.d`, so it is intended to run automatically in the “before user deletion” pipeline of shadow account tooling.

**Risks / edge cases**
- Uses unconditional `SIGKILL` (`-9`): no graceful shutdown, possible data loss/corruption risk for user-owned services.
- TOCTOU/race windows when scanning `/proc` (PID reuse/process exit during scan).
- Owner matching by username string may behave unexpectedly with identity/namespace edge cases.
- If `ps -eo user` works, this script currently only checks existence/count and does not kill via `ps`; actual killing still relies on `/proc` traversal.

**Study notes**
- Confirm how `SUBJECT` is populated by the surrounding `shadow-maint` framework.
- Verify whether companion hooks perform gentler termination first (e.g., `SIGTERM`) before this hard-kill stage.
- Compare behavior with upstream `shadow` packaging to see if this is distro-customized logic.


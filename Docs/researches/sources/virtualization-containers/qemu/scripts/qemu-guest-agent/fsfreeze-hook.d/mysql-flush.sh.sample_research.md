# Research: sources/virtualization-containers/qemu/scripts/qemu-guest-agent/fsfreeze-hook.d/mysql-flush.sh.sample

Source group: `group-036636-d28b82700682`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/qemu/scripts/qemu-guest-agent/fsfreeze-hook.d/mysql-flush.sh.sample`

### Purpose
Sample `fsfreeze` hook script for QEMU guest agent lifecycle (`freeze`/`thaw`) that coordinates MySQL state with filesystem freezing:
- On `freeze`: acquires global read lock, flushes tables/logs, and waits until dirty MySQL buffers/log state are durable.
- On `thaw`: releases the held lock so writes can resume.

### Important symbols / configuration
- `MYSQL="/usr/bin/mysql"`: fixed mysql client path.
- `MYSQL_OPTS="-uroot"`: authentication/options placeholder (`-prootpassword` commented).
- `FIFO=/var/run/mysql-flush.fifo`: named pipe used to block the background mysql session until thaw.
- `flush_and_wait()`: sends:
  - `FLUSH TABLES WITH READ LOCK`
  - blocks on `read < $FIFO`
  - then `UNLOCK TABLES`.
- `freeze` branch:
  - `mkfifo $FIFO`
  - runs `flush_and_wait | mysql ... &` in background to hold lock.
  - polls `SHOW STATUS LIKE "Key_blocks_not_flushed"` until `0`.
  - polls `SHOW ENGINE INNODB STATUS` temp file until:
    - `Log sequence number` == `Log flushed up to`.
- `thaw` branch:
  - writes newline to FIFO (`echo > $FIFO`) to unblock and unlock.

### Dependencies
- Runtime tools: `sh`, `mysql` client, `mkfifo`, `mktemp`, `grep`, `tr`, `cut`, `tail`, `sleep`, `date`, `rm`.
- MySQL server must be reachable with provided credentials; script exits `0` early if mysql binary/server check fails.

### Integration role
- Intended as a hook under qemu guest agent `fsfreeze-hook.d`.
- Provides application-consistent snapshots by synchronizing DB flush/lock with VM filesystem freeze window.
- The lock persists across freeze interval by keeping a mysql session alive in background, then thaw triggers release.

### Risks / caveats
- Global read lock can block writers for entire freeze period; long freeze/thaw delays impact application availability.
- Credentials handling is insecure if password placed directly in script args.
- Fixed mysql path/options may not match distro/setup.
- FIFO in `/var/run` can become stale if abnormal termination; some cleanup exists but not comprehensive for all failure modes.
- Parsing `SHOW ENGINE INNODB STATUS` text is format-sensitive and may break across MySQL/MariaDB variants.
- Exit behavior on `thaw` when FIFO missing is hard failure (`exit 1`), which may surface noisy hook errors.

### Study notes
- Core pattern: hold DB lock in one persistent session, signal release via FIFO from separate hook invocation.
- Durability checks combine MyISAM-style key buffer metric plus InnoDB log flush parity.
- Good candidate to compare with modern alternatives (`FLUSH TABLES WITH READ LOCK` vs backup locks / engine-specific snapshot mechanisms) depending on DB version.


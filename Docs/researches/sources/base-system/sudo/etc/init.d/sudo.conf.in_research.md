# Research: sources/base-system/sudo/etc/init.d/sudo.conf.in

Source group: `group-008246-9faaf5d7f499`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/sudo/etc/init.d/aix.sh.in`

**Purpose**
- AIX boot-time init script template that deletes sudo’s timestamp directory (`@rundir@/ts`) at startup.

**Important symbols / configuration**
- `PATH=/usr/sbin:/usr/bin:/sbin`: limits command lookup to system dirs.
- `TSDIR="@rundir@/ts"`: build-time substituted runtime directory path.
- Supports only `start` action; anything else returns usage + nonzero (`rval=1`).

**Dependencies**
- POSIX shell (`/bin/sh`), `rm`, `echo`.
- Build/config system must substitute `@rundir@`.

**Integration role**
- Intended install path/linking:
  - script at `/etc/rc.d/init.d/sudo`
  - symlink `/etc/rc.d/rc2.d/S90sudo`
- Compensates for AIX behavior noted in comments: no `/var/run`, so stale sudo timestamp state must be purged explicitly.

**Risks**
- `rm -rf "$TSDIR"` is destructive if `@rundir@` substitution is wrong.
- No path existence/sanity checks before removal.
- No handling for failure of `rm`; script still exits 0 for `start` unless shell-level errors are trapped.

**Study notes**
- This is strictly a cleanup hook, not a daemon/service lifecycle script.
- Naming/ordering (`S90sudo`) suggests it runs late enough in rc2 sequence to ensure path availability.

---

### `sources/base-system/sudo/etc/init.d/hpux.sh.in`

**Purpose**
- HP-UX init script template to clear sudo timestamp directory on boot because `/var/run` is not auto-cleared on that OS.

**Important symbols / configuration**
- `#!/sbin/sh`: HP-UX-specific shell path.
- `TSDIR="@rundir@/ts"`.
- Actions:
  - `start_msg`: prints status text.
  - `start`: performs `rm -rf "$TSDIR"`.
  - others: usage + `rval=1`.

**Dependencies**
- Shell + core utilities (`rm`, `echo`).
- `@rundir@` substitution at build/install time.

**Integration role**
- Intended install/link:
  - `/sbin/init.d/sudo`
  - `/sbin/rc2.d/S900sudo`
- Fits HP-UX init conventions where `start_msg` and `start` may be called separately by boot framework.

**Risks**
- Same destructive-risk surface as AIX script if `TSDIR` resolves unexpectedly.
- No explicit error checking/logging around removal.
- Assumes boot framework calls only expected verbs.

**Study notes**
- The split `start_msg`/`start` is the key delta vs AIX variant, aligned with HP-UX init style.
- Function is still minimal: only timestamp-state reset.

---

### `sources/base-system/sudo/etc/init.d/sudo.conf.in`

**Purpose**
- `tmpfiles.d`-style config template for systemd systems to ensure sudo runtime directories are created with correct ownership/mode at boot.

**Important symbols / configuration**
- `d @rundir@ 0711 root root`: ensure runtime directory exists.
- `D @rundir@/ts 0700 root root`: create/clean timestamp subdir with strict perms.
- Comment explains SELinux motivation: avoid user-context-created dirs.

**Dependencies**
- systemd tmpfiles processing (e.g., `systemd-tmpfiles`).
- Build-time substitution of `@rundir@`.

**Integration role**
- Systemd-side equivalent of init-script cleanup/creation logic.
- Enforces root-owned, policy-compatible directory labels/permissions before sudo usage.

**Risks**
- Incorrect `@rundir@` substitution could create/manage wrong paths.
- Mode choices are security-sensitive; accidental loosening would expose timestamp metadata.

**Study notes**
- This file addresses both existence and context correctness, not just cleanup.
- SELinux context correctness is explicit rationale and likely core reason to prefer tmpfiles over lazy runtime creation.


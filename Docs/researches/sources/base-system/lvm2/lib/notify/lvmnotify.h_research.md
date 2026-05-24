# Research: sources/base-system/lvm2/lib/notify/lvmnotify.h

Source group: `group-003825-b1608859dd6a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/lvm2/lib/notify/lvmnotify.c`

**Purpose**
Implements LVM-to-`lvmdbusd` event notification plumbing. It marks VG/LV/PV changes in `cmd_context`, and later sends a single D-Bus `ExternalEvent` notification if needed.

**Important symbols / configuration**
- D-Bus constants:
  - `LVM_DBUS_DESTINATION` = `com.redhat.lvmdbus1`
  - `LVM_DBUS_PATH` = `/com/redhat/lvmdbus1/Manager`
  - `LVM_DBUS_INTERFACE` = `com.redhat.lvmdbus1.Manager`
- Lockfile constants:
  - Default: `LVM_DBUS_LOCK_FILE` = `/var/lock/lvm/lvmdbusd`
  - Override env key: `LVM_DBUS_LOCK_FILE_ENV_KEY` = `LVM_DBUSD_LOCKFILE`
- Compile-time gate: `#ifdef NOTIFYDBUS_SUPPORT`
  - Enabled build: full sd-bus implementation.
  - Disabled build: no-op stubs and `lvmnotify_is_supported() == 0`.

**Dependencies**
- Internal headers: `lib/misc/lib.h`, `lib/commands/toolcontext.h`, `lib/notify/lvmnotify.h`
- External (when enabled): `systemd/sd-bus.h`, POSIX file/lock/syscall APIs (`open`, `lockf`, `close`, `errno`).

**Integration role**
- `set_vg_notify`, `set_lv_notify`, `set_pv_notify` set flags on `cmd_context` from operation paths.
- `lvmnotify_send(cmd)` is a post-operation hook:
  1. Exits if no flags set.
  2. Clears flags immediately (one-shot behavior per invocation).
  3. Checks daemon presence via lockfile lock test (`lvmdbusd_running()`), intentionally avoiding auto-start side effects.
  4. Calls `ExternalEvent(cmd_name)` over system bus.
  5. Interprets service-not-running errors as debug-level; other failures may warn.

**Risks / edge cases**
- Conservative fallback in `lvmdbusd_running()`: unexpected lock/open errors treated as “running”, which may trigger futile notification attempts.
- Flags are cleared before bus call; transient D-Bus failure drops that notification (no retry queue).
- Correctness depends on external lockfile semantics and path/env consistency with `lvmdbusd`.
- Silent no-op behavior when built without `NOTIFYDBUS_SUPPORT` may hide expected integration unless caller checks support.

**Study notes**
- The lockfile probe is not “file exists” logic; it uses `lockf(F_TEST)` ownership semantics.
- Logging severity is intentionally nuanced to avoid noisy warnings when service/unit is absent.
- Good follow-up: inspect where `set_*_notify()` and `lvmnotify_send()` are invoked in command lifecycle to confirm ordering and failure impact.

---

### `sources/base-system/lvm2/lib/notify/lvmnotify.h`

**Purpose**
Public interface for LVM notification support and flag setters used across the codebase.

**Important symbols / configuration**
- Forward declaration: `struct cmd_context;`
- API:
  - `int lvmnotify_is_supported(void);`
  - `void lvmnotify_send(struct cmd_context *cmd);`
  - `void set_vg_notify(struct cmd_context *cmd);`
  - `void set_lv_notify(struct cmd_context *cmd);`
  - `void set_pv_notify(struct cmd_context *cmd);`

**Dependencies**
- Minimal header-only dependency footprint; relies on callers including full `cmd_context` definition where needed.

**Integration role**
- Decouples callers from build-conditional implementation details in `.c`.
- Enables callers to set coarse-grained change flags during operations and send deferred notification later.

**Risks / edge cases**
- API suggests stateful behavior on `cmd_context`; misuse (forgetting to call `lvmnotify_send`) can suppress external updates.
- No explicit error return from `lvmnotify_send`, so callers cannot directly react to notification failure.

**Study notes**
- This header is intentionally stable/thin; behavior differences are entirely in compile-time-selected `.c` implementation.


# Research: sources/base-system/systemd/src/user-sessions/user-sessions.c

Source group: `group-008884-06a10fe0eac3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/src/user-sessions/meson.build`

**Purpose**
- Registers the `systemd-user-sessions` helper as a built executable in systemd’s `libexec` set.

**Important symbols / configuration**
- `executables += [ ... ]`: appends this unit to the global executable build list.
- `libexec_template + { ... }`: inherits standard libexec build/install defaults.
- `'name': 'systemd-user-sessions'`: output binary name.
- `'conditions': ['HAVE_PAM']`: build is conditional on PAM support.
- `'sources': files('user-sessions.c')`: single translation unit.

**Dependencies**
- Build-time dependency is implicit: PAM feature detection must set `HAVE_PAM`.
- Source dependency: `user-sessions.c`.

**Integration role**
- Connects the source implementation into the systemd build graph only when PAM/session management is enabled.

**Risks**
- Feature-gating means behavior may be absent in non-PAM builds; downstream units/scripts must tolerate missing binary.
- Minimal file means most behavior assumptions are inherited from `libexec_template` (not visible here).

**Study notes**
- Trace where `systemd-user-sessions` is invoked (likely service unit or PAM/session lifecycle hook) to understand runtime entrypoints.
- Verify how `HAVE_PAM` is determined in top-level Meson options/configure checks.

---

### FILE: `sources/base-system/systemd/src/user-sessions/user-sessions.c`

**Purpose**
- Tiny command helper that toggles `/run/nologin` for session control during startup/shutdown transitions.

**Important symbols / configuration**
- `run(int argc, char *argv[])`: main command dispatcher.
- `DEFINE_MAIN_FUNCTION(run)`: systemd macro wiring `run` as program entrypoint.
- `log_setup()`: initializes logging.
- `umask(0022)`: sets process file mode creation mask.
- `mac_init()`: initializes MAC/label subsystem before filesystem operations.
- Verbs:
  - `"start"` → `unlink_or_warn("/run/nologin")`
  - `"stop"` → `create_shutdown_run_nologin_or_warn()`
- Strict CLI contract: requires exactly one verb argument; unknown verbs return `EINVAL`.

**Dependencies**
- Internal systemd utility headers:
  - `fs-util.h` (`unlink_or_warn`)
  - `label-util.h` (`mac_init`)
  - `log.h`
  - `reboot-util.h` (`create_shutdown_run_nologin_or_warn`)
  - `string-util.h` (`streq`)
  - `main-func.h` (`DEFINE_MAIN_FUNCTION`)
- Runtime dependency on writable `/run` and appropriate privileges.

**Integration role**
- Acts as a focused lifecycle utility: “start” re-allows logins by removing lock file; “stop” creates shutdown no-login state.
- Likely called by system units around boot/shutdown sequencing (exact unit wiring not shown in chunk).

**Risks**
- If invoked with wrong args/verb, it hard-fails with `EINVAL`.
- Depends on filesystem state/permissions under `/run`; warnings may mask non-fatal failures depending on caller expectations.
- Behavior intentionally narrow (only `/run/nologin`), so broader session policy is external.

**Study notes**
- Follow `create_shutdown_run_nologin_or_warn()` implementation to capture exact file content/semantics and failure handling.
- Locate unit files or targets that execute this binary to map ordering relative to login managers and shutdown targets.


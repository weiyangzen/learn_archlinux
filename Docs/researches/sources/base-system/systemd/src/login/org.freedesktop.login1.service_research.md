# Research: sources/base-system/systemd/src/login/org.freedesktop.login1.service

Source group: `group-008725-83410bb10d4f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/src/login/logind.c`
- **Purpose:** Main daemon entrypoint and orchestration for `systemd-logind`: lifecycle, startup ordering, event loop, state deserialization, and watcher setup.
- **Important symbols/config:**
  - `Manager` allocation/teardown: `manager_new()`, `manager_free()`.
  - State restore/enumeration: `manager_enumerate_*()` for devices, seats, users, sessions, inhibitors, buttons, inherited FDs.
  - Event wiring: console VT handling, udev monitors, D-Bus subscription, idle timers, reload signal.
  - Core runtime: `manager_startup()`, `manager_run()`, `run()`.
- **Dependencies:** Heavy use of `sd-event`, `sd-bus`, `sd-device`, plus logind submodules (`logind-session`, `logind-seat`, `logind-user`, `logind-device`, `logind-varlink`, etc.).
- **Integration role:** Central coordinator that binds kernel/udev/DBus/PAM/session state into one manager loop and exposes `org.freedesktop.login1`.
- **Risks:** Complex ordering (seat0 before session start), FD deserialization compatibility, VT signal edge cases, partial startup failures logged-but-continued, and many async paths where stale state can linger until GC.
- **Study notes:** Follow startup sequence in `manager_startup()` first; then trace `manager_dispatch_*` callbacks and `manager_gc()` for object lifetime behavior.

## FILE: `sources/base-system/systemd/src/login/logind.conf.in`
- **Purpose:** Template for default `logind.conf` options.
- **Important symbols/config:** `[Login]` settings for VT allocation, process killing policy, key/lid actions, inhibitor behavior, idle handling, runtime dir sizing, session/inhibitor limits, wall messages, maintenance time.
- **Dependencies:** Rendered via Jinja at build time (`KILL_USER_PROCESSES` compile-time substitution).
- **Integration role:** Primary operator-facing policy surface consumed by `manager_parse_config_file()`.
- **Risks:** Misconfiguration can cause aggressive session termination or undesired power actions.
- **Study notes:** Compare defaults here with `manager_reset_config()` and parser logic (`logind-gperf` table).

## FILE: `sources/base-system/systemd/src/login/logind.h`
- **Purpose:** Public internal interface for logind manager state and cross-module function contracts.
- **Important symbols/config:** `struct Manager` fields for object maps, GC queues, monitors, action policy, timers, limits, scheduled shutdown, idle tracking, EFI/maintenance metadata.
- **Dependencies:** Declares relationships with Seat/Session/User/Inhibitor/Button and config parser hooks.
- **Integration role:** Shared backbone across all `logind-*.c` units.
- **Risks:** Large mutable state object; field coupling can make invariants fragile.
- **Study notes:** Group fields by domain (devices/sessions/actions/timers/config) when reading; many runtime behaviors map directly to these members.

## FILE: `sources/base-system/systemd/src/login/meson.build`
- **Purpose:** Build graph for login components, binaries, modules, tests, and generated config sources.
- **Important symbols/config:** 
  - `systemd-logind` main + extracted sources.
  - `loginctl`, `systemd-inhibit`, `systemd-user-runtime-dir`.
  - PAM modules `pam_systemd`, `pam_systemd_loadkey`.
  - `logind-gperf.c` generation and config template rendering.
- **Dependencies:** Controlled by feature flags (`ENABLE_LOGIND`, `HAVE_PAM`, `ENABLE_HOMED`, SELinux-related templates).
- **Integration role:** Defines what artifacts exist and how login stack is composed.
- **Risks:** Feature-flag permutations can hide runtime paths or tests.
- **Study notes:** Use this as the component map before diving into per-file behavior.

## FILE: `sources/base-system/systemd/src/login/org.freedesktop.login1.conf`
- **Purpose:** D-Bus daemon policy for `org.freedesktop.login1`.
- **Important symbols/config:** 
  - Root can own/send/receive freely.
  - Default context denies all, then allowlists many `Manager`, `Seat`, `Session`, `User` methods and standard introspection/properties reads.
- **Dependencies:** Enforced by dbus-daemon, separate from polkit action decisions.
- **Integration role:** First authorization gate for method reachability.
- **Risks:** Overly broad allowlist can expose sensitive operations if not backed by server-side checks/polkit.
- **Study notes:** Distinguish “bus policy allow” from “logind method still checks permission”.

## FILE: `sources/base-system/systemd/src/login/org.freedesktop.login1.policy`
- **Purpose:** Polkit action catalog and defaults for login1 privileged operations.
- **Important symbols/config:** Actions cover inhibitors, power/sleep/halt/reboot paths, linger, seat device management, session/user management, reboot parameters, wall message, VT switch.
- **Dependencies:** Consumed by polkit; many actions use `imply` chains.
- **Integration role:** Fine-grained authorization layer used by login1 server methods.
- **Risks:** Default `allow_active=yes` on some actions is convenience/security tradeoff; implication chains can broaden granted capability.
- **Study notes:** Track action IDs used in code paths (`logind-polkit.c`) to connect policy to runtime checks.

## FILE: `sources/base-system/systemd/src/login/org.freedesktop.login1.service`
- **Purpose:** D-Bus activation descriptor mapping bus name to systemd unit.
- **Important symbols/config:** `Name=org.freedesktop.login1`, `Exec=/bin/false`, `SystemdService=dbus-org.freedesktop.login1.service`.
- **Dependencies:** dbus + systemd service activation.
- **Integration role:** Ensures requests activate the managed systemd unit rather than direct process launch.
- **Risks:** Minimal; wrong mapping would break activation.
- **Study notes:** `Exec=/bin/false` is intentional because systemd, not dbus-daemon, owns process startup.

## FILE: `sources/base-system/systemd/src/login/pam_systemd.c`
- **Purpose:** PAM session module for logind registration, session metadata/env setup, user-record policy application, and cleanup.
- **Important symbols/config:**
  - Argument parsing: class/type/desktop/area/debug/capability defaults.
  - User record acquisition + caching in PAM data (`systemd-user-record-*`).
  - Session creation via Varlink (`io.systemd.Login.CreateSession`) with D-Bus fallback (`CreateSession*`).
  - Environment outputs: `XDG_SESSION_*`, `XDG_RUNTIME_DIR`, optional `DBUS_SESSION_BUS_ADDRESS`, area-aware HOME/runtime handling.
  - User policy application: umask, env vars, locale, rlimits, nice, capability ambient/bounding sets.
  - OSC terminal context open/close for tty sessions.
- **Dependencies:** PAM API wrappers, sd-bus, sd-varlink, userdb/user-record, capability/cgroup parsers, terminal utilities.
- **Integration role:** Bridge between auth stack and logind/session manager semantics.
- **Risks:** Security-sensitive env/path handling, area directory ownership checks, capability mutation, complex fallback logic (varlink/dbus/pidfd compatibility).
- **Study notes:** Best reading path: `pam_sm_open_session()` → `session_context_mangle()` → `register_session()` → `setup_environment()` → `apply_user_record_settings()`; then close path in `pam_sm_close_session()`.

## FILE: `sources/base-system/systemd/src/login/pam_systemd.sym`
- **Purpose:** Symbol export map for PAM module.
- **Important symbols/config:** Exports only `pam_sm_open_session` and `pam_sm_close_session`.
- **Dependencies:** Linker version-script behavior.
- **Integration role:** Keeps module ABI minimal and avoids leaking internals.
- **Risks:** Missing exports would break PAM loading.
- **Study notes:** Standard hardening pattern for shared modules.

## FILE: `sources/base-system/systemd/src/login/pam_systemd_loadkey.c`
- **Purpose:** PAM auth helper to fetch a key from kernel keyring (default `cryptsetup`) and set `PAM_AUTHTOK`.
- **Important symbols/config:** `keyname=` option, `debug`, default keyname constant, NUL-split parsing with last token used as password.
- **Dependencies:** keyring APIs, PAM wrappers, secure erase/string utilities.
- **Integration role:** Enables password propagation from preloaded key material into PAM flow.
- **Risks:** Authentication token handling is sensitive; relies on correct keyring scoping and key freshness.
- **Study notes:** Straight-line logic; verify behaviors for `ENOKEY`/`EKEYEXPIRED` and multi-password payloads.

## FILE: `sources/base-system/systemd/src/login/pam_systemd_loadkey.sym`
- **Purpose:** Symbol export map for `pam_systemd_loadkey`.
- **Important symbols/config:** Exports only `pam_sm_authenticate`, `pam_sm_setcred`.
- **Dependencies:** Linker version-script.
- **Integration role:** Defines PAM ABI surface.
- **Risks:** Same as other `.sym` files; low.
- **Study notes:** Minimal and conventional.

## FILE: `sources/base-system/systemd/src/login/sysfs-show.c`
- **Purpose:** Seat-aware sysfs tree printer (used by login tooling output).
- **Important symbols/config:** `show_sysfs()`, recursive `show_sysfs_one()`, seat tag filtering, `master-of-seat` annotation, ellipsized tree rendering with glyphs.
- **Dependencies:** `sd-device` enumeration internals, seat/device utility helpers, terminal width helpers.
- **Integration role:** Diagnostic/introspection path for device-to-seat topology.
- **Risks:** Relies on current udev tags and sysfs structure; partial metadata can hide devices.
- **Study notes:** Recursion is prefix/tree-format driven; good file for understanding seat tag semantics.

## FILE: `sources/base-system/systemd/src/login/sysfs-show.h`
- **Purpose:** Header for sysfs seat tree display API.
- **Important symbols/config:** `show_sysfs(const char *seat, const char *prefix, unsigned columns, OutputFlags flags)`.
- **Dependencies:** Shared output flags/types.
- **Integration role:** Small API boundary for loginctl or related UI code.
- **Risks:** None significant.
- **Study notes:** Keep aligned with `sysfs-show.c` behavior and output flags.

## FILE: `sources/base-system/systemd/src/login/systemd-user.in`
- **Purpose:** PAM stack template for `systemd --user` instances.
- **Important symbols/config:** Includes `pam_unix`, `pam_loginuid`, `pam_keyinit`, `pam_namespace`, optional `pam_systemd_home`, `pam_umask`, `pam_systemd`, SELinux hooks.
- **Dependencies:** Build-time conditionals (`ENABLE_HOMED`, `HAVE_SELINUX`) and installed PAM config path.
- **Integration role:** Defines auth/session module ordering for user manager context.
- **Risks:** Ordering errors in PAM stacks can silently alter session setup/security labeling.
- **Study notes:** Compare with distro-provided PAM stacks to understand effective behavior.

## FILE: `sources/base-system/systemd/src/login/test-inhibit.c`
- **Purpose:** Manual test utility validating inhibitor creation/listing and lifecycle via D-Bus.
- **Important symbols/config:** Calls `Inhibit` and `ListInhibitors`, duplicates returned FD, closes FDs to observe inhibitor release.
- **Dependencies:** `sd-bus`, login manager bus locator, test harness macros.
- **Integration role:** Smoke test for inhibitor bookkeeping and FD-based semantics.
- **Risks:** Manual test timing (`sleep(1)`) can be flaky under load.
- **Study notes:** Demonstrates inhibitor protocol contract clearly.

## FILE: `sources/base-system/systemd/src/login/test-login-shared.c`
- **Purpose:** Unit test for `session_id_valid()` helper.
- **Important symbols/config:** Accepts simple alnum IDs (`c1`, `1234`), rejects invalid formats.
- **Dependencies:** `login-util` and shared test macros.
- **Integration role:** Guards session ID validation assumptions used across login stack.
- **Risks:** Narrow test coverage; only basic cases.
- **Study notes:** Useful as fast reference for accepted session-id syntax.

## FILE: `sources/base-system/systemd/src/login/test-login-tables.c`
- **Purpose:** Table/string conversion consistency tests for logind enums.
- **Important symbols/config:** `test_table()` checks for `HandleAction`, `InhibitMode`, `SessionClass/State/Type`, `UserState`; additional sleep action mapping check.
- **Dependencies:** enum table helpers and logind action/session/user headers.
- **Integration role:** Prevents drift between enums and string lookup tables.
- **Risks:** Doesn’t validate behavior semantics, only mapping consistency.
- **Study notes:** Good quick check when adding enum values.

## FILE: `sources/base-system/systemd/src/login/test-session-properties.c`
- **Purpose:** Manual integration tests for session property mutators over D-Bus.
- **Important symbols/config:** Exercises `SetType`, `SetDisplay`, `SetTTY`, `SetIdleHint`; verifies `TakeControl` requirement and expected error names.
- **Dependencies:** live system bus, real session object path argument, optional tty device.
- **Integration role:** Confirms access-control and state-transition behavior for session controller APIs.
- **Risks:** Environment-dependent (requires running logind/session object/tty), so flaky in CI unless carefully staged.
- **Study notes:** Strong reference for expected API contract and error behavior.

## FILE: `sources/base-system/systemd/src/login/user-runtime-dir.c`
- **Purpose:** Helper executable managing per-user runtime dir mount/unmount and tmpfs quota setup.
- **Important symbols/config:**
  - `start`: resolves user, reads logind runtime size/inode properties, mounts `/run/user/$UID` tmpfs, applies tmpfs quotas on `/tmp`, `/var/tmp`, `/dev/shm`.
  - `stop`: unmounts and removes runtime dir.
  - Fallbacks when bus query/mount/quota features unavailable.
- **Dependencies:** `sd-bus` property reads from login manager, mount/quota/fs helpers, userdb records.
- **Integration role:** Operational backend for user runtime lifecycle (used by logind user handling).
- **Risks:** Privilege-sensitive mount/quota operations, container/unsupported-quota fallbacks, cleanup ordering after detach unmount.
- **Study notes:** Key files to pair: this file + logind user lifecycle code (`logind-user*.c`) for full runtime-dir flow.


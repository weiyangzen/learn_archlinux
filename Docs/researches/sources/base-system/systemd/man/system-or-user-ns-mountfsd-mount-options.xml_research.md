# Research: sources/base-system/systemd/man/system-or-user-ns-mountfsd-mount-options.xml

Source group: `group-008445-69fc784b4343`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/base-system/systemd/man/sd_session_is_active.xml`
- **Purpose:** Man page for `sd-login` session-introspection APIs (`sd_session_*`) covering activity, identity, seat, type/class, remote info, leader PID, and extra device access.
- **Important symbols/configuration:** `sd_session_is_active`, `sd_session_is_remote`, `sd_session_get_state`, `sd_session_get_uid`, `sd_session_get_username`, `sd_session_get_seat`, `sd_session_get_start_time`, `sd_session_get_service`, `sd_session_get_type`, `sd_session_get_class`, `sd_session_get_desktop`, `sd_session_get_display`, `sd_session_get_tty`, `sd_session_get_vt`, `sd_session_get_remote_host`, `sd_session_get_remote_user`, `sd_session_get_leader`, `sd_session_get_extra_device_access`; `session == NULL` means “current process session”.
- **Dependencies:** `#include <systemd/sd-login.h>`; conditional build `HAVE_PAM`; libc `free(3)` ownership rules; versioned feature growth up to v260.
- **Integration role:** Primary contract for consumers mapping login/session metadata to policy/UI decisions.
- **Risks:** Many getters allocate memory; caller must `free`. State/type/class strings may gain new values, so hardcoded enums are brittle. Nonexistent/unspecified data returns `-ENXIO`/`-ENODATA`.
- **Study notes:** Distinguish boolean-style return semantics (`>0`/`0`) vs getter success semantics (`>=0`), and treat unknown future strings as valid.

### FILE: `sources/base-system/systemd/man/sd_uid_get_state.xml`
- **Purpose:** Man page for user-level login-state APIs (`sd_uid_*`) over sessions/seats/display/login-time.
- **Important symbols/configuration:** `sd_uid_get_state`, `sd_uid_is_on_seat`, `sd_uid_get_sessions`, `sd_uid_get_seats`, `sd_uid_get_display`, `sd_uid_get_login_time`; `require_active` tri-state behavior in `sd_uid_get_sessions/get_seats` (`>0`, `0`, `<0` semantics).
- **Dependencies:** `#include <systemd/sd-login.h>`; conditional `HAVE_PAM`; memory ownership for returned strings/string-arrays.
- **Integration role:** Bridges per-session data into per-UID operational state for account/session management logic.
- **Risks:** Return-value style varies by API (boolean, count, non-negative status). `NULL` array pointer can be intentional “count-only” mode. Undefined Linux UIDs (`0xFFFF`, `0xFFFFFFFF`) explicitly invalid.
- **Study notes:** Treat `NULL` returned array as equivalent to empty; robustly handle new state strings beyond documented set.

### FILE: `sources/base-system/systemd/man/sd_varlink_is_connected.xml`
- **Purpose:** Documents lightweight connection-state queries for Varlink links.
- **Important symbols/configuration:** `sd_varlink_is_connected`, `sd_varlink_is_idle`.
- **Dependencies:** `#include <systemd/sd-varlink.h>`.
- **Integration role:** Used by event loops/clients/servers to gate send/receive scheduling and lifecycle transitions.
- **Risks:** `idle` implies connected-but-no-current-work, not disconnected. Invalid link yields `-EINVAL`.
- **Study notes:** Use as cheap preflight checks before enqueueing calls or deciding reconnect behavior.

### FILE: `sources/base-system/systemd/man/sd_varlink_push_fd.xml`
- **Purpose:** Defines how to enqueue Unix FDs for transmission with the next outbound Varlink message.
- **Important symbols/configuration:** `sd_varlink_push_fd` (ownership transfer on success), `sd_varlink_push_dup_fd` (internal `dup`, caller retains ownership); requires `sd_varlink_set_allow_fd_passing_output()`.
- **Dependencies:** `sd-varlink`; AF_UNIX FD passing support.
- **Integration role:** Enables out-of-band resource transfer over Varlink transport for local IPC workflows.
- **Risks:** Ownership mistakes can cause double-close/use-after-close. Hard cap (253 FDs/message on Linux) can hit `-ENOBUFS`. Not protocol-level portable; transport-dependent.
- **Study notes:** Enable output FD passing explicitly and prefer `push_dup_fd` when ownership clarity matters.

### FILE: `sources/base-system/systemd/man/sd_varlink_send.xml`
- **Purpose:** Documents fire-and-forget Varlink method submission APIs.
- **Important symbols/configuration:** `sd_varlink_send`, `sd_varlink_sendb`, `sd_varlink_sendbo`; JSON-building variants mirror `sd_json_build`/`sd_json_buildo`; asynchronous delivery via `sd_varlink_process`.
- **Dependencies:** `sd-varlink`, `sd-json`, event-loop attachment behavior.
- **Integration role:** For one-way notifications/commands where reply is intentionally ignored.
- **Risks:** No success/failure response payload; misuse for RPC-like operations loses observability. Queue backpressure can yield `-ENOBUFS`; stalled processing if `sd_varlink_process()` not called.
- **Study notes:** Use `sd_varlink_call*` for request/response; reserve `send*` for best-effort signaling.

### FILE: `sources/base-system/systemd/man/sd_varlink_server_new.xml`
- **Purpose:** Constructor and flag reference for `sd_varlink_server`.
- **Important symbols/configuration:** `sd_varlink_server_new(ret, flags)` and flags like `ROOT_ONLY`, `MYSELF_ONLY`, `ACCOUNT_UID`, `INHERIT_USERDATA`, `INPUT_SENSITIVE`, FD passing toggles, strict FD-input mode, `HANDLE_SIGINT/SIGTERM`.
- **Dependencies:** `sd-varlink`; AF_UNIX peer credential checks for UID-restricted modes.
- **Integration role:** Security and behavior baseline for all accepted Varlink connections.
- **Risks:** Flag combinations materially change trust boundaries and IPC transport compatibility (e.g., non-AF_UNIX denied with `ROOT_ONLY`). Misconfigured FD-passing strictness can leave transient acceptance windows.
- **Study notes:** Decide policy flags first (authn, accounting, sensitive input handling), then socket/listen setup.

### FILE: `sources/base-system/systemd/man/sd_varlink_set_description.xml`
- **Purpose:** Logging/diagnostic metadata setter/getter for Varlink connections.
- **Important symbols/configuration:** `sd_varlink_set_description`, `sd_varlink_get_description`.
- **Dependencies:** `sd-varlink`; internal string copy/free semantics.
- **Integration role:** Improves traceability in logs and debugging of multiple concurrent links.
- **Risks:** `get` may return default or `NULL`; callers must handle nullable pointer. `set` can fail on memory allocation.
- **Study notes:** Set stable, contextual descriptions early (peer/service/role) to improve operational diagnostics.

### FILE: `sources/base-system/systemd/man/sd_varlink_set_relative_timeout.xml`
- **Purpose:** Controls per-method-call timeout window on Varlink links.
- **Important symbols/configuration:** `sd_varlink_set_relative_timeout(link, usec)`; default ~45s; `UINT64_MAX` disables timeout; `0` resets default; timeout error surfaces as `io.systemd.TimedOut`.
- **Dependencies:** `sd-varlink`; relevant to long-lived calls like `sd_varlink_observe`.
- **Integration role:** Prevents indefinite waits and tunes behavior for streaming/observe-style calls.
- **Risks:** Disabling timeout can hide hangs; too-short timeout causes false failures under load.
- **Study notes:** Use larger/disabled timeout only for intentionally long-lived observes; keep finite defaults for RPC calls.

### FILE: `sources/base-system/systemd/man/sd_watchdog_enabled.xml`
- **Purpose:** Documents daemon-side detection of systemd watchdog expectations and interval.
- **Important symbols/configuration:** `sd_watchdog_enabled(unset_environment, &usec)`, env vars `$WATCHDOG_USEC`, `$WATCHDOG_PID`, keepalive via `sd_notify("WATCHDOG=1")`, service-side `WatchdogSec=`.
- **Dependencies:** `#include <systemd/sd-daemon.h>`; environment parsing; ties to `sd_event_set_watchdog`.
- **Integration role:** Canonical entrypoint for watchdog-aware services before scheduling periodic notifications.
- **Risks:** Calling with `unset_environment!=0` is one-shot and affects descendants. `usec` valid only when return `>0`.
- **Study notes:** Recommended cadence is roughly half timeout; validate PID-matching behavior when forking.

### FILE: `sources/base-system/systemd/man/send-unit-files-changed.c`
- **Purpose:** Minimal helper function creating and sending `UnitFilesChanged` D-Bus signal on systemd manager bus.
- **Important symbols/configuration:** `send_unit_files_changed(sd_bus *bus)`, `sd_bus_message_new_signal`, `sd_bus_send`; path `/org/freedesktop/systemd1`, interface `org.freedesktop.systemd1.Manager`, member `UnitFilesChanged`; cleanup macro `_cleanup_(sd_bus_message_unrefp)`.
- **Dependencies:** `libsystemd` `sd-bus` API; GCC cleanup attribute.
- **Integration role:** Example/snippet likely used in documentation to demonstrate signaling unit-file changes.
- **Risks:** Assumes valid connected `sd_bus*`; no explicit null checks. Send is async-ish (queueing semantics) and does not confirm peer-side handling.
- **Study notes:** Good reference for correct signal construction and automatic message unref pattern.

### FILE: `sources/base-system/systemd/man/shutdown.xml`
- **Purpose:** CLI manual for `shutdown` command behavior/options/timing semantics.
- **Important symbols/configuration:** Time formats `hh:mm`, `+m`, `now`; options `--halt`, `--poweroff`, `--reboot`, `-h`, `-k`, `--no-wall`, `-c`, `--show`.
- **Dependencies:** Integrates with systemd manager and wall messaging; references `systemctl`, `wall`.
- **Integration role:** Compatibility façade and user-facing frontend to scheduled halt/poweroff/reboot operations.
- **Risks:** `-h` semantics are subtle (depends on selected action). Wall message requires explicit time arg.
- **Study notes:** Default action is poweroff; if no time given, implied `+1`.

### FILE: `sources/base-system/systemd/man/smbios-type-11.xml`
- **Purpose:** Reference for SMBIOS Type 11 vendor strings consumed by systemd components, especially in VMs.
- **Important symbols/configuration:** Supported prefixes include `io.systemd.credential:`, `.credential.binary:`, `io.systemd.stub.kernel-cmdline-extra=`, `io.systemd.boot.kernel-cmdline-extra=`, `io.systemd.boot-entries.extra:`, `io.systemd.boot.loglevel=`, `io.systemd.boot.timeout=`.
- **Dependencies:** SMBIOS firmware data (`/sys/firmware/dmi/entries/11-*/raw`), systemd-boot/stub/credentials subsystems.
- **Integration role:** VMM-to-guest control channel for boot config and credentials without kernel cmdline ownership.
- **Risks:** Security sensitivity for credential injection; provenance is VMM-controlled, not guest-admin-controlled.
- **Study notes:** Version-tagged additions (v252–v260) help map feature availability across systemd releases.

### FILE: `sources/base-system/systemd/man/standard-conf.xml`
- **Purpose:** Reusable documentation fragment for config-file precedence and drop-in mechanics.
- **Important symbols/configuration:** Two sections: `confd` (multi-file precedence) and `main-conf` (single main file + `*.conf.d` drop-ins); recommended numeric prefixes (`10-40` vendor, `60-90` local/transient); disable vendor file via `/etc/... -> /dev/null` symlink.
- **Dependencies:** Included via XInclude by many man pages.
- **Integration role:** Defines consistent override model across systemd config docs.
- **Risks:** `/usr/local` caveat for early boot availability is easy to overlook; wrong file naming can unintentionally override/lose precedence.
- **Study notes:** Lexicographic ordering applies globally across dirs; for list-type options entries aggregate, for scalar options last wins.

### FILE: `sources/base-system/systemd/man/standard-options.xml`
- **Purpose:** Shared option text snippets reused across command man pages.
- **Important symbols/configuration:** Entries for `--help`, `--version`, `--no-pager`, `--no-ask-password`, `--legend`, `--no-legend`, `--cat-config`, `--tldr`, `--json=`, `-j`, `-s/--signal`, image-related options, ESP/boot-path options, `-P`.
- **Dependencies:** XInclude consumers reference IDs like `help-text`, `json`, `no-pager`, etc.
- **Integration role:** Prevents duplication and keeps option semantics synchronized across documentation.
- **Risks:** ID mismatch or changed snippet semantics can ripple across many pages.
- **Study notes:** Useful map of cross-command UX conventions in systemd CLIs.

### FILE: `sources/base-system/systemd/man/standard-specifiers.xml`
- **Purpose:** Shared table body of standard `%` specifiers for expansion in unit/config contexts.
- **Important symbols/configuration:** `%a`, `%A`, `%b`, `%B`, `%H`, `%l`, `%m`, `%M`, `%o`, `%q`, `%T`, `%v`, `%V`, `%w`, `%W`, `%%`; note deprecated undocumented `%c`, `%r`, `%R` comment.
- **Dependencies:** Pulls from runtime identity sources (`os-release`, `machine-info`, machine-id, hostname, env temp dirs).
- **Integration role:** Central authoritative mapping for specifier expansions across docs.
- **Risks:** Empty-string fallbacks for some fields can break assumptions if callers expect non-empty values.
- **Study notes:** Distinguish host identity (`%H/%l/%q`) vs OS image metadata (`%A/%B/%M/%o/%w/%W`).

### FILE: `sources/base-system/systemd/man/storagectl.xml`
- **Purpose:** Manual for `storagectl` and `mount.storage` helper for Varlink-based storage providers.
- **Important symbols/configuration:** Commands `volumes`, `templates`, `providers`; scope options `--system`/`--user`; mount source format `PROVIDER:VOLUME`; fs types `storage` and `storage.FSTYPE`; helper options `storage.create=`, `storage.template=`, `storage.create-size=`.
- **Dependencies:** Varlink interface `io.systemd.StorageProvider`; provider sockets in `/run/systemd/io.systemd.StorageProvider/` or `$XDG_RUNTIME_DIR/...`; provider services `systemd-storage-block@.service`, `systemd-storage-fs@.service`; standard options snippets.
- **Integration role:** User and mount-tool entrypoint for dynamic provider-backed volume discovery/acquisition/mounting.
- **Risks:** Behavior depends on provider capabilities (e.g., templates/create support). Mount helper strips `storage.*` options and forwards others, so option hygiene matters.
- **Study notes:** This is new surface (v261 markers); ties varlink IPC to conventional `mount(8)` workflows.

### FILE: `sources/base-system/systemd/man/supported-controllers.xml`
- **Purpose:** Small reusable fragment listing valid controller names.
- **Important symbols/configuration:** `cpu`, `cpuset`, `io`, `memory`, `pids`, and several `bpf-*` controllers.
- **Dependencies:** Included in other man pages where controller-set grammar is documented.
- **Integration role:** Single source for allowed-value list consistency.
- **Risks:** Staleness if kernel/systemd controller support changes but fragment is not updated.
- **Study notes:** Includes BPF-oriented pseudo-controller names beyond classic cgroup controllers.

### FILE: `sources/base-system/systemd/man/sysctl.d.xml`
- **Purpose:** Canonical docs for `sysctl.d` boot-time kernel parameter configuration.
- **Important symbols/configuration:** Search paths under `/etc`, `/run`, `/usr/local/lib`, `/usr/lib`; key syntax supports `.`/`/` mapping, globs, explicit exclusion lines (`-key`), and soft-fail assignments (`-key=value`); includes `standard-conf` precedence.
- **Dependencies:** `systemd-sysctl.service`, `/proc/sys`, optional udev/module-load interaction for late-available knobs.
- **Integration role:** Defines declarative kernel tuning model integrated with early boot and per-interface replay.
- **Risks:** Misunderstanding glob precedence/exclusions can apply unintended values. Some keys appear only after module load.
- **Study notes:** Distinguish error classes: missing/permission issues are debug-level; other failures can fail service unless assignment is prefixed with `-`.

### FILE: `sources/base-system/systemd/man/sysext.conf.xml`
- **Purpose:** Config-file docs for `systemd-sysext` and `systemd-confext`.
- **Important symbols/configuration:** Main config and drop-in paths for `sysext.conf` and `confext.conf`; sections `[SysExt]`/`[ConfExt]` with `Mutable=` and `ImagePolicy=`; includes `standard-conf` `main-conf`.
- **Dependencies:** Conditional on `ENABLE_SYSEXT`; references `systemd.image-policy` and `systemd-sysext(8)`.
- **Integration role:** Admin policy layer for extension merge behavior and image trust policy.
- **Risks:** Mutable mode choices (`import`, `ephemeral*`) alter persistence/security expectations.
- **Study notes:** Same directive set applies to both sysext and confext domains.

### FILE: `sources/base-system/systemd/man/system-only.xml`
- **Purpose:** Reusable note fragment indicating options valid only in system manager context.
- **Important symbols/configuration:** `singular` and `plural` paragraph variants.
- **Dependencies:** XInclude usage in option docs.
- **Integration role:** Consistent capability-scoping language across man pages.
- **Risks:** Minimal; risk is documentation mismatch if option behavior changes.
- **Study notes:** Check including pages for whether singular/plural ID is referenced correctly.

### FILE: `sources/base-system/systemd/man/system-or-user-ns-mountfsd-mount-options.xml`
- **Purpose:** Reusable note on mount-option restrictions for per-user manager contexts and polkit override example.
- **Important symbols/configuration:** Mentions action ID `io.systemd.mount-file-system.mount-untrusted-image-privately` and `mount_options` lookup pattern.
- **Dependencies:** `polkit`, `systemd-mountfsd` policy gating.
- **Integration role:** Documents security model for privileged mount-option use in user instances.
- **Risks:** Overly broad polkit rules could weaken isolation.
- **Study notes:** Example is narrowly scoped (`root:nosuid`) and should be treated as pattern for least privilege.

### FILE: `sources/base-system/systemd/man/system-or-user-ns-mountfsd.xml`
- **Purpose:** Reusable note describing implicit requirements when enabling certain options in user managers.
- **Important symbols/configuration:** Implicit `PrivateUsers=` enablement; kernel requirement `kernel.unprivileged_userns_clone=`; runtime dependency on `systemd-mountfsd.service`; singular/plural variants.
- **Dependencies:** User namespaces support in kernel, mountfsd service availability.
- **Integration role:** Clarifies hidden side effects/dependencies of options documented elsewhere.
- **Risks:** If user namespaces disabled, option behavior may fail or be unavailable.
- **Study notes:** Useful checklist item for debugging user-instance mount namespace features.

### FILE: `sources/base-system/systemd/man/system-or-user-ns.xml`
- **Purpose:** Reusable scope note for options supported on system services and conditionally in user instances.
- **Important symbols/configuration:** Implicit `PrivateUsers=` in user instances; requires `kernel.unprivileged_userns_clone=`.
- **Dependencies:** Kernel userns setting.
- **Integration role:** Shared constraints language in sandboxing/namespace-related options.
- **Risks:** Admins may misread as universally available in user managers without kernel support.
- **Study notes:** Pair with actual option docs to understand when implicit `PrivateUsers=` alters service behavior.


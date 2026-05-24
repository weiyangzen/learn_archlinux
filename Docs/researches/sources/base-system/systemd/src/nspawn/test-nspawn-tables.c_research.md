# Research: sources/base-system/systemd/src/nspawn/test-nspawn-tables.c

Source group: `group-008753-300bbf68fa9e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/nspawn/nspawn-settings.c`
- **Purpose:** Core settings lifecycle and config parsing helpers for `systemd-nspawn`; builds `Settings`, loads `[Exec]/[Network]/[Files]` config, normalizes related fields, and frees all owned resources.
- **Important symbols/configuration:** `settings_new`, `settings_load`, `settings_free`; network state predicates (`settings_private_network`, `settings_network_veth`, `settings_network_configured`); many `config_parse_*` handlers (capabilities, mount directives, `Boot=`, `ProcessTwo=`, `PrivateUsers=`, `SystemCallFilter=`, `BindUser*`, `RestrictAddressFamilies=`, etc.); enum/string-table glue (`DEFINE_CONFIG_PARSE_ENUM`, `DEFINE_STRING_TABLE_LOOKUP*`).
- **Dependencies:** `conf-parser` + `nspawn_gperf_lookup` dispatch table, mount/network parser helpers (`nspawn-mount.h`, `nspawn-network.h`, `nspawn-expose-ports.h`), capability/user parsing helpers, `sd-bus` for dynamic properties message allocation, seccomp/rlimit/cpuset utilities.
- **Integration role:** Acts as the normalization boundary between textual config and runtime settings consumed by launcher/runtime code; parser functions are registered through config table metadata and mutate a shared `Settings` object.
- **Risks/edge cases:** Many parse failures are logged then ignored (non-fatal), so misconfigurations can degrade silently; `config_parse_capability` ORs into destination (multi-line accumulation); `Boot=`/`ProcessTwo=` conflict handling depends on prior state; `settings_load` post-fixes `userns_mode`/`userns_ownership` coupling.
- **Study notes:** Follow `nspawn_gperf_lookup` definition to map directives to handlers; trace where `SettingsMask` is applied to understand precedence between CLI vs file vs OCI inputs.

## `sources/base-system/systemd/src/nspawn/nspawn-settings.h`
- **Purpose:** Public schema for nspawn settings and parse APIs.
- **Important symbols/configuration:** Enums for startup mode, user namespace modes/ownership, resolv.conf/journal/timezone/console modes; `SettingsMask` bitfield (including per-rlimit bit range); `Settings` struct (exec/files/network + OCI-specific extensions); parser prototypes and string lookup declarations.
- **Dependencies:** Shared utility headers for capabilities, rlimits, seccomp, cpuset, volatile mode, config parser forward declarations, bus types.
- **Integration role:** Contract header used across nspawn components; ensures consistent field layout and option vocabulary for parser, runtime setup, and tests.
- **Risks/edge cases:** Large monolithic struct increases coupling; bit allocation in `SettingsMask` must stay aligned with `_RLIMIT_MAX`; compatibility fields (`UserNamespaceOwnership`, bind-user-shell flags) require careful interpretation.
- **Study notes:** Compare this schema with CLI option parsing code to see which fields can be overridden and how `_SETTINGS_MASK_ALL` is used.

## `sources/base-system/systemd/src/nspawn/nspawn-setuid.c`
- **Purpose:** Privilege drop and identity resolution helpers for container payload user switching.
- **Important symbols/configuration:** `spawn_getent` (fork+exec `getent` with pipe capture), `change_uid_gid_raw` (direct uid/gid/supplementary groups apply), `change_uid_gid` (resolve passwd/initgroups, parse UID/GID/home, create home dirs, then apply creds).
- **Dependencies:** External `getent` command, process forking/pidref utilities, parsing helpers (`parse_uid/gid`, `extract_first_word`), filesystem helpers (`mkdir_parents`, `mkdir_safe`), privilege functions (`fully_set_uid_gid`, `reset_uid_gid`).
- **Integration role:** Bridges user-facing `--user` semantics to concrete kernel credential changes; also provisions user home directory path before exec.
- **Risks/edge cases:** Runtime dependence on `getent` output format and availability; parsing assumes colon-separated passwd layout; home directory creation side effects happen before final UID/GID switch; `root`/`0` path resets to full root creds.
- **Study notes:** Check call sites for when `ret_home` is consumed and whether home creation is always desired (OCI/non-OCI paths may differ).

## `sources/base-system/systemd/src/nspawn/nspawn-setuid.h`
- **Purpose:** Interface for UID/GID transition helpers.
- **Important symbols/configuration:** `change_uid_gid_raw(...)`, `change_uid_gid(...)`.
- **Dependencies:** `shared-forward.h` for core type forwards.
- **Integration role:** Minimal API boundary used by nspawn execution path to perform privilege changes.
- **Risks/edge cases:** No policy here; correctness relies on caller-provided IDs/group arrays and `chown_stdio` intent.
- **Study notes:** Track all call sites to verify whether callers pass supplementary groups consistently.

## `sources/base-system/systemd/src/nspawn/nspawn-stub-pid1.c`
- **Purpose:** Implements lightweight init (`PID 1`) stub used when payload should run as child (`START_PID2`-style behavior), with zombie reaping and reboot/poweroff signal handling.
- **Important symbols/configuration:** `stub_pid1(sd_id128_t uuid)` main loop; `reset_environ` via `prctl(PR_SET_MM_ENV_START/END)` to expose only container-specific env; signal mask setup (`SIGCHLD`, `SIGINT`, `SIGRTMIN+{3,4,5,6,13,14,15,16}`), timeout-driven termination escalation path.
- **Dependencies:** Process/signal utilities (`kill_and_sigcont`, handler reset), timing helpers, reboot syscalls, logging, fd cleanup.
- **Integration role:** Runtime shim that supervises one payload child, forwards shutdown intents, propagates child exit status, and performs final reboot/poweroff actions when requested.
- **Risks/edge cases:** Uses privileged `prctl(PR_SET_MM_*)` operations that may fail; signal mapping is explicit and narrow (other signals ignored); timeout handling returns `EXIT_EXCEPTION` for non-clean exits/timeouts; poweroff/reboot syscalls may fail and degrade to exit.
- **Study notes:** Cross-reference start-mode selection logic in settings/launcher to see exact entry conditions for stub PID1 path.

## `sources/base-system/systemd/src/nspawn/nspawn-stub-pid1.h`
- **Purpose:** Public declaration for PID1 stub entrypoint.
- **Important symbols/configuration:** `int stub_pid1(sd_id128_t uuid);`
- **Dependencies:** `sd-id128.h`, shared forward declarations.
- **Integration role:** Header bridge for launcher code invoking stub-init behavior.
- **Risks/edge cases:** API is intentionally tiny; behavior complexity is entirely in `.c`.
- **Study notes:** Confirm which module invokes this function and under what namespace/signal setup preconditions.

## `sources/base-system/systemd/src/nspawn/nspawn.h`
- **Purpose:** Declares user-namespace-aware ownership/path helpers and runtime host-dir setup helper.
- **Important symbols/configuration:** `userns_chown_at`, `userns_lchown`, `userns_mkdir`, `make_run_host`.
- **Dependencies:** shared forward types only in header; implementation resides elsewhere.
- **Integration role:** Utility API used by nspawn code paths that need uid/gid adjustments under user namespace mappings.
- **Risks/edge cases:** Semantics depend on mapping mode and underlying fs permissions; this header alone does not expose error-handling policy.
- **Study notes:** Read corresponding implementation file to understand how ownership mapping modes (`CHOWN/MAP/FOREIGN`) are applied.

## `sources/base-system/systemd/src/nspawn/test-nspawn-tables.c`
- **Purpose:** Table/enum conversion test for nspawn setting string mappings.
- **Important symbols/configuration:** `test_table(ResolvConfMode, resolv_conf_mode, RESOLV_CONF_MODE)` and `test_table(TimezoneMode, timezone_mode, TIMEZONE_MODE)`.
- **Dependencies:** `test-tables.h`, `tests.h`, `nspawn-settings.h`.
- **Integration role:** Guards enum↔string lookup tables used by parser/formatter paths.
- **Risks/edge cases:** Coverage is narrow (only resolv-conf and timezone tables here); other lookup tables in `nspawn-settings.c` are not validated by this test file.
- **Study notes:** Extend tests to include `console_mode` and `user_namespace_ownership` tables for symmetry with declared lookups.


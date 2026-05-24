# Research: sources/base-system/systemd/src/rpm/systemd-update-helper.in

Source group: `group-008799-6b342fbe4acf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/src/rpm/macros.systemd.in`
- **Purpose:** Defines RPM macros for packages shipping systemd units/config files, centralizing scriptlet behavior (install/remove/reload/restart markers, tmpfiles/sysusers helpers, path macros).
- **Important symbols/configuration:** Path macros (`%_unitdir`, `%_tmpfilesdir`, etc.); dependency helpers (`%systemd_requires`, `%systemd_ordering`); guard macros for required args (`%__systemd_someargs_0`, `%__systemd_twoargs_2`); scriptlet macros keyed on RPM `$1` phase semantics; `{{SYSTEMD_UPDATE_HELPER_PATH}}` as control-plane executable.
- **Dependencies:** RPM macro engine and scriptlet phases; `systemctl`, `systemd-sysusers`, `systemd-tmpfiles`, `systemd-sysctl`, `systemd-binfmt`; generated template variables from build system.
- **Integration role:** Primary interface used by downstream spec files; routes most lifecycle actions to `systemd-update-helper` and standardizes package behavior across system/user units.
- **Risks:** Silent failure style (`|| :`) can mask operational issues; wrong `$1` assumptions in spec usage can cause skipped/extra actions; deprecated macros still present may prolong legacy usage; helper path misconfiguration breaks most macro actions.
- **Study notes:** Map each macro to exact RPM scriptlet contexts (`%post`, `%preun`, `%postun`, `%posttrans`); track difference between “mark-*” vs immediate reload/restart; note two-argument inline-replace pattern in `%sysusers_create_package` and `%tmpfiles_create_package`.

## `sources/base-system/systemd/src/rpm/meson.build`
- **Purpose:** Generates RPM support artifacts from `.in` templates via Jinja2 and conditionally installs selected outputs.
- **Important symbols/configuration:** `in_files` tuple list (`file`, `install?`, optional `install_dir`); conditional install gate `rpmmacrosdir != 'no'`; `custom_target(...)` per template.
- **Dependencies:** Meson build system; `jinja2_cmdline`; configured dirs (`rpmmacrosdir`, `libexecdir`).
- **Integration role:** Build-time producer of `macros.systemd`, `systemd-update-helper`, and trigger example files; ensures token substitution is consistent with configured install paths.
- **Risks:** If `rpmmacrosdir` is disabled, key artifacts are not installed; template/render errors propagate into packaging behavior; trigger files intentionally not installed, so packaging must manually include them where needed.
- **Study notes:** Verify which outputs are runtime-critical (`systemd-update-helper`) versus documentation/examples (`triggers.*`); understand why helper installs to `libexecdir` while install decision is tied to macro packaging toggle.

## `sources/base-system/systemd/src/rpm/systemd-update-helper.in`
- **Purpose:** Runtime helper script invoked by macros/triggers to apply/preset/disable units, mark units for restart/reload, and execute deferred reload/restart flows.
- **Important symbols/configuration:** Command dispatcher on first arg; `set -eu -o pipefail`; debug via `SYSTEMD_LOG_LEVEL=debug`; user-manager timeout token `{{UPDATE_HELPER_USER_TIMEOUT_SEC}}`; marker operations (`Markers=+needs-restart|needs-reload`); `enqueue-marked`.
- **Dependencies:** `bash`, `systemctl`, running systemd (`/run/systemd/system` checks), `sed` regex extraction of user IDs from `user@*.service`.
- **Integration role:** Operational backend for nearly all RPM systemd macros/triggers; decouples spec macros from direct `systemctl` logic and supports system/user manager variants.
- **Risks:** Backgrounded per-user/per-unit loops can scale poorly on multi-user systems; parsing `systemctl list-units` output is format-sensitive; broad `wait` without per-job error handling plus script strict mode can create failure coupling; no-op behavior when `systemctl` absent may hide missing runtime dependencies in minimal images.
- **Study notes:** Distinguish “mark” phase from “execute” phase (`system-restart`/`user-restart`); review semantics of `--global` user preset/disable vs per-user `-M user@`; confirm timeout choice impact on upgrade latency.

## `sources/base-system/systemd/src/rpm/triggers.systemd.in`
- **Purpose:** Lua-based RPM transfiletrigger example set for systemd-related file paths, orchestrating reload/restart and ancillary updates on file install/remove.
- **Important symbols/configuration:** Trigger priorities (`-P` values) control ordering; `rpm.execute(...)` assertions; path scopes like `{{SYSTEM_DATA_UNIT_DIR}}`, `{{USER_DATA_UNIT_DIR}}`, `{{SYSUSERS_DIR}}`, `{{TMPFILES_DIR}}`; helper verbs (`system-reload-restart`, `mark-reload-system-units`, etc.).
- **Dependencies:** RPM Lua trigger support; `systemd-update-helper`; `systemd-sysusers`, `systemd-hwdb`, `journalctl`, `systemd-binfmt`, `systemd-sysctl`; runtime check `posix.access("/run/systemd/system")` where needed.
- **Integration role:** Demonstrates transaction-level automation that complements per-package scriptlets, especially for batched updates and ordering-sensitive reload/restart behavior.
- **Risks:** This file is an example, not auto-installed; mismatch between copied spec content and helper capabilities can break upgrades; priority mistakes can reorder sysusers/tmpfiles/systemd reload logic; `assert(...)` causes hard failures if invoked command fails.
- **Study notes:** Compare priority ladder to desired lifecycle: mark first, daemon-reload, then restart; verify duplicated `%transfiletriggerpostun` path sections are intentionally split by function and priority.

## `sources/base-system/systemd/src/rpm/triggers.systemd.sh.in`
- **Purpose:** Shell-script variant of trigger examples for spec inclusion, functionally similar to Lua version with shell syntax and tolerant error handling.
- **Important symbols/configuration:** Same transfiletrigger priorities and watched paths; helper invocations with `|| :`; explicit runtime checks (`test -d /run/systemd/system`) before systemd-dependent actions.
- **Dependencies:** RPM shell trigger support; same executables as Lua variant; `systemd-update-helper`.
- **Integration role:** Alternative integration path for packagers preferring shell triggers over Lua while preserving transaction orchestration intent.
- **Risks:** Heavy use of `|| :` can hide trigger failures; subtle divergence from Lua variant priorities (`user-reload` postun uses `1000099` vs `1000100`) may change ordering behavior; comments mention possible benign `systemd-binfmt` failures, implying noisy/non-deterministic environments.
- **Study notes:** Diff this against Lua variant to identify behavioral drift; treat as reference snippet requiring careful adaptation into actual spec files rather than drop-in guaranteed policy.


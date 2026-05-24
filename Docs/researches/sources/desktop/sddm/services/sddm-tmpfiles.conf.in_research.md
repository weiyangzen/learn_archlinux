# Research: sources/desktop/sddm/services/sddm-tmpfiles.conf.in

Source group: `group-017533-3aad0cc5e50f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/sddm/services/CMakeLists.txt`

**Purpose**
- Installs system service-related artifacts for SDDM, gated by which systemd components are available at build/configure time.

**Important symbols / configuration**
- `SYSTEMD_FOUND`: enables generation/install of:
  - `sddm.service` into `${SYSTEMD_SYSTEM_UNIT_DIR}`
  - `sddm-sysuser.conf` (renamed to `sddm.conf`) into `${SYSTEMD_SYSUSERS_DIR}`
- `SYSTEMD_TMPFILES_DIR` (checked via `DEFINED`): independently enables generation/install of:
  - `sddm-tmpfiles.conf` (renamed to `sddm.conf`) into `${SYSTEMD_TMPFILES_DIR}`
- `configure_file(...)`: resolves `.in` templates using configured CMake variables.

**Dependencies**
- CMake config variables from higher-level build logic (`SYSTEMD_*`, template substitutions like `STATE_DIR`, `RUNTIME_DIR`, `SDDM_INITIAL_VT`, install bindir).
- systemd directory conventions (unit dir, sysusers dir, tmpfiles dir).

**Integration role**
- Bridges SDDM runtime requirements into distro/system integration:
  - service startup management (`.service`)
  - system user provisioning (`sysusers`)
  - runtime/state directory and temp-file policy (`tmpfiles`)

**Risks**
- Partial systemd environments: tmpfiles may install without full systemd support (intentional), but packagers must verify target supports consumed directives.
- Misconfigured install dirs can place files where system tools won’t read them.
- Rename-to-`sddm.conf` conventions can conflict if packaging expects original filenames.

**Study notes**
- `SYSTEMD_TMPFILES_DIR` is intentionally decoupled from `SYSTEMD_FOUND`; this is a portability/packaging design choice.
- Verify where `STATE_DIR`/`RUNTIME_DIR` are defined upstream to understand final paths.

---

## `sources/desktop/sddm/services/sddm-sysuser.conf.in`

**Purpose**
- Declares creation of dedicated `sddm` system user via `systemd-sysusers`.

**Important symbols / configuration**
- `u sddm - "SDDM Greeter Account" ${STATE_DIR} -`
  - type `u`: user entry
  - username `sddm`
  - home directory `${STATE_DIR}`
  - no login shell (`-`)

**Dependencies**
- `systemd-sysusers` processing at install/boot/provisioning time.
- Template variable `STATE_DIR` from CMake configuration.

**Integration role**
- Ensures greeter/session manager account exists consistently without manual useradd logic.

**Risks**
- If `STATE_DIR` is wrong or inaccessible, SDDM account home/state behavior may break.
- Environments not using sysusers need alternate user provisioning.

**Study notes**
- Home directory doubles as SDDM state location; ownership/permissions must match tmpfiles rules.

---

## `sources/desktop/sddm/services/sddm-tmpfiles.conf.in`

**Purpose**
- Defines tmpfiles policy for SDDM state/runtime dirs and auth-file lifecycle in `/tmp`.

**Important symbols / configuration**
- Directory creation:
  - `d ${STATE_DIR} 0750 sddm sddm`
  - `d ${RUNTIME_DIR} 0711 root root`
- Boot-time cleanup:
  - `r! /tmp/sddm-auth*`
  - `r! /tmp/xauth_*`
- Cleanup exemption tags:
  - `X /tmp/sddm-auth*`
  - `X /tmp/xauth_*`
- Comments explain the `r!` + `X` combination: remove stale files at boot, but protect active files from periodic `/tmp` cleanup.

**Dependencies**
- `systemd-tmpfiles` semantics.
- `${STATE_DIR}` and `${RUNTIME_DIR}` substitutions.

**Integration role**
- Prevents auth-file loss during runtime while still cleaning stale leftovers at boot.
- Establishes required directories/permissions for greeter and Xorg auth handoff.

**Risks**
- Pattern breadth in `/tmp` could interact with unexpected similarly named files.
- Incorrect mode/ownership can cause security issues or login failures.
- Non-systemd tmpfiles implementations may differ in directive behavior.

**Study notes**
- The `X` directives are a key reliability safeguard for long-lived sessions against generic `/tmp` janitors.

---

## `sources/desktop/sddm/services/sddm.service.in`

**Purpose**
- systemd unit template for launching and supervising SDDM as the display manager.

**Important symbols / configuration**
- `Conflicts=` and `After=` with `getty@tty${SDDM_INITIAL_VT}.service` / `kmsconvt@...`: coordinates VT ownership.
- `After=... systemd-logind.service ... plymouth-quit.service`: startup ordering for login/session and splash handoff.
- `PartOf=graphical.target`: lifecycle tied to graphical target.
- Restart limiting:
  - `StartLimitIntervalSec=30`
  - `StartLimitBurst=2`
- Service behavior:
  - `ExecStart=@CMAKE_INSTALL_FULL_BINDIR@/sddm`
  - `Restart=always`
- Install alias: `display-manager.service` (standard DM hook).

**Dependencies**
- systemd unit manager.
- CMake substitution of `@CMAKE_INSTALL_FULL_BINDIR@` and `${SDDM_INITIAL_VT}`.

**Integration role**
- Registers SDDM as the canonical system display manager and enforces restart/scheduling behavior on boot and failure.

**Risks**
- Aggressive `Restart=always` plus strict start-limit can lead to rapid failure loops then suppression.
- VT conflict/order misconfiguration can blank screen or race with getty.
- If binary install path substitution is wrong, service fails immediately.

**Study notes**
- `Alias=display-manager.service` is the key distro-level integration point for selecting active DM.
- VT-targeted conflict design suggests explicit control over initial graphical tty handoff.


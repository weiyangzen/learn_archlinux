# Research: sources/base-system/systemd/man/org.freedesktop.sysupdate1.xml

Source group: `group-008438-320bb21e9d86`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/base-system/systemd/man/org.freedesktop.portable1.xml`
- **Purpose:** D-Bus API spec for `systemd-portabled` to manage portable service images (discover, attach/detach/reattach, inspect metadata, quotas, read-only state).
- **Important symbols/config:** `org.freedesktop.portable1.Manager` and `...Image`; state strings (`detached`, `attached`, `enabled`, `running`, `*-runtime`); copy modes (`copy`, `symlink`, `mixed`, empty/auto-like behavior); flags `SD_SYSTEMD_PORTABLE_RUNTIME`, `...FORCE_ATTACH`, `...FORCE_EXTENSION`.
- **Dependencies:** `systemd-portabled.service`, `portablectl`, `os-release(5)`, `systemd.exec(5)` (`MountImages=`), `systemd-sysext(8)`.
- **Integration role:** Backend contract used by higher-level tools for portable image lifecycle and extension overlays; Manager methods optimize round-trips vs per-Image methods.
- **Risks:** `FORCE_*` flags bypass safety checks; attach/detach is I/O heavy and synchronous; extension detach requires exact same extension set/order; image/unit name conflicts can block attach.
- **Study notes:** Clear version history markers (v251/v254 additions); Image object methods intentionally mirror Manager operations for object-path based workflows.

### `sources/base-system/systemd/man/org.freedesktop.resolve1.xml`
- **Purpose:** Full D-Bus API for `systemd-resolved` covering name/address/RR/service resolution and per-link/global resolver configuration.
- **Important symbols/config:** `ResolveHostname/Address/Record/Service`; config mutators `SetLink*`; rich 64-bit resolver flags (`SD_RESOLVED_*`) for protocol filtering, source restrictions, security/origin output bits.
- **Dependencies:** `systemd-resolved.service`, `resolved.conf(5)`, `systemd-networkd(8)`, DNS standards (RFC 1035), DNSSEC/LLMNR/mDNS behavior.
- **Integration role:** Primary IPC contract for network managers and resolver clients; Link object mirrors Manager’s per-interface methods to avoid extra `GetLink()` call when desired.
- **Risks:** RR payload is untrusted network binary and must be validated by consumers; `allow-downgrade` DNSSEC mode weakens guarantees; protocol flags are filters, not hard force; many explicit D-Bus error surfaces.
- **Study notes:** Good API for observing resolver provenance via output flags (`AUTHENTICATED`, `FROM_CACHE`, `FROM_NETWORK`, etc.); `GetDelegate()/ListDelegates()` appears as newer capability (v258).

### `sources/base-system/systemd/man/org.freedesktop.sysupdate1.xml`
- **Purpose:** D-Bus API for `systemd-sysupdated` enabling update operations for targets (host/sysext/confext/etc.) with job tracking.
- **Important symbols/config:** Manager (`ListTargets`, `ListJobs`, `ListAppStream`, `JobRemoved`); Target methods (`List`, `Describe`, `CheckNew`, `Acquire`, `Install`, `Vacuum`, feature APIs); Job object (`Cancel`, `Progress`); `SD_SYSUPDATE_OFFLINE`.
- **Dependencies:** `systemd-sysupdated.service`, `systemd-sysupdate(8)`, polkit actions (`...check`, `...update`, `...vacuum`, `...manage-features`), AppStream metadata.
- **Integration role:** Frontend contract for unprivileged update UX with async jobs and policy-gated privileged actions.
- **Risks:** API explicitly marked unstable/breaking; `Acquire`/`Install` async semantics require robust signal/job handling; security model differs by method and whether version is pinned.
- **Study notes:** Feature toggling (`SetFeatureEnabled`) only edits config drop-ins and requires subsequent update workflow to apply.

### `sources/base-system/systemd/man/org.freedesktop.timedate1.xml`
- **Purpose:** D-Bus control plane for time/date/timezone/RTC/NTP state via `systemd-timedated`.
- **Important symbols/config:** Methods `SetTime`, `SetTimezone`, `SetLocalRTC`, `SetNTP`, `ListTimezones`; properties `Timezone`, `LocalRTC`, `CanNTP`, `NTP`, `NTPSynchronized`, `TimeUSec`, `RTCTimeUSec`; per-method polkit actions.
- **Dependencies:** `systemd-timedated.service`, `systemd-timesyncd`, kernel time sync status (`adjtimex`), timezone database.
- **Integration role:** Canonical admin API used by `timedatectl` and GUI settings tools.
- **Risks:** `SetLocalRTC` can cause DST/clock drift pitfalls; `interactive` auth behavior affects automation; service does not emit general wall-clock change events.
- **Study notes:** Distinguish “NTP enabled” vs “kernel synchronized”; clients needing clock-change notifications should use timerfd semantics, not this API.

### `sources/base-system/systemd/man/org.freedesktop.timesync1.xml`
- **Purpose:** D-Bus introspection/man page for `systemd-timesyncd` manager state and runtime NTP server override.
- **Important symbols/config:** Method `SetRuntimeNTPServers`; properties for effective server lists and active server/interval/message/frequency telemetry.
- **Dependencies:** `systemd-timesyncd.service`, sd-bus properties contract.
- **Integration role:** Read/write runtime NTP configuration and synchronization telemetry for time-sync clients/admin tools.
- **Risks:** Documentation is mostly autogenerated with many “not documented” markers; field tuple formats (e.g., `NTPMessage`) require code-level confirmation before strict parsing.
- **Study notes:** Treat this man page as schema-first reference; verify semantics in source/tests for production consumers.

### `sources/base-system/systemd/man/os-release.xml`
- **Purpose:** Normative format/spec for OS identity files (`os-release`, `initrd-release`, `extension-release`).
- **Important symbols/config:** Precedence `/etc/os-release` over `/usr/lib/os-release`; strict key/value syntax; large field taxonomy (identity, versioning, URLs, release type, extension compatibility fields like `SYSEXT_LEVEL`, `PORTABLE_SCOPE`, etc.).
- **Dependencies:** Consumers across systemd tooling, extension/portable image compatibility checks, initrd/host/container contexts.
- **Integration role:** Shared metadata substrate used by UX, scripts, update logic, image matching, and portability checks.
- **Risks:** Parsers must ignore unknown keys and handle missing optional fields; repeated keys are invalid but readers should prefer last entry; compatibility checks for extensions are easy to mis-implement.
- **Study notes:** Critical for matching extension images to host (`ID`/`ID_LIKE` + `SYSEXT_LEVEL` or `VERSION_ID`); avoid localization assumptions.

### `sources/base-system/systemd/man/pam_systemd.xml`
- **Purpose:** PAM `session` module spec for logind session registration, runtime dir lifecycle, user manager startup, and session-scoped resource handling.
- **Important symbols/config:** Options `class=`, `type=`, `desktop=`, `area=`, capability defaults, `debug`; extensive session class matrix (`user`, `user-light`, `background`, `none`, etc.); environment exports (`XDG_*`, runtime dir, shell prompt vars).
- **Dependencies:** `systemd-logind.service`, `user@.service`, PAM stack order, optional `pam_loginuid`, JSON user records.
- **Integration role:** Core bridge from authentication stack into systemd session/cgroup model.
- **Risks:** Misordered PAM stack breaks session/audit semantics; choosing `none` disables logind tracking; “light” classes skip user manager and can break user services.
- **Study notes:** Session limits are passed via PAM data keys mapping to unit resource directives (`MemoryMax`, `TasksMax`, etc.), useful for policy modules.

### `sources/base-system/systemd/man/pam_systemd_home.xml`
- **Purpose:** PAM module for `systemd-homed` users: auth/account/session/password, auto mount/unmount of home, and password/encryption-key coupling.
- **Important symbols/config:** Option `suspend=` and env `SYSTEMD_HOME_SUSPEND`; “home area” feature via `%` suffix and `~/Areas/*`.
- **Dependencies:** `systemd-homed.service`, PAM stack integration with `pam_systemd`, JSON user records.
- **Integration role:** Makes homed-managed users first-class in standard PAM flows and lifecycle management.
- **Risks:** Suspend-lock behavior depends on re-auth capable session manager; mixed session types can keep home unsuspended; area syntax unsupported in some login paths (notably ssh username handling).
- **Study notes:** Module implements all four PAM types; area selection precedence is login input > PAM/default record.

### `sources/base-system/systemd/man/pam_systemd_loadkey.xml`
- **Purpose:** PAM auth helper that loads last password from root user keyring entry into PAM authtok.
- **Important symbols/config:** Option `keyname=` (`cryptsetup`, `fido2-pin`, `luks2-pin`, `tpm2-pin`), `debug`.
- **Dependencies:** Prior `systemd-ask-password --keyname=...`/`systemd-cryptsetup@.service`, PAM consumers like GNOME Keyring/KWallet, service `KeyringMode=inherit` in DM unit.
- **Integration role:** Enables single-password boot/login unlock chains (disk unlock credential reused for desktop keyring unlock).
- **Risks:** Exposes sensitive credential path through keyring/PAM stack; requires strict service isolation and correct keyring inheritance.
- **Study notes:** Intended for autologin workflows; defaults to `cryptsetup` key name.

### `sources/base-system/systemd/man/path-documents.c`
- **Purpose:** Minimal C example for `sd_path_lookup()` usage (`SD_PATH_USER_DOCUMENTS`).
- **Important symbols/config:** `sd_path_lookup(SD_PATH_USER_DOCUMENTS, NULL, &t)`, `free(t)`, return-code check.
- **Dependencies:** `libsystemd` (`systemd/sd-path.h`), libc.
- **Integration role:** Documentation sample demonstrating path discovery API contract and memory ownership.
- **Risks:** No error detail/logging beyond exit code; assumes successful path resolution environment.
- **Study notes:** Good template for ownership pattern: API allocates output string, caller frees.

### `sources/base-system/systemd/man/portablectl.xml`
- **Purpose:** CLI man page for portable service lifecycle operations over `systemd-portabled`.
- **Important symbols/config:** Commands `list/attach/detach/reattach/inspect/is-attached/read-only/remove/set-limit`; options `--profile`, `--copy`, `--runtime`, `--extension`, `--force`, `--now`, `--enable`, `--clean`.
- **Dependencies:** `org.freedesktop.portable1`, `os-release`, `systemd.exec`, `systemd-sysext/confext`, image policy machinery.
- **Integration role:** Human/operator-facing frontend to portable image API and unit materialization into `system.attached` paths.
- **Risks:** Extension attach/detach requires identical ordered extension list; `--force` bypasses safety checks; unit-prefix auto-derivation can surprise if naming conventions are inconsistent.
- **Study notes:** Command semantics map closely to portable1 D-Bus methods; includes important profile model (`default`, `nonetwork`, `strict`, `trusted`).

### `sources/base-system/systemd/man/poweroff.xml`
- **Purpose:** Compatibility man page for `poweroff`, `reboot`, `halt` wrappers under systemd.
- **Important symbols/config:** Mode-forcing flags (`--halt`, `--poweroff`, `--reboot`), dangerous bypass (`-f`), logging/sync controls (`-w`, `-d`, `-n`, `--no-wall`).
- **Dependencies:** systemd init/systemctl behavior, wtmp/wall tooling.
- **Integration role:** SysV-compatible command surface mapped to modern systemd shutdown actions.
- **Risks:** `--force` may skip clean unmount/sync, increasing corruption risk; `halt` semantics differ from historical SysV assumptions.
- **Study notes:** For richer semantics and consistent control, `systemctl poweroff|reboot|halt` is the modern canonical path.

### `sources/base-system/systemd/man/print-unit-path-call-method.c`
- **Purpose:** sd-bus example using one-shot `sd_bus_call_method()` to query systemd manager `GetUnitByPID`.
- **Important symbols/config:** Constants for destination/path/interface/member; cleanup attributes for bus/error/message; signature `"u"` input and `"o"` output.
- **Dependencies:** `libsystemd` (`sd-bus`), system bus access, `org.freedesktop.systemd1`.
- **Integration role:** Demonstrates concise synchronous RPC pattern equivalent to `busctl call`.
- **Risks:** Error helper uses `strerror(-error)` (needs proper include/errno contract awareness); no timeout customization (`default` behavior).
- **Study notes:** Good minimal pattern when message construction flexibility is not needed.

### `sources/base-system/systemd/man/print-unit-path.c`
- **Purpose:** sd-bus example using explicit message lifecycle (`new_method_call` + `append` + `call`).
- **Important symbols/config:** Same D-Bus target/method as previous sample; explicit request message object `m`; reply read as object path.
- **Dependencies:** `libsystemd` sd-bus and systemd manager API.
- **Integration role:** Teaches lower-level request construction path, useful when composing complex signatures incrementally.
- **Risks:** Same error-string caveat and synchronous call blocking characteristics.
- **Study notes:** Compare with `...call-method.c` to understand tradeoff between brevity and message-building control.

### `sources/base-system/systemd/man/pstore.conf.xml`
- **Purpose:** Config reference for `systemd-pstore` archiving behavior of kernel pstore crash logs.
- **Important symbols/config:** `[PStore]` options `Storage=` (`none|external|journal`) and `Unlink=`; config layering via main file + `*.d` drop-ins.
- **Dependencies:** `systemd-pstore.service`, kernel `pstore` filesystem ABI, journal and `/var/lib/systemd/pstore/`.
- **Integration role:** Controls persistence/retention pipeline for post-crash diagnostics during boot/service startup.
- **Risks:** `Storage=none` loses archival visibility; `Unlink=false` can fill limited pstore and block future crash records; `journal`-only may affect long-term retention strategy.
- **Study notes:** `systemd-analyze cat-config systemd/pstore.conf` is the practical way to inspect merged effective config.


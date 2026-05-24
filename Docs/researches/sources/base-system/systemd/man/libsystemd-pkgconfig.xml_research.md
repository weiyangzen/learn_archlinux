# Research: sources/base-system/systemd/man/libsystemd-pkgconfig.xml

Source group: `group-008435-2e441a012d50`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/base-system/systemd/man/journalctl.xml`

- **Purpose:** Man page spec for `journalctl(1)`, defining journal query/filter/output/admin behavior for users and tooling.
- **Important symbols/config:** Rich option surface: source selection (`--system`, `--user`, `--file`, `--directory`, `--namespace`, `--root`, `--image`), filtering (`FIELD=VALUE`, `+` OR terms, `--boot`, `--unit`, `--invocation`, `--grep`, `--priority`), output modes (`short*`, `json*`, `export`, `cat`), maintenance commands (`--vacuum-*`, `--rotate`, `--verify`, `--sync`, `--flush`).
- **Dependencies:** Strong cross-links to `systemd-journald.service(8)`, `systemd.journal-fields(7)`, `journald.conf(5)`, `systemd.time(7)`, `systemd-journal-remote(8)` and shared `standard-options.xml`/`version-info.xml` includes.
- **Integration role:** Canonical user-facing contract for journal read/maintenance semantics; other man pages (e.g., `loginctl`) rely on its output mode semantics.
- **Risks:** Complex option interactions (`--lines` + `--grep` implying reverse; boot/device-path filtering side effects; destructive vacuuming) can be misunderstood by users and wrappers.
- **Study notes:** Pay attention to match logic (AND/OR rules), boot/invocation indexing semantics, and output-format guarantees for machine parsing.

## FILE: `sources/base-system/systemd/man/journald.conf.xml`

- **Purpose:** Man page for `journald.conf(5)` and drop-ins controlling journal storage, retention, forwarding, and limits.
- **Important symbols/config:** Core knobs include `Storage=`, `SplitMode=`, `RateLimitIntervalSec=`/`RateLimitBurst=`, `System*`/`Runtime*` size+file limits, `MaxRetentionSec=`, forwarding (`ForwardTo*`), filtering (`MaxLevel*`), `ReadKMsg=`, `Audit=`, `LineMax=`.
- **Dependencies:** Tied to `systemd-journald.service(8)`, `systemd.exec(5)` overrides (`LogRateLimit*`, `LogNamespace=`), kernel cmdline override keys, and `journalctl --flush/--setup-keys`.
- **Integration role:** Defines journald runtime behavior that directly affects what `journalctl` can read (e.g., persistence, per-user logs).
- **Risks:** Misconfiguration can drop logs (`Storage=none`, aggressive rate limits), block logging path performance (sync forwarding), or cause retention surprises (active files not vacuumed immediately).
- **Study notes:** Namespace-specific defaults differ from default namespace; forwarding is synchronous and operationally significant.

## FILE: `sources/base-system/systemd/man/kernel-command-line.xml`

- **Purpose:** Central index for systemd-relevant kernel cmdline parameters across manager, generators, storage, crypto, locale, TPM, watchdog, etc.
- **Important symbols/config:** Grouped `systemd.*`, `rd.*`, legacy compatibility switches, journald forwarding cmdline keys, locale overrides, root/verity/cryptsetup/fstab/gpt-auto controls.
- **Dependencies:** Delegates semantics to many units/generators (`systemd-fstab-generator`, `systemd-cryptsetup-generator`, `systemd-gpt-auto-generator`, `systemd-debug-generator`, etc.).
- **Integration role:** Top-level documentation map connecting boot-time parameters to subsystem-specific man pages.
- **Risks:** Parameter scope confusion (`rd.*` initrd vs host), security-sensitive options (e.g., `systemd.random_seed=` exposure), and deprecations (cgroup legacy switches).
- **Study notes:** Treat this as an index; authoritative behavior is in target man pages/services.

## FILE: `sources/base-system/systemd/man/kernel-install.xml`

- **Purpose:** Man page for `kernel-install(8)` plugin-based kernel/initrd/UKI install-remove workflow on `$BOOT`.
- **Important symbols/config:** Commands `add`, `add-all`, `remove`, `inspect`, `list`; plugin protocol and order; layout control (`bls`, `uki`, `auto`, `other`); entry identity via `--entry-token`; env contracts (`$KERNEL_INSTALL_*`).
- **Dependencies:** Default plugins (`50-depmod.install`, `90-loaderentry.install`, `90-uki-copy.install`), Boot Loader Spec Type #1/#2, config files under `/etc/kernel/*`, and `os-release`/`machine-id`.
- **Integration role:** Bridge between packaged kernels and bootloader-consumable entries/artifacts.
- **Risks:** Wrong entry-token/layout causes collisions or unbootable entries; plugin override/disable precedence can silently alter behavior; root/image mode + symlink resolution caveat for `KERNEL_INSTALL_CONF_ROOT`.
- **Study notes:** `inspect --json` is key for debugging computed paths/env before destructive changes.

## FILE: `sources/base-system/systemd/man/libsystemd-pkgconfig.xml`

- **Purpose:** Reusable note snippet stating APIs are provided by shared `libsystemd` and consumed via `pkg-config`.
- **Important symbols/config:** `pkg-config` package name `libsystemd`.
- **Dependencies:** Included by broader API man pages (e.g., `libsystemd.xml`); references thread/env guidance via `threads-aware.xml`.
- **Integration role:** Centralized build/link instruction fragment to avoid duplication across docs.
- **Risks:** Minimal; mostly doc consistency dependency.
- **Study notes:** Useful marker for compilation/linking requirements in API docs.

## FILE: `sources/base-system/systemd/man/libsystemd.xml`

- **Purpose:** Top-level `libsystemd(3)` overview and module entry point documentation.
- **Important symbols/config:** Header set (`sd-bus.h`, `sd-daemon.h`, `sd-event.h`, `sd-journal.h`, etc.), `pkg-config --cflags --libs libsystemd`, stability promise (API/ABI + symbol versioning).
- **Dependencies:** Includes `libsystemd-pkgconfig.xml`; links to per-subsystem man pages (`sd-*`).
- **Integration role:** Developer-facing index for service integration APIs and contract stability.
- **Risks:** Consumers may still need module-specific constraints not visible in this overview.
- **Study notes:** Start here for module discovery, then drill into specific `sd-*` interfaces.

## FILE: `sources/base-system/systemd/man/libudev.xml`

- **Purpose:** `libudev(3)` overview for device enumeration/introspection APIs, with migration guidance.
- **Important symbols/config:** Context-centric API model (`udev_new`, device/enumerate/monitor/list entry APIs); explicit note that new projects should prefer `sd-device`.
- **Dependencies:** `pkg-config` `libudev`, references `sd-device(3)`/`sd-hwdb(3)`, and thread/env constraints via `threads-aware.xml`.
- **Integration role:** Legacy-but-supported compatibility layer documentation.
- **Risks:** New code adopting deprecated-style interfaces may incur future migration burden.
- **Study notes:** For fresh implementations, map required operations directly to `sd-device` equivalents.

## FILE: `sources/base-system/systemd/man/loader.conf.xml`

- **Purpose:** `loader.conf(5)` spec for `systemd-boot` global menu/bootloader behavior.
- **Important symbols/config:** Core keys: `default`, `timeout`, `console-mode`, `editor`, `auto-*` entries, `secure-boot-enroll*`, `reboot-for-bitlocker`, `reboot-on-error`, `log-level`.
- **Dependencies:** Interacts with BLS Type #1/#2 entry files and EFI variables; ties to `systemd-boot(7)` and Secure Boot key assets under `/loader/keys/`.
- **Integration role:** Runtime boot UX/policy layer above entries produced by tools like `kernel-install`.
- **Risks:** Secure Boot enrollment is explicitly dangerous (soft-brick risk); EFI variables can override static config and confuse debugging.
- **Study notes:** Distinguish persistent config file intent vs mutable EFI-variable effective state.

## FILE: `sources/base-system/systemd/man/locale.conf.xml`

- **Purpose:** `locale.conf(5)` format and semantics for system-wide locale defaults.
- **Important symbols/config:** Allowed vars: `LANG`, `LANGUAGE`, `LC_*` (except `LC_ALL` disallowed); shell-like `KEY=VALUE` lines; boot-time override via `locale.*` kernel params.
- **Dependencies:** Read early by `systemd(1)`; managed by `systemd-localed`/`localectl`; can be initialized offline by `systemd-firstboot`.
- **Integration role:** Base locale source inherited by services/users unless overridden.
- **Risks:** Invalid/missing locales or overuse of granular `LC_*` can produce inconsistent UI/service localization.
- **Study notes:** Keep this file minimal and deterministic; use tooling rather than manual edits where possible.

## FILE: `sources/base-system/systemd/man/localectl.xml`

- **Purpose:** `localectl(1)` CLI for querying/changing locale and keyboard settings through `systemd-localed`.
- **Important symbols/config:** Commands `status`, `set-locale`, `list-locales`, `set-keymap`, `set-x11-keymap`, listing X11 model/layout/variant/options; `--no-convert` behavior.
- **Dependencies:** Writes `/etc/locale.conf` and `/etc/vconsole.conf`; interacts with XKB and console keymap databases.
- **Integration role:** Operational interface for locale/keyboard policy changes without manual file edits.
- **Risks:** Console↔X11 conversion may choose imperfect mappings; early-boot behavior may require initrd rebuild (not automatic).
- **Study notes:** Use `--no-convert` when precise independent console/X11 mappings are required.

## FILE: `sources/base-system/systemd/man/localtime.xml`

- **Purpose:** `localtime(5)` definition of system timezone configuration via `/etc/localtime`.
- **Important symbols/config:** `/etc/localtime` must be symlink to `../usr/share/zoneinfo/...`; default UTC when missing; per-process override via `$TZ`.
- **Dependencies:** `timedatectl`/`systemd-timedated` for runtime changes; `systemd-firstboot` for offline image initialization.
- **Integration role:** Single canonical timezone selector for system-wide local time presentation.
- **Risks:** Copying file instead of symlink breaks identifier extraction assumptions; missing/bad link silently falls back to UTC.
- **Study notes:** Validate symlink target path, not just file content.

## FILE: `sources/base-system/systemd/man/logcontrol-example.c`

- **Purpose:** Example implementation of D-Bus `org.freedesktop.LogControl1` using `sd-bus` + journal logging.
- **Important symbols/config:** `object` struct (`syslog_identifier`, `log_target`, `log_level`), property get/set handlers, vtable with writable `LogLevel`/`LogTarget`, `setlogmask(LOG_UPTO(...))`.
- **Dependencies:** `libsystemd` (`sd-bus`, `sd-journal`), syslog constants, D-Bus name `org.freedesktop.Example`, object path `/org/freedesktop/LogControl1`.
- **Integration role:** Teaching artifact for exposing runtime log controls over D-Bus.
- **Risks:** `strerror`/`strcmp` use implies missing `<string.h>` include in snippet; loop is infinite and never reaches `sd_bus_release_name`; single-threaded synchronous processing model.
- **Study notes:** Good reference for property dispatch and validation patterns; adapt with proper signal handling and shutdown path in production.

## FILE: `sources/base-system/systemd/man/loginctl.xml`

- **Purpose:** `loginctl(1)` CLI documentation for managing sessions/users/seats via `systemd-logind`.
- **Important symbols/config:** Command families: session (`list/show/status/activate/lock/kill/terminate`), user (`list/show/status/linger/kill/terminate`), seat (`list/show/status/attach/flush/terminate`); parse-friendly `show-*` with `--property`/`--value`; JSON toggles.
- **Dependencies:** `systemd-logind.service(8)`, journal formatting via `journalctl` output modes for status views, standard/system connection options.
- **Integration role:** Primary operator interface for interactive login/session lifecycle and seat management.
- **Risks:** Destructive commands (`terminate-*`, `kill-*`, `flush-devices`) can disrupt active users/input devices; ambiguity around default target when IDs are omitted.
- **Study notes:** Prefer `show-*` for automation; reserve `*-status` for human diagnostics with contextual logs.


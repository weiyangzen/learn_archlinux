# Research: sources/base-system/systemd/man/sd-bus-container-append.c

Source group: `group-008439-6f97e22810ca`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/base-system/systemd/man/repart.d.xml`
- **Purpose**: Reference manual for `repart.d/*.conf` partition definition files consumed by `systemd-repart` for incremental GPT-only repartitioning (create missing partitions, grow existing, no shrink/move/delete).
- **Important symbols/config**: Large `[Partition]` option surface: sizing (`SizeMinBytes=`, `SizeMaxBytes=`, `Weight=`, `Priority=`), content init (`CopyBlocks=`, `Format=`, `CopyFiles=`), crypto/integrity (`Encrypt=`, `EncryptKDF=`, `Integrity=`), verity (`Verity=`, `VerityMatchKey=`), flags (`Flags=`, `NoAuto=`, `ReadOnly=`, `GrowFileSystem=`), fstab/crypttab generation (`MountPoint=`, `EncryptedVolume=`), and advanced merge behavior (`SupplementFor=`).
- **Dependencies**: `systemd-repart(8)` and related tools/components (`systemd-growfs`, `systemd-gpt-auto-generator`, `systemd-tmpfiles`, `systemd-cryptenroll`, filesystem mkfs tools, btrfs/xfs/verity/LUKS tooling).
- **Integration role**: Core config contract between image builders/OS vendors and boot-time storage provisioning behavior.
- **Risks**: Mis-set priorities/weights can silently drop optional partitions; incompatible option combos (`CopyBlocks` vs `Format`/`CopyFiles`, `Verity` with `Encrypt`) can break builds; some features need specific tool versions or offline/online mode constraints.
- **Study notes**: Focus on matching algorithm (filename sort + type UUID pairing), default minimums/rounding, and feature gating via `version-info.xml` xincludes.

## `sources/base-system/systemd/man/resolvectl.xml`
- **Purpose**: CLI manual for DNS resolution/introspection/reconfiguration against `systemd-resolved`.
- **Important symbols/config**: Query/record/service commands (`query`, `service`, `openpgp`, `tlsa`), resolver ops (`flush-caches`, `reset-server-features`, `monitor`, `show-cache`), per-link runtime config (`dns`, `domain`, `dnssec`, `dnsovertls`, etc.), and compatibility mode when invoked as `resolvconf`.
- **Dependencies**: `systemd-resolved.service`, network link config providers (`systemd-networkd`), RFC-backed protocols (DNS, LLMNR, mDNS, DNSSEC, DoT, DNS-SD/SRV/TLSA/OPENPGPKEY).
- **Integration role**: Primary operator/debug interface and dynamic control plane for resolved.
- **Risks**: Behavior changes with options (`--type` disables search/IDNA); compatibility mode is partial and can fail for unsupported legacy flags; `/etc/resolv.conf` symlink mode determines observable effects.
- **Study notes**: Keep matrix of query path controls (`--cache`, `--network`, `--synthesize`, `--search`, `--stale-data`) for troubleshooting.

## `sources/base-system/systemd/man/resolved.conf.xml`
- **Purpose**: Main static configuration reference for `systemd-resolved` (`resolved.conf` and drop-ins).
- **Important symbols/config**: Server selection (`DNS=`, `FallbackDNS=`), routing/search (`Domains=` with `~` and `~.`), protocol toggles (`LLMNR=`, `MulticastDNS=`, `DNSSEC=`, `DNSOverTLS=`), cache controls (`Cache=`, `DNSCacheSize=`...), stub listener settings, static/local record behavior, and single-label handling.
- **Dependencies**: `systemd-resolved`, `systemd-networkd` per-link settings, trust anchors (`dnssec-trust-anchors.d`), static RR files (`systemd.rr`).
- **Integration role**: Defines global resolver policy that `resolvectl` introspects/overrides at runtime.
- **Risks**: `allow-downgrade` modes for DNSSEC/DoT are downgrade-attack tradeoffs; `ResolveUnicastSingleLabel=true` has privacy/security implications; cache and localhost behavior can surprise multi-resolver setups.
- **Study notes**: Learn precedence chain (per-link vs global vs `/etc/resolv.conf`) and the route-only domain routing model.

## `sources/base-system/systemd/man/run0.xml`
- **Purpose**: Manual for `run0`, systemd’s privilege-elevation frontend (multi-call mode of `systemd-run`).
- **Important symbols/config**: Identity/exec context (`--user`, `--group`, `--chdir`, `--via-shell`, `-i`), unit placement (`--unit`, `--slice`, `--slice-inherit`, `--property`), TTY semantics (`--pty`, `--pty-late`, `--pipe`), capability boost (`--empower`), container/namespace options (`--machine`, `--same-root-dir`, `--area`).
- **Dependencies**: `systemd-run`, PAM stack `systemd-run0`, polkit, systemd service manager and unit properties.
- **Integration role**: Safer sudo-like path using transient service units and polkit auth instead of SetUID.
- **Risks**: `--empower` broadens attack surface from same-UID processes; shell semantics differ from sudo (always login shell); prompt coloring/prefix may be disabled and reduce visual privilege cues.
- **Study notes**: Compare threat model and environment inheritance behavior against `sudo`.

## `sources/base-system/systemd/man/sd-bus-container-append.c`
- **Purpose**: Example helper to append an array of strings into an sd-bus message container (`a{s}` equivalent: actually array of string type `"as"` via open `'a', "s"`).
- **Important symbols/config**: `sd_bus_message_open_container`, repeated `sd_bus_message_append("s", ...)`, `sd_bus_message_close_container`.
- **Dependencies**: `systemd/sd-bus.h`.
- **Integration role**: Demonstrates message construction pattern for variable-length arrays.
- **Risks**: Loop is likely incorrect (`for (s = *arr; *s; s++)`) for `char *const *arr`; it iterates characters, not string pointers, and will misbehave.
- **Study notes**: Cross-check with canonical `strv` iteration patterns (`for (const char *const *p = arr; *p; p++)`).

## `sources/base-system/systemd/man/sd-bus-container-read.c`
- **Purpose**: Example helper to read and print array-of-string content from an sd-bus message.
- **Important symbols/config**: `sd_bus_message_enter_container`, looped `sd_bus_message_read("s", &s)` until `r==0`, `sd_bus_message_exit_container`.
- **Dependencies**: `stdio.h`, `systemd/sd-bus.h`.
- **Integration role**: Companion sample for container traversal and end-of-container handling.
- **Risks**: Early-return error paths skip `sd_bus_message_exit_container`, leaving message cursor/container state inconsistent for callers.
- **Study notes**: Prefer structured cleanup (`goto`) to always exit container.

## `sources/base-system/systemd/man/sd-bus-errors.xml`
- **Purpose**: Catalog of standard D-Bus error-name macros exposed by sd-bus.
- **Important symbols/config**: `SD_BUS_ERROR_*` string constants and mention of `System.Error.<errno>` mapping namespace.
- **Dependencies**: `sd-bus` error handling stack and `errno` interoperability.
- **Integration role**: Shared error vocabulary for API users and method implementations.
- **Risks**: Using generic `FAILED` loses diagnostics; confusion possible between similarly named timeout/no-reply variants.
- **Study notes**: Map each macro to actionable handling classes (retry/auth/not-found/invalid-input/transient I/O).

## `sources/base-system/systemd/man/sd-bus.xml`
- **Purpose**: Top-level overview page for `sd-bus` client/server IPC API in `libsystemd`.
- **Important symbols/config**: Entry-point include/link instructions and exhaustive cross-reference list of `sd_bus_*` interfaces.
- **Dependencies**: D-Bus protocol/daemon ecosystem, `libsystemd`, optional integration with `sd-event`.
- **Integration role**: Index/manpage hub for bus API discoverability.
- **Risks**: It is intentionally non-tutorial; users may miss lifecycle details unless following linked pages.
- **Study notes**: Treat as API map; build a minimal call flow (connect → create message → call → parse → cleanup) from linked pages.

## `sources/base-system/systemd/man/sd-daemon.xml`
- **Purpose**: Overview of `sd-daemon` APIs for service-manager-aware daemons and log-level prefixes.
- **Important symbols/config**: References to `sd_listen_fds`, `sd_notify`, watchdog helpers, plus `SD_EMERG`…`SD_DEBUG` stderr/stdout prefixes.
- **Dependencies**: `systemd` service manager behaviors (`StandardOutput=`/`StandardError=` journal/kmsg), `libsystemd`.
- **Integration role**: Contract for socket activation, readiness signaling, and structured severity hints.
- **Risks**: Prefix-based severity only works when output is captured by systemd logging paths; misuse can produce misleading priority.
- **Study notes**: Pair this with `systemd.service(5)` logging and notify settings for correct daemon integration.

## `sources/base-system/systemd/man/sd-device.xml`
- **Purpose**: Overview of `sd-device` API for local device enumeration/introspection.
- **Important symbols/config**: Header/API replacement positioning (`sd-device` as successor to `libudev`), key refs like `sd_device_get_syspath`, `sd_device_ref`.
- **Dependencies**: `systemd-udevd` device database and `libsystemd`.
- **Integration role**: Stable programmatic entry for device metadata consumption.
- **Risks**: Typo in text (“mananaged”) indicates doc polish issues; migration from libudev may still require behavior checks in consumers.
- **Study notes**: Follow linked per-function docs for object lifetime and property iteration semantics.

## `sources/base-system/systemd/man/sd-dlopen.xml`
- **Purpose**: Documents header-only macros for embedding ELF `.note.dlopen` optional dependency metadata.
- **Important symbols/config**: `sd-dlopen.h`, `SD_ELF_NOTE_DLOPEN*` family (detailed in separate manpage), version introduced v261.
- **Dependencies**: ELF note consumers (packaging/build tooling), runtime `dlopen` patterns; no libsystemd runtime linkage required.
- **Integration role**: Bridges runtime-loaded deps and package/build dependency visibility.
- **Risks**: Metadata is declarative only; stale annotations can diverge from actual `dlopen` code paths.
- **Study notes**: Track adoption in build pipelines that inspect ELF notes vs traditional `DT_NEEDED`.

## `sources/base-system/systemd/man/sd-event.xml`
- **Purpose**: Overview of `sd-event` generic event loop implementation.
- **Important symbols/config**: Support matrix for I/O, timers, signals, child, inotify, defer/post/exit, priorities, watchdog integration, foreign-loop integration.
- **Dependencies**: Linux primitives (`epoll`, `timerfd`, `signalfd`, `waitid`) and optional service-manager watchdog.
- **Integration role**: Core async execution substrate used by many `libsystemd`-based components.
- **Risks**: Design prioritizes fairness/priority ordering over peak throughput; one-thread-per-loop model requires explicit threading architecture.
- **Study notes**: Understand dispatch model (single source per iteration + repoll) before performance tuning.

## `sources/base-system/systemd/man/sd-hwdb.xml`
- **Purpose**: Overview for read-only access to systemd hardware database via `sd-hwdb`.
- **Important symbols/config**: `sd_hwdb_new`, `sd_hwdb_get`; references `hwdb(7)` and `systemd-hwdb(8)`.
- **Dependencies**: hwdb compiled database and udev infrastructure.
- **Integration role**: Programmatic lookup layer for hardware-specific properties/quirks.
- **Risks**: Read-only nature means update workflows are external; runtime assumptions depend on db freshness.
- **Study notes**: Combine with `udevadm`/hwdb docs to understand match keys and property namespaces.

## `sources/base-system/systemd/man/sd-id128.xml`
- **Purpose**: API/macros for 128-bit ID construction, formatting, comparison, and set-membership.
- **Important symbols/config**: `sd_id128_t`, `SD_ID128_MAKE`, `SD_ID128_NULL`, `SD_ID128_ALLF`, formatting macros, `sd_id128_equal`, `sd_id128_in_set*`.
- **Dependencies**: `libsystemd`; compatibility context with RFC4122 UUID representation.
- **Integration role**: Common identifier utility used across journald/message IDs and other systemd APIs.
- **Risks**: Vararg sentinel semantics (`SD_ID128_NULL`) can be misused; formatting/endianness confusion with UUID variants is possible.
- **Study notes**: Distinguish plain 32-hex format vs hyphenated UUID format macros and when each is expected.

## `sources/base-system/systemd/man/sd-journal.xml`
- **Purpose**: Overview of journal submission/query APIs.
- **Important symbols/config**: Dual role (client to journald + on-disk parser), thread-safety model, and optional `dlopen` dependencies for compression/crypto backends.
- **Dependencies**: `systemd-journald`, journal files, optional libs (xz/lz4/zstd/gcrypt depending on build).
- **Integration role**: Central observability API surface for native C integrations.
- **Risks**: `sd_journal` object operations are not concurrently safe on the same handle; optional deps may affect runtime behavior/capabilities.
- **Study notes**: Separate “submit” APIs (thread-safe globals) from stateful iteration APIs (single-thread-per-object discipline).

## `sources/base-system/systemd/man/sd-json.xml`
- **Purpose**: Overview of systemd JSON APIs for parse/build/dispatch/format around immutable `JsonVariant`.
- **Important symbols/config**: Namespaces by role (`sd_json_variant*`, `sd_json_build*`, `sd_json_dispatch*`, `sd_json_parse*`, `sd_json_format*`), integer precision rules (`INT64_MIN..UINT64_MAX` lossless).
- **Dependencies**: `libsystemd`; often used with `sd-varlink`.
- **Integration role**: Internal/general JSON utility layer for structured config/protocol handling.
- **Risks**: Caller ownership rules (free returned strings/arrays) are easy to misuse; `NULL` may represent empty arrays as a special case.
- **Study notes**: Track immutability assumptions and memory ownership conventions first before using the builder/dispatcher APIs.


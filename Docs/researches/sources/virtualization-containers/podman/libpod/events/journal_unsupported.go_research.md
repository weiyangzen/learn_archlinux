# Research: sources/virtualization-containers/podman/libpod/events/journal_unsupported.go

Source group: `group-034648-f5b299a7d406`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/libpod/events/config.go`
- **Purpose:** Core domain model and interfaces for Podman event logging/reading across backends.
- **Important symbols/config:**
  - `EventerType`: `file`, `journald`, `none`.
  - `Event`: canonical event payload (ID/name/image/type/status/time, health fields, error, optional `Details`).
  - `Details`: labels/attributes, pod linkage, optional inspect snapshot.
  - `Eventer` interface: `Write`, `Read`, `String`.
  - `ReadOptions`: channel, filters, since/until, stream/from-start behavior.
  - `Type` and `Status` constant enums are central protocol values.
  - Errors: `ErrEventTypeBlank`, `ErrEventNotFound`.
- **Dependencies:** stdlib only (`context`, `errors`, `time`).
- **Integration role:** Shared contract used by journald/file/null implementations and by CLI/API consumers.
- **Risks:** Enum expansion requires coordinated updates (explicit comment mentions completion + conversion logic); missing updates can break parsing/filtering.
- **Study notes:** Pointer fields (`ContainerExitCode`, `OOMKilled`) distinguish unset vs zero/false.

## `sources/virtualization-containers/podman/libpod/events/default_journal.go`
- **Purpose:** Platform/build-specific default backend selection.
- **Important symbols/config:** `DefaultEventerType = Journald`.
- **Dependencies:** build tags `systemd && linux`.
- **Integration role:** Compile-time default for Linux+systemd builds.
- **Risks:** Behavior differs by build environment, not runtime detection.
- **Study notes:** Pairs with `default_logfile.go` as mutually exclusive defaults.

## `sources/virtualization-containers/podman/libpod/events/default_logfile.go`
- **Purpose:** Fallback default backend when journald path is unavailable.
- **Important symbols/config:** `DefaultEventerType = LogFile`.
- **Dependencies:** build tags `!systemd || !linux`.
- **Integration role:** Ensures default backend exists on non-systemd/non-Linux builds.
- **Risks:** Same binary source has different defaults across build targets.
- **Study notes:** Compile-time split avoids runtime probes for default choice.

## `sources/virtualization-containers/podman/libpod/events/events.go`
- **Purpose:** Helper and conversion logic for event types/statuses and rendering.
- **Important symbols/config:**
  - `ErrNoJournaldLogging`.
  - `IsValidEventer`, `NewEvent`, `ToJSONString`.
  - `ToHumanReadable(truncate bool)` formatting by `Type`/`Status`.
  - `StringToType`, `StringToStatus` strict string parsers.
- **Dependencies:** stdlib + `go.podman.io/storage/pkg/stringid`.
- **Integration role:** Serialization/display/parsing glue used by all backends and user-facing event output.
- **Risks:** Any new `Type`/`Status` must be added in multiple places (constants, parsing, shell completion) or decoding fails.
- **Study notes:** Human formatter includes special handling for health, network create/remove driver, and image pull errors.

## `sources/virtualization-containers/podman/libpod/events/events_supported.go`
- **Purpose:** Supported-platform constructor and JSON decode helper.
- **Important symbols/config:**
  - `NewEventer(options)` dispatches to journald/file/null by lowercase type.
  - `newEventFromJSONString`.
  - `newNullEventer`.
- **Dependencies:** `encoding/json`, `strings`, `logrus`; build tags `linux || freebsd`.
- **Integration role:** Entry point that binds config to concrete backend.
- **Risks:** Unknown backend strings are runtime errors; input is normalized with `strings.ToLower`.
- **Study notes:** Null backend is intentionally test/internal-focused.

## `sources/virtualization-containers/podman/libpod/events/events_unsupported.go`
- **Purpose:** Explicit unsupported-platform stub.
- **Important symbols/config:** `NewEventer` always returns platform error.
- **Dependencies:** stdlib `errors`; build tags `!linux && !freebsd`.
- **Integration role:** Prevents accidental partial functionality on unsupported OSes.
- **Risks:** Callers must handle this error path cleanly in cross-platform code.
- **Study notes:** Keeps API surface consistent while hard-failing at runtime.

## `sources/virtualization-containers/podman/libpod/events/filters.go`
- **Purpose:** Parse/build/apply event filters (`--filter`, since/until).
- **Important symbols/config:**
  - `generateEventFilter` supports keys: container, event/status, image, artifact, pod, volume, type, label.
  - Docker compat: `die` maps to `died`.
  - `applyFilters`: per-key OR, across-keys AND.
  - `generateEventFilters`: adds parsed time filters via `util.ParseInputTime`.
- **Dependencies:** stdlib + `go.podman.io/podman/v6/pkg/util`; build tags `linux || freebsd`.
- **Integration role:** Shared filtering engine for both journald and logfile readers.
- **Risks:** Filter keys are case-normalized during generation but map keys retain original parsed key in aggregation; behavior relies on parsed input consistency.
- **Study notes:** Label filter supports both `label=key` and `label=key=value`.

## `sources/virtualization-containers/podman/libpod/events/journal_linux.go`
- **Purpose:** Full journald backend implementation (write/read/decode/stream).
- **Important symbols/config:**
  - `EventJournalD` and `newJournalDEventer`.
  - `Write`: maps event fields into journald fields (`PODMAN_*`), includes labels JSON and health data.
  - Health events use `journal.PriNotice` (not `PriInfo`) to remain visible under healthcheck unit log-level changes.
  - `Read`: builds filters, restricts journal entries to `SYSLOG_IDENTIFIER=podman` and current `_UID`, supports stream/since/until.
  - `GetNextEntry`: controlled wait loop (5s max step) to avoid goroutine leaks and honor cancel/until.
  - `newEventFromJournalEntry`: reverse mapping to `Event`.
- **Dependencies:** go-systemd journal APIs, `logrus`, Podman `rootless` + `util`, stdlib; build tag `systemd`.
- **Integration role:** Primary event backend on Linux+systemd, including live follow semantics.
- **Risks:** Decode failures for unknown/malformed entries; partial field presence handled best-effort. Journal semantics (`SeekTail` + `Previous`) include known workaround complexity.
- **Study notes:** UID match ensures per-user isolation, important in rootless contexts.

## `sources/virtualization-containers/podman/libpod/events/journal_unsupported.go`
- **Purpose:** Journald constructor stub when libsystemd integration is not built.
- **Important symbols/config:** `newJournalDEventer` returns `ErrNoJournaldLogging`.
- **Dependencies:** build tags `(linux && !systemd) || freebsd`.
- **Integration role:** Lets generic constructor compile while explicitly rejecting journald backend.
- **Risks:** User-selected `journald` backend fails at runtime on these builds.
- **Study notes:** Distinct from platform-wide unsupported stub; only journald is blocked here.

## `sources/virtualization-containers/podman/libpod/events/logfile.go`
- **Purpose:** File-based backend with append, tail-based read, and in-place rotation.
- **Important symbols/config:**
  - `EventLogFile`, `newLogFileEventer`.
  - `Write`: lockfile-guarded append; optional pre-write rotation via `LogFileMaxSize`.
  - `Read`: tails file (`nxadm/tail`), applies filters, handles stream, context cancel, until timer.
  - Rotation markers: system events with attribute `io.podman.event.rotate={begin|end}`.
  - `truncate`: keeps latter ~50% (line-aligned), wraps retained content with begin/end rotate events.
  - `renameLog`: handles `EXDEV` with copy fallback.
- **Dependencies:** tail lib, `lockfile`, `logrus`, `util`, `unix`, stdlib; build tags `linux || freebsd`.
- **Integration role:** Default/non-systemd backend and fallback for journald-unavailable builds.
- **Risks:** Rotation correctness depends on marker events and `readTime` cutoff logic; malformed events in file generate channel errors and continue.
- **Study notes:** File is pre-created to avoid read hangs; lockfile coordinates concurrent writers/read-time snapshot.

## `sources/virtualization-containers/podman/libpod/events/logfile_test.go`
- **Purpose:** Regression tests for rotation and rename behavior.
- **Important symbols/config:**
  - `TestRotateLog`: threshold decision matrix.
  - `TestTruncationOutput`: validates retained lines plus rotate markers.
  - `TestRenameLog`: validates target content and source removal.
- **Dependencies:** `testing`, `os`, `strings`, `testify/require`.
- **Integration role:** Guards critical log maintenance behavior against regressions.
- **Risks:** Tests are platform-tagged and may not run in all CI environments.
- **Study notes:** Truncation test confirms semantic contract: begin marker, retained tail, end marker.

## `sources/virtualization-containers/podman/libpod/events/nullout.go`
- **Purpose:** No-op backend primarily for tests/internal scenarios.
- **Important symbols/config:** `EventToNull` implements `Eventer`; `Write` no-op, `Read` returns explicit error, `String` is `"none"`.
- **Dependencies:** stdlib (`context`, `errors`).
- **Integration role:** Allows disabling event persistence while preserving interface wiring.
- **Risks:** Consumers attempting to read from `none` must handle guaranteed failure.
- **Study notes:** Used by constructor path `EventerType = none`; useful for lightweight/internal workflows.


# Research: sources/virtualization-containers/moby/daemon/logger/journald/journald_test.go

Source group: `group-032612-e7e4f9044baf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/logger/journald/doc.go`
- **Purpose:** Package-level doc: this driver forwards container/server logs into systemd journal format.
- **Important symbols/config:** Declares `package journald`; no runtime logic.
- **Dependencies:** None in-file.
- **Integration role:** Entry point for Go package documentation in Moby’s logger subsystem.
- **Risks:** None directly; wording is broad (“server logs”) while implementation is container-focused metadata.
- **Study notes:** Use as package intent anchor; behavior lives in `journald.go` + `read.go`.

### `sources/virtualization-containers/moby/daemon/logger/journald/journald.go`
- **Purpose:** Core journald log-driver implementation for Linux: construct logger, validate options, emit logs, close/sync.
- **Important symbols/config:**
  - `const name = "journald"`.
  - Journal field constants (`SYSLOG_*`, `CONTAINER_*`, partial-log fields, `CONTAINER_LOG_EPOCH/ORDINAL`).
  - `type journald` with `epoch`, atomic `ordinal`, static `vars`, `closed`, and test/read overrides.
  - `sanitizeKeyMod` enforces journald key format (uppercase/alnum/underscore, no leading underscore).
  - `New`/`newJournald`, `validateLogOpt`, `Log`, `Close`.
- **Dependencies:**
  - `go-systemd/journal` for availability check and `Send`.
  - Moby logger interfaces (`logger`, `loggerutils`, `stringid`).
  - Go `maps`, `atomic`, `time`, `strconv`.
- **Integration role:** Implements `logger.Logger`; enriches each message with container identity + sequence metadata so read side can correlate/flush.
- **Risks:**
  - Per-log `vars` map copy/alloc may add overhead at high log rates.
  - `ordinal` starts at 1 per logger instance; cross-restart continuity is intentionally broken (handled via `epoch`).
  - `validateLogOpt` rejects unknown opts strictly; config typos hard-fail.
- **Study notes:** `CONTAINER_LOG_EPOCH` + `CONTAINER_LOG_ORDINAL` are key to read-side synchronization and close-time flush guarantees.

### `sources/virtualization-containers/moby/daemon/logger/journald/journald_test.go`
- **Purpose:** Unit test for attribute-key sanitization logic.
- **Important symbols/config:** `TestSanitizeKeyMod` table-tests punctuation, leading underscores, digits, and case normalization.
- **Dependencies:** Go `testing` only.
- **Integration role:** Guards compatibility with journald field naming constraints used by `Info.ExtraAttributes`.
- **Risks:** Narrow scope; does not test empty string input or non-ASCII runes.
- **Study notes:** Confirms behavior of dropping leading underscores rather than replacing them.

### `sources/virtualization-containers/moby/daemon/logger/journald/read.go`
- **Purpose:** Journald log reading/following implementation (build-gated to `linux && cgo && !static_build && journald`), plus close-time flush waiting.
- **Important symbols/config:**
  - `init()` sets `waitUntilFlushed = waitUntilFlushedImpl`.
  - `reader` struct: journal handle, watcher, config, readiness, drain deadline, `maxOrdinal`.
  - Parsing helpers: `getMessage`, `getPriority`, `getSource`, `getAttrs`.
  - Seek/wait/read loop: `initialSeekHead`, `initialSeekTail`, `wait`, `nextWait`, `drainJournal`, `readJournal`, `readLogs`.
  - `ReadLogs` blocks on `ready` channel to avoid startup races.
  - `waitUntilFlushedImpl` waits until the last emitted `(container, epoch, ordinal)` record appears in journal.
- **Dependencies:**
  - `internal/sdjournal` wrapper over libsystemd journal API.
  - `logger.LogWatcher`, `backend.LogAttr`.
  - `containerd/log` for warnings.
  - Thread affinity via `runtime.LockOSThread` per sd_journal constraints.
- **Integration role:** Provides `logger.LogReader` for `docker logs` semantics (tail/since/until/follow), scoped by `CONTAINER_ID_FULL`, with partial-message and attribute reconstruction.
- **Risks:**
  - Complex journal pointer semantics (conceptual vs discrete positions) are error-prone; code contains mitigation logic.
  - Follow/drain behavior depends on timing (`closedDrainTimeout`, `readSyncTimeout`); slow or rate-limited journal can truncate expected tail.
  - `getAttrs` assumes non-empty keys (`k[0]`), relying on journal API invariants.
- **Study notes:** Most critical file for correctness; comments document systemd quirks and rationale for defensive seeking/waiting.

### `sources/virtualization-containers/moby/daemon/logger/journald/read_test.go`
- **Purpose:** Integration-style tests for journald reader behavior (`Tail`, `Follow`) with controlled fake journals and delayed writes.
- **Important symbols/config:**
  - `TestLogRead` uses `loggertest.Reader` factory.
  - Creates rotated + active fake journal files and injects irrelevant noise events.
  - `syncLogger` wraps journald logger with queued/sent counters and `Sync()` waiting.
  - Artificial send delay (`150ms`) and `readSyncTimeout = 3s`.
- **Dependencies:**
  - `internal/fake` journald backend.
  - `loggertest`, `assert`, `go-systemd/journal`.
  - Go concurrency primitives (`sync`, channels, timers).
- **Integration role:** Verifies filtering by container ID, correct follow behavior across journal files, and synchronization on close.
- **Risks:** Timing-based tests can be flaky under heavy CI load, though explicit synchronization reduces this.
- **Study notes:** Good reference for expected end-to-end behavior of ordinal/flush logic and journal selection.

### `sources/virtualization-containers/moby/daemon/logger/journald/register.go`
- **Purpose:** Driver registration with Moby logger registry at package init.
- **Important symbols/config:** `logger.RegisterLogDriver(name, New)` and `RegisterLogOptValidator(name, validateLogOpt)`.
- **Dependencies:** `github.com/moby/moby/v2/daemon/logger`.
- **Integration role:** Makes `"journald"` available as selectable Docker log driver and hooks option validation.
- **Risks:** Panics on registration failure during init (intentional fail-fast).
- **Study notes:** Confirms wiring path from daemon startup to driver availability.


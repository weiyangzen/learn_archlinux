# Research: sources/virtualization-containers/moby/daemon/logger/journald/internal/fake/sender.go

Source group: `group-032615-02962e14f0f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/daemon/logger/journald/internal/fake/sender.go`

**Purpose**
- Provides a **test-only fake journald sender** that mimics `journal.Send` by emitting Journal Export Format records and feeding them to `systemd-journal-remote`.
- Decouples tests from a live `journald` daemon while still producing real `.journal` files.

**Important Symbols / Configuration**
- `cmdPaths`: hardcoded candidate locations for `systemd-journal-remote` plus `$PATH` fallback.
- `ErrCommandNotFound`: sentinel error when helper binary is unavailable.
- `JournalRemoteCmdPath()`: probes command path via `exec.LookPath`.
- `Sender`:
  - `CmdName`, `OutputPath`: execution target and output journal file.
  - `Now func() time.Time`: injectable clock for deterministic tests.
  - `AssignEventTimestampFromSyslogTimestamp`: optional timestamp behavior tied to `SYSLOG_TIMESTAMP`.
  - `BootID uuid.UUID`: required `_BOOT_ID` field (noted as required by newer systemd).
  - `TB testing.TB`: enables helper behavior and command-output capture in tests.
- `New`, `NewT`: constructors; `NewT` skips tests when dependency binary is absent.
- `validVarName`: regex `^[A-Z0-9][A-Z0-9_]*$` enforcing journal field-name format.
- `Send(...)`:
  - Builds one entry with mandatory/special fields: `__REALTIME_TIMESTAMP`, `_BOOT_ID`, `MESSAGE`, `PRIORITY`.
  - Appends validated user vars.
  - Uses `export.WriteField`/`WriteEndOfEntry`.
  - Executes `systemd-journal-remote --output <file> -` per entry for flush-on-return semantics.

**Dependencies**
- External binary: `systemd-journal-remote` (runtime dependency for tests).
- Go packages:
  - `github.com/coreos/go-systemd/v22/journal` (priority type compatibility).
  - `github.com/google/uuid` (boot ID generation).
  - `github.com/moby/moby/v2/daemon/logger/journald/internal/export` (Journal Export serialization).
  - `lazyregexp`, `gotest.tools/assert`, stdlib `os/exec`, `time`, etc.

**Integration Role**
- Sits under `internal/fake`, intended for journald logger test flows.
- Acts as a drop-in for `journal.Send` while producing artifacts that downstream journal readers can consume in integration tests.

**Risks / Edge Cases**
- Environment fragility: tests depend on `systemd-journal-remote` being installed in expected paths.
- Performance: one subprocess per log entry can be slow in large test volumes.
- Timestamp mode: `AssignEventTimestampFromSyslogTimestamp` is intentionally unrealistic and may hide real-world timing behavior.
- Parsing error message likely bug: on `time.Parse` failure it reports `%q` with `ts` instead of the original string (`sts`), reducing diagnosability.
- Field-name validation may reject lower-case/custom keys some callers might try.

**Study Notes**
- This file documents a practical workaround for missing upstream journal-reader test facilities.
- Key behavioral contract: `Send` returning only after entry is flushed (via per-entry command invocation), which is important for deterministic tests.


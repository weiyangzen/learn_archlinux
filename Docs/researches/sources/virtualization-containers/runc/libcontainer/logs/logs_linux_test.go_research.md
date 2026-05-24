# Research: sources/virtualization-containers/runc/libcontainer/logs/logs_linux_test.go

Source group: `group-037042-f4989b0b0bb8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/runc/libcontainer/logs/logs.go`

**Purpose**
- Implements log forwarding from `runc init` (child side) to main `runc` process.
- Converts newline-delimited JSON log entries into local `logrus` logs.
- Collects `fatal`-level messages and returns them as a single `error` once stream ends.

**Important symbols / configuration**
- `fatalsSep = []byte("; ")`: separator for concatenating multiple fatal messages.
- `ForwardLogs(logPipe io.ReadCloser) chan error`:
  - Starts a goroutine with `bufio.Scanner` over `logPipe`.
  - Uses `logrus.StandardLogger()`, but clones logger with `ReportCaller=false` when caller reporting is enabled (to avoid wrong source attribution).
  - Closes `logPipe` after scanning.
  - Sends one terminal error on `done` only if any fatal entries were seen.
- `processEntry(text []byte, logger *logrus.Logger, fatals []byte) []byte`:
  - Parses JSON into `{level,msg}`.
  - On decode failure: logs error and continues.
  - On `FatalLevel`: appends message to accumulator.
  - Otherwise: forwards to `logger.Log(level, msg)`.

**Dependencies**
- Stdlib: `bufio`, `bytes`, `encoding/json`, `errors`, `io`.
- External: `github.com/sirupsen/logrus`.

**Integration role**
- Sits between init-side log producer and main process logger.
- Preserves non-fatal log flow while turning fatal init signals into a returned Go `error` for control flow/abort handling.

**Risks / edge cases**
- `bufio.Scanner` has token size limits; very large single-line JSON entries can fail scan.
- Fatal aggregation loses structure/metadata (only message text retained).
- Decode errors are only logged; malformed entries are dropped.
- Returned error is delayed until pipe closes; callers must wait on `done`.

**Study notes**
- Behavior intentionally separates “log transport” from “fatal status propagation”.
- `ReportCaller` handling is subtle and important for accurate log provenance.

---

### FILE: `sources/virtualization-containers/runc/libcontainer/logs/logs_linux_test.go`

**Purpose**
- Verifies forwarding behavior and resilience of `ForwardLogs` on Linux-targeted test file.
- Confirms forwarding continues after malformed input and stops correctly when writer closes.

**Important symbols / configuration**
- `runLogForwarding`:
  - Creates `os.Pipe()` for log stream.
  - Redirects global `logrus` output to temp file.
  - Sets `logrus.JSONFormatter` to make assertions by JSON substring.
- `log` struct bundles `w`, `file`, `done` for test orchestration.
- `msgErr = "\"level\":\"error\""`:
  - Ensures internal forwarding errors (decode/level parse failures) are emitted as error logs.
- Tests:
  - `TestLoggingToFile`: valid info log gets forwarded.
  - `TestLogForwardingDoesNotStopOnJsonDecodeErr`: malformed JSON logs error but does not halt.
  - `TestLogForwardingDoesNotStopOnLogLevelParsingErr`: invalid level logs error but continues.
  - `TestLogForwardingStopsAfterClosingTheWriter`: done channel completes after pipe close.
- Helpers:
  - `finish` asserts no fatal error returned from `done`.
  - `check`/`checkWait` assert presence/absence of substrings in temp log file.
  - `truncateLogFile` resets file between phases.

**Dependencies**
- Stdlib: `bytes`, `io`, `os`, `testing`, `time`.
- External: `github.com/sirupsen/logrus`.
- Internal under test: `ForwardLogs`.

**Integration role**
- Guards core logging bridge semantics: continuity, error tolerance, and lifecycle termination.
- Confirms that parse failures become logs, not control-flow failures.

**Risks / test gaps**
- Uses global `logrus` state (`SetOutput`, `SetFormatter`): could be brittle under parallel tests.
- No direct test for fatal-level aggregation/error-return content.
- `checkWait` uses short fixed retry window; could be flaky on slow CI.

**Study notes**
- Substring-based assertions make tests formatter-dependent but lightweight.
- Tests validate asynchronous forwarding without requiring strict log ordering.


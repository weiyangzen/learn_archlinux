# Research: sources/virtualization-containers/moby/daemon/logger/local/local_test.go

Source group: `group-032619-6fd2e08eccaf`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/logger/local/config.go`
- **Purpose:** Parses and validates runtime log-driver options into a typed `CreateConfig` used by the local logger backend.
- **Important symbols/config:**
  - `CreateConfig{DisableCompression, MaxFileSize, MaxFileCount}`
  - `newConfig(opts)` applies defaults from `local.go` (`defaultMaxFileSize`, `defaultMaxFileCount`, `defaultCompressLogs`) and overrides from `max-size`, `max-file`, `compress`.
  - `validateConfig(cfg)` enforces non-negative limits and blocks compression when `max-file <= 1`.
- **Dependencies:** `github.com/docker/go-units` (`FromHumanSize`), `strconv` for int/bool parsing, `github.com/pkg/errors` for validation errors.
- **Integration role:** Called by `New(info)` in `local.go`; invalid input is later wrapped as `errdefs.InvalidParameter`.
- **Risks/edge cases:** `max-size=0` and `max-file=0` pass validation (allowed here), so behavior depends on `loggerutils.NewLogFile` semantics; compression toggle uses inverse flag (`DisableCompression`) which is easy to misread.
- **Study notes:** Option contract is strict and minimal; this file is the source of truth for option parsing behavior.

### `sources/virtualization-containers/moby/daemon/logger/local/doc.go`
- **Purpose:** Package-level format contract and intent docs for `local` logger.
- **Important symbols/config:** Describes framing scheme: each protobuf log entry is wrapped by big-endian `uint32` length at both header and footer.
- **Dependencies:** Conceptually tied to protobuf `logdriver.LogEntry` and binary framing logic in `marshal`/decoder.
- **Integration role:** Explains why backward traversal/tail is possible (`getTailReader` depends on footer length scan).
- **Risks/edge cases:** If framing invariants are broken (header/footer mismatch), readers treat it as data loss.
- **Study notes:** This single doc comment explains most read/write algorithm design choices.

### `sources/virtualization-containers/moby/daemon/logger/local/local.go`
- **Purpose:** Core local log driver implementation: registration-facing constructor, option validation, message serialization, write path, and protobuf/message conversion helpers.
- **Important symbols/config:**
  - Constants: `Name="local"`, framing constants (`encodeBinaryLen`), defaults (`defaultMaxFileSize=20MB`, `defaultMaxFileCount=5`, `defaultCompressLogs=true`), `initialBufSize`.
  - `LogOptKeys` allowlist includes driver-specific keys plus common metadata keys.
  - `driver{logfile *loggerutils.LogFile, extra []*logdriver.LogAttr}`.
  - `New(info)` builds config, computes extra attrs/tag, creates rotated file sink via `loggerutils.NewLogFile(...)`.
  - `marshal(...)` writes `[len][protobuf][len]` with buffer growth to next power-of-two capacity.
  - `Log(msg)` marshals then persists via `WriteLogEntry`; returns message to pool only on success.
- **Dependencies:** `logger`, `loggerutils`, `internal/logdriver` protobuf types, `backend` attr/partial metadata types, `errdefs`, `cmp/slices` (deterministic attr order), `sync.Pool`.
- **Integration role:** Implements `logger.Logger` for Docker/Moby logging subsystem; wired by `register.go`; read support delegated to `read.go` decoder/tail reader via `NewLogFile` hooks.
- **Risks/edge cases:**
  - Buffer sizing math uses `bits.Len(uint(writeLen))`; assumes feasible `writeLen` bounds.
  - `messageToProto` copies `Line`, but `extra` attrs are shared immutable pointers by design; mutation elsewhere would corrupt output consistency.
  - Compression validation relies on config layer; runtime behavior assumes validated options.
- **Study notes:** Key interoperability point is `loggerutils.NewLogFile` hook wiring: decode function and tail reader are injected here.

### `sources/virtualization-containers/moby/daemon/logger/local/local_test.go`
- **Purpose:** Verifies end-to-end write/read encoding fidelity, generic reader behavior (`tail`/`follow`), and write performance characteristics.
- **Important symbols/config:**
  - `TestWriteLog` checks serialized records against expected `logdriver.LogEntry` (including attrs/tag and partial metadata).
  - `TestReadLog` reuses shared `loggertest.Reader` contract tests for tail/follow.
  - `BenchmarkLogWrite` benchmarks varied line sizes.
  - `copyLogMessage` guards against message pool reuse side effects during assertions.
- **Dependencies:** `protoio.NewUint32DelimitedReader` with big-endian length framing, `gotest.tools` assertions, `loggertest`.
- **Integration role:** Confirms this driver honors the common logging contract and its custom framing.
- **Risks/edge cases:** Tests depend on deterministic attr ordering (`label1`, `tag`); if ordering logic changes, deep equality expectations may fail.
- **Study notes:** Good map for expected wire format and newline/partial behavior assumptions around message lifecycle.

### `sources/virtualization-containers/moby/daemon/logger/local/read.go`
- **Purpose:** Implements read side: log streaming entrypoint, efficient tail reader, and robust incremental decoder for framed protobuf records.
- **Important symbols/config:**
  - `maxMsgLen=1e6` hard cap for decoded message payload size.
  - `ReadLogs` delegates to `logfile.ReadLogs`.
  - `getTailReader(...)` reverse-scans from file end using footer/header length checks to locate last `N` records.
  - `decoder` state machine fields: `buf`, `offset`, `nextMsgLen`, reusable `proto`.
  - `Decode()` decodes size header then entry body+trailing length; appends newline unless partial and not last segment.
  - `readRecord` retries `io.ReadFull` up to `maxDecodeRetry` for append-in-progress files.
- **Dependencies:** `loggerutils.SizeReaderAt` and decoder interface, `errdefs` for invalid/data-loss classification, protobuf `logdriver.LogEntry`.
- **Integration role:** Registered as decode/tail plumbing in `NewLogFile(...)`; enables `tail`, `follow`, and corruption detection.
- **Risks/edge cases:**
  - Tail scan is sensitive to framing corruption; returns data-loss errors on mismatch/short reads.
  - `maxDecodeRetry` loop may spin heavily under persistent partial writes.
  - `Decode` trusts header length (bounded by `maxMsgLen`) before unmarshalling.
- **Study notes:** The header+footer symmetry is used both for safety checks and reverse navigation; this is the core read-path invariant.

### `sources/virtualization-containers/moby/daemon/logger/local/read_test.go`
- **Purpose:** Validates decoder behavior for incomplete-on-disk records (common during concurrent append/follow scenarios).
- **Important symbols/config:**
  - `TestDecodeIncompleteRecord` iterates all split points of one encoded record.
  - Expects intermediate `io.EOF` when record is partial, then successful decode after remaining bytes are appended.
- **Dependencies:** Uses `marshal` from write path, raw file handles, and `gotest.tools` assertions.
- **Integration role:** Regression guard for decoder retry/offset logic (`readRecord` + `Decode` statefulness).
- **Risks/edge cases:** Exercises one-message reconstruction; does not cover multiple interleaved partial records or corruption.
- **Study notes:** Confirms intended append-tolerant semantics without data mutation (attrs and newline behavior checked).

### `sources/virtualization-containers/moby/daemon/logger/local/register.go`
- **Purpose:** Package init hook that registers local driver and option validator with global logger registry.
- **Important symbols/config:** `init()` calls `logger.RegisterLogDriver(Name, New)` and `logger.RegisterLogOptValidator(Name, ValidateLogOpt)`, panics on failure.
- **Dependencies:** `github.com/moby/moby/v2/daemon/logger` registry API.
- **Integration role:** Activation point; importing this package makes `"local"` driver available system-wide.
- **Risks/edge cases:** `panic` on duplicate/invalid registration turns misconfiguration into startup failure.
- **Study notes:** Minimal but critical wiring; without this file, implementation is inert.


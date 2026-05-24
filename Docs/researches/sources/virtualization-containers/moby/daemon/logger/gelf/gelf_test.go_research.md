# Research: sources/virtualization-containers/moby/daemon/logger/gelf/gelf_test.go

Source group: `group-032610-7d94c59113f2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/daemon/logger/gelf/gelf.go`

**Purpose**
Implements Docker/Moby GELF log driver: validates config, builds UDP/TCP GELF writers, enriches log events with container metadata, and forwards messages to Graylog-compatible endpoints.

**Important symbols / configuration**
- `const name = "gelf"`: driver identifier used for registration.
- `type gelfLogger`: runtime logger state (`writer`, `logger.Info`, resolved `hostname`, pre-marshaled `rawExtra` fields).
- `New(info logger.Info)`: entrypoint; parses `gelf-address`, resolves hostname, computes tag, gathers metadata/extra attrs, creates transport writer.
- `newGELFTCPWriter(address, info)`: configures TCP writer and optional:
  - `gelf-tcp-max-reconnect`
  - `gelf-tcp-reconnect-delay`
- `newGELFUDPWriter(address, info)`: configures UDP writer and optional:
  - `gelf-compression-type` (`gzip|zlib|none`)
  - `gelf-compression-level`
- `Log(msg *logger.Message)`: maps `stderr` to `LOG_ERR`, others to `LOG_INFO`; builds GELF 1.1 message; writes via `writer.WriteMessage`.
- `ValidateLogOpt(cfg)`: strict option whitelist + scheme-specific validation.
- `parseAddress(address)`: requires non-empty `tcp://host:port` or `udp://host:port`.

**Dependencies**
- External: `github.com/Graylog2/go-gelf/gelf` (transport + GELF message model).
- Internal Moby: `daemon/logger`, `daemon/logger/loggerutils`.
- Stdlib: `net/url`, `net`, `compress/flate`, `encoding/json`, `strconv`, `time`.

**Integration role**
Acts as the adapter between Moby’s generic logger pipeline and Graylog GELF endpoints. It normalizes container context into GELF extra fields (`_container_id`, `_image_name`, `_tag`, etc.) and enforces config correctness before runtime.

**Risks / edge cases**
- `New` has a `default` switch branch with TODO; if unexpected scheme slipped through, `gelfWriter` could remain nil (currently mitigated by `parseAddress` precheck).
- `gelf-tcp-reconnect-delay` is parsed as integer then cast directly to `time.Duration` (nanoseconds), which may be surprising if users expect seconds.
- `newGELFUDPWriter` accepts any integer compression level; stricter bounds are enforced in `ValidateLogOpt`, so bypassing validation path could allow odd values.
- `Log` drops empty lines silently.
- Error messages say “positive integer” while checks allow zero (`i < 0`).

**Study notes**
- `rawExtra` is pre-marshaled once in `New` for per-message efficiency.
- Timestamp conversion uses milliseconds-to-seconds float (`UnixNano()/1e6 / 1000`).
- `logger.PutMessage(msg)` is deferred only on successful log write path (`err == nil`).

---

### FILE: `sources/virtualization-containers/moby/daemon/logger/gelf/gelf_test.go`

**Purpose**
Linux-only tests validating address parsing, option validation rules, writer construction, and `New` initialization for both TCP and UDP.

**Important symbols / coverage**
- `TestParseAddress`: validates required scheme and allowed protocols.
- `TestTCPValidateLogOpt` / `TestUDPValidateLogOpt`: verifies scheme-specific option acceptance/rejection and required `gelf-address`.
- `TestNewGELFTCPWriter` / `TestNewGELFUDPWriter`: smoke tests writer creation and close.
- `TestNewTCP` / `TestNewUDP`: end-to-end constructor checks for both transports.

**Dependencies**
- Stdlib networking (`net`) for ephemeral listeners.
- Internal `logger.Info` for constructing config and container context.

**Integration role**
Locks down contract between daemon log options and GELF driver behavior; guards against regressions in config parsing and transport setup.

**Risks / gaps**
- No assertions on emitted GELF payload content (`RawExtra`, level mapping, timestamp format).
- No test for `Log()` behavior (empty lines, stderr severity, write failure handling).
- No explicit assertion for reconnect-delay unit semantics.
- Linux build tag limits coverage on non-Linux CI paths.

**Study notes**
- Tests intentionally use `127.0.0.1:0` to avoid fixed-port conflicts.
- Validation tests enforce common logger attrs pass-through (`env`, `labels`, `tag`).

---

### FILE: `sources/virtualization-containers/moby/daemon/logger/gelf/register.go`

**Purpose**
Registers GELF driver and its option validator at package init time.

**Important symbols**
- `init()`: calls:
  - `logger.RegisterLogDriver(name, New)`
  - `logger.RegisterLogOptValidator(name, ValidateLogOpt)`
  - panics on registration failure.

**Dependencies**
- Internal `daemon/logger` registration APIs.

**Integration role**
Makes the GELF backend discoverable by the daemon’s log-driver registry without explicit runtime wiring.

**Risks / notes**
- Uses `panic` in `init`; failures are fail-fast during process startup/package load.
- Relies on global side-effect import pattern common to Moby log drivers.


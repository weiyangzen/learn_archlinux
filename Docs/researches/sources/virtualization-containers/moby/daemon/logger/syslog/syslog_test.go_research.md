# Research: sources/virtualization-containers/moby/daemon/logger/syslog/syslog_test.go

Source group: `group-032624-539e28cc76cc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/logger/syslog/register.go`
- **Purpose:** Registers the `syslog` log driver and its option validator at package init time.
- **Important symbols/config:**
  - `init()`: calls `logger.RegisterLogDriver(name, New)` and `logger.RegisterLogOptValidator(name, ValidateLogOpt)`.
  - `name` is resolved from `syslog.go` (`"syslog"`).
- **Dependencies:** `github.com/moby/moby/v2/daemon/logger` registration APIs.
- **Integration role:** Makes the driver discoverable by Moby’s logger subsystem without explicit wiring elsewhere.
- **Risks:** Uses `panic(err)` on registration failure, so duplicate/invalid registration is a daemon-start fatal path.
- **Study notes:** This file is pure lifecycle wiring; behavior is defined in `New`/`ValidateLogOpt` in `syslog.go`.

### `sources/virtualization-containers/moby/daemon/logger/syslog/syslog.go`
- **Purpose:** Implements Moby’s syslog log driver, including connection setup, formatting/framing, TLS handling, option validation, and message emission.
- **Important symbols/config:**
  - Constants: `name="syslog"`, `secureProto="tcp+tls"`, `defaultPort="514"`.
  - `facilities` map: string facility names to `srslog.Priority`.
  - `syslogger` struct: wraps `*syslog.Writer`.
  - `New(info logger.Info)`: parses tag/address/facility/format, creates writer (`Dial` or `DialWithTLSConfig`), sets formatter/framer.
  - `Log(msg *logger.Message)`: skips empty lines; routes `stderr` to `Err`, others to `Info`; returns message buffer via `logger.PutMessage` only on success.
  - `ValidateLogOpt(cfg)`: allowlist-based key validation plus semantic checks via `parseAddress`, `parseFacility`, `parseLogFormat`.
  - `parseAddress`: supports `unix`, `unixgram`, `udp`, `tcp`, `tcp+tls`; validates unix path exists; defaults missing TCP/UDP port to `514`.
  - `parseFacility`: accepts known names or integer `0..23` (shifted to syslog facility bits), defaults to `LOG_DAEMON`.
  - `parseTLSConfig`: builds client TLS from `syslog-tls-*` keys plus `syslog-tls-skip-verify` presence.
  - `parseLogFormat`: supports `""`, `rfc3164`, `rfc5424`, `rfc5424micro`; TLS path for RFC5424 variants switches framer to RFC5425 length-prefix framing.
  - Custom formatters: `rfc5424formatterWithAppNameAsTag`, `rfc5424microformatterWithAppNameAsTag` set app-name/tag consistently.
- **Dependencies:**
  - External: `github.com/RackSec/srslog`, `github.com/docker/go-connections/tlsconfig`.
  - Internal: `daemon/logger`, `daemon/logger/loggerutils`.
  - Stdlib: `net/url`, `net`, `crypto/tls`, `time`, `os`, etc.
- **Integration role:** Serves as the concrete backend used when containers are configured with `--log-driver=syslog`; bridges container log messages to local/remote syslog endpoints.
- **Risks:**
  - `syslog-tls-skip-verify` is enabled by key presence, not strict boolean parsing.
  - `unix`/`unixgram` validation requires path existence at validation time; runtime environment differences may fail later.
  - Error check in `parseAddress` depends on matching `"missing port in address"` text.
  - Logging path only distinguishes `stderr` vs non-`stderr`; no severity mapping beyond that.
- **Study notes:** Key behavior hinge is format/protocol coupling (`tcp+tls` + RFC5425 framing), and strict option allowlisting in `ValidateLogOpt`.

### `sources/virtualization-containers/moby/daemon/logger/syslog/syslog_test.go`
- **Purpose:** Unit tests for option/format/address/facility validation and protocol-format behavior.
- **Important symbols/config:**
  - `functionMatches`: compares function pointers for formatter/framer assertions.
  - `TestParseLogFormat`: verifies formatter/framer combinations for `rfc5424`, `rfc5424micro`, `rfc3164`, empty, and invalid format.
  - `TestValidateLogOptEmpty`: empty config accepted.
  - `TestValidateSyslogAddress`: table-driven checks for malformed schemes, unix socket path validation, default valid TCP/UDP URIs; OS-specific skips for Windows.
  - `TestParseAddressDefaultPort`: confirms default port `514`.
  - `TestValidateSyslogFacility` and `TestValidateLogOptSyslogFormat`: reject invalid facility/format.
  - `TestValidateLogOpt`: accepts supported keys (including common logger attrs), rejects unknown key.
- **Dependencies:** Go `testing` stack + `srslog` + Moby logger constants.
- **Integration role:** Regression protection for config parsing/validation contract and format/framing selection logic.
- **Risks/gaps:**
  - No direct test of `New`, TLS config construction, or live writer dialing behavior.
  - No tests for numeric facility edge boundaries (`0`, `23`, out-of-range).
  - No tests for `Log` method semantics (`stderr` routing, empty line behavior, message release on success).
- **Study notes:** Tests focus on deterministic parsing/validation, not networked syslog I/O; this is strong for config safety but light on runtime integration paths.


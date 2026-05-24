# Research: sources/virtualization-containers/moby/daemon/logger/splunk/splunkhecmock_test.go

Source group: `group-032623-498303dfa160`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/daemon/logger/splunk/register.go`
- **Purpose:** Wires the Splunk log driver into Moby’s logger subsystem at package init time.
- **Important symbols/config:** `driverName` (from `splunk.go`), `logger.RegisterLogDriver(driverName, New)`, `logger.RegisterLogOptValidator(driverName, ValidateLogOpt)`.
- **Dependencies:** `github.com/moby/moby/v2/daemon/logger`.
- **Integration role:** Entry point that makes `--log-driver=splunk` usable and ensures Splunk-specific log opts are validated by daemon config plumbing.
- **Risks:** `panic(err)` on registration failure causes hard startup failure; acceptable for duplicate/invalid registration detection but operationally strict.
- **Study notes:** Registration is side-effect based (`init`), so package import paths in daemon startup determine availability.

### `sources/virtualization-containers/moby/daemon/logger/splunk/splunk.go`
- **Purpose:** Full Splunk HEC logging driver implementation with format handling, batching, retry/buffer behavior, TLS/proxy setup, and graceful close.
- **Important symbols/config:**
  - Driver/opts keys: `splunk-url`, `splunk-token`, `splunk-format`, `splunk-gzip`, `splunk-gzip-level`, `splunk-verify-connection`, TLS options, index ack option.
  - Formats: `inline`, `json`, `raw` via `splunkLoggerInline`, `splunkLoggerJSON`, `splunkLoggerRaw`.
  - Runtime tuning via env vars: `SPLUNK_LOGGING_DRIVER_POST_MESSAGES_FREQUENCY`, `_BATCH_SIZE`, `_BUFFER_MAX`, `_CHANNEL_SIZE`.
  - Core flow: `New` -> `queueMessageAsync` -> background `worker` -> `postMessages` -> `tryPostMessages`.
- **Dependencies:** Go stdlib (`http`, `tls`, `gzip`, `context`, `sync`, etc.), `containerd/log`, `google/uuid`, Moby `logger`, `loggerutils`, `pools`.
- **Integration role:** Converts container log frames into Splunk HEC event payloads and ships them asynchronously while preserving daemon-side backpressure/close semantics.
- **Risks:**
  - TLS hardening gap explicitly noted (`FIXME` for minimum TLS version).
  - `queueMessageAsync` can block when channel is full; throughput depends heavily on env tuning and endpoint health.
  - Failed delivery can drop oldest buffered messages when `bufferMaximum` threshold is hit (intentional loss policy).
  - `raw` mode silently drops whitespace-only lines.
  - `verifySplunkConnection` uses `OPTIONS` and requires 200; nonstandard HEC/proxy behavior could reject startup.
  - `batchSendTimeout` is package var (mutable in tests), so behavior depends on global state.
- **Study notes:**
  - Message time is formatted as float seconds from nanoseconds (`"%f"`), matching Splunk epoch expectations.
  - Batched request body is concatenated JSON objects (no array/newline framing), and mock parser validates that contract.
  - `Close` waits on condition variable until worker flush/exit, preventing message loss at shutdown when possible.

### `sources/virtualization-containers/moby/daemon/logger/splunk/splunk_test.go`
- **Purpose:** End-to-end behavioral tests for config validation, format encoding, batching/frequency tuning, failure/recovery, buffering policy, close semantics, and deadlock prevention.
- **Important symbols/config tested:**
  - Required config enforcement (`splunk-url`, `splunk-token`), unknown opt rejection.
  - Default behavior and format variants (`inline`, `json`, `raw`), including tag/label/env attribute injection.
  - Env-driven advanced options (`post frequency`, `batch size`, `buffer max`, `channel size`).
  - Verification toggle (`splunk-verify-connection`) and retry behavior during server outage.
  - Deadlock regression (`TestDeadlockOnBlockedEndpoint`) with forced request blocking and close timeout path.
- **Dependencies:** `testing`, `gotest.tools/v3/assert`, stdlib timing/http/runtime, and local HEC mock.
- **Integration role:** Serves as executable spec for expected daemon-driver semantics under normal and pathological network conditions.
- **Risks/gaps:**
  - Timing-sensitive tests (`TestFrequency`) include OS-specific tolerance; still potentially flaky under heavy CI load.
  - Global `batchSendTimeout` mutation in test can leak if tests run in parallel (these tests appear serial but global state is a caveat).
  - Assertions rely on exact request counts; scheduler variance can affect fragile expectations.
- **Study notes:** The suite clearly documents intended loss policy when buffer overflows and confirms `Close()` should not hang even when endpoint is blocked/down.

### `sources/virtualization-containers/moby/daemon/logger/splunk/splunkhecmock_test.go`
- **Purpose:** In-process mock Splunk HEC server used by tests to validate request method/path/headers/compression and capture decoded events.
- **Important symbols/config:**
  - `HTTPEventCollectorMock` fields: `simulateServerError`, `blockingCtx`, `connectionVerified`, `gzipEnabled`, `messages`, `numOfRequests`.
  - Control helpers: `simulateErr`, `withBlock`, `URL`, `Serve`, `Close`.
  - Event helpers: `EventAsString`, `EventAsMap`.
- **Dependencies:** stdlib `net/http`, `net`, `gzip`, `encoding/json`, `sync`, `context`, `testing`.
- **Integration role:** Provides deterministic local endpoint for driver tests, including forced failures and blocked handlers.
- **Risks:**
  - JSON message splitting logic assumes concatenated objects with `}{` boundaries; would break for alternate framing.
  - `numOfRequests++` is not mutex-protected (tests are typically single-threaded around assertions, but handler is concurrent-capable).
  - Blocking path waits on `blockingCtx.Done()` and can stall handlers indefinitely if not canceled (intentional for deadlock testing).
- **Study notes:** Mock enforces strict path `/services/collector/event/1.0` and authorization header format, so tests verify protocol contract, not just payload shape.


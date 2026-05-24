# Research: sources/virtualization-containers/moby/integration/plugin/logging/logging_linux_test.go

Source group: `group-032748-f1b68555e97b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `helpers_test.go`
- **Purpose:** Test helper layer for logging-plugin integration tests: builds plugin binaries on demand, configures plugin socket/capabilities, and creates plugins via test fixture APIs.
- **Important symbols/config:**
  - `pluginBuildLock`: global per-name lock (`locker.New`) to prevent concurrent duplicate `go build`.
  - `ensurePlugin(t, name)`: checks `$GOPATH/bin/<name>` first, otherwise builds `./cmd/<name>` with `CGO_ENABLED=0`, `GO111MODULE=off`.
  - `withSockPath("plugin.sock")`: forces plugin socket name.
  - `createPlugin(...)`: composes options (`withSockPath`, `plugin.WithBinary`) then calls `plugin.Create`.
  - `asLogDriver`: injects plugin capability `{Capability: "logdriver", Prefix: "docker", Version: "1.0"}`.
- **Dependencies:** stdlib (`os`, `exec`, `filepath`, `context`), `github.com/moby/locker`, Moby plugin fixture package, plugin capability types, `gotest.tools/assert`, `pkg/errors`.
- **Integration role:** Shared setup primitives used by all tests in this package; centralizes plugin binary build/install behavior and capability wiring.
- **Risks:** Assumes `GOPATH` and `go` tool availability; forces GOPATH/non-module build mode; cache location `$GOPATH/bin` may hide stale binaries between runs.
- **Study notes:** If tests fail before runtime assertions, inspect plugin build path/env first and verify expected test plugin sources under `cmd/<name>` exist.

## `logging_linux_test.go`
- **Purpose:** Verifies daemon/container logging path remains healthy after a logging plugin crashes (`close_on_start` plugin).
- **Important symbols/config:**
  - `TestContinueAfterPluginCrash`.
  - Daemon flags: `--iptables=false --ip6tables=false --init`.
  - Plugin enable timeout: `30s` (wrapped in `60s` context).
  - Container runs infinite loop emitting `hello`.
  - Reads 5 lines via attached stdout to confirm continued output.
  - Scans daemon log to assert no `"broken pipe"` text.
- **Dependencies:** Moby daemon harness, Docker client API, container test helper, stdlib `bufio/os/strings/time`, gotest `assert`/`skip`.
- **Integration role:** Regression-style end-to-end resilience test across plugin manager, logger pipeline, container runtime I/O, and daemon error handling.
- **Risks:** Log-file string scan is acknowledged as hacky and brittle; sensitive to logging format changes and false positives/negatives.
- **Study notes:** Good reference for crash-recovery expectations; if flaky, examine attach timing and daemon log flush timing.

## `main_test.go`
- **Purpose:** Package-wide test bootstrap for environment/tracing setup and image prerequisites.
- **Important symbols/config:**
  - Globals: `testEnv *environment.Execution`, `baseContext context.Context`.
  - `TestMain`: configures tracing, creates execution environment, ensures frozen Linux images, prints env, runs tests, exits with test code.
  - Uses OpenTelemetry span/status for setup failures and non-zero test exit.
- **Dependencies:** `internal/testutil`, `internal/testutil/environment`, `go.opentelemetry.io/otel` + `codes`.
- **Integration role:** Foundational harness consumed implicitly by all package tests (`testEnv`, `baseContext` are shared).
- **Risks:** Hard `panic` on environment setup failures; Linux-image prerequisite may block portability.
- **Study notes:** When adding tests, reuse `baseContext` + `testutil.StartSpan`; keep assumptions aligned with `EnsureFrozenImagesLinux`.

## `read_test.go`
- **Purpose:** Confirms `docker logs` behavior with log plugin lacking read capability, under daemon cache on/off modes.
- **Important symbols/config:**
  - `TestReadPluginNoRead` (skips Windows due to Unix socket requirement).
  - Uses plugin binary `"discard"` as logdriver, then restarts daemon with varying `--log-opt=cache-disabled=...`.
  - Table cases:
    - default => logs expected.
    - cache disabled => logs not supported/should error.
    - cache explicitly enabled => logs expected.
  - Reads logs via `ContainerLogs` + `stdcopy.StdCopy`, expects `hello world`.
- **Dependencies:** Docker API container types/client, Moby daemon harness, container wait helper (`IsStopped`), gotest `assert`/`poll`.
- **Integration role:** Validates interplay between plugin capabilities and daemon-side log caching fallback.
- **Risks:** Assertion style (`assert.Assert(t, err)` / `assert.Check(t, err)`) is non-obvious and worth verifying against gotest semantics; daemon restarts inside subtests can introduce timing flakiness.
- **Study notes:** Useful for understanding that log readability can come from daemon cache even if plugin itself cannot read.

## `validation_test.go`
- **Purpose:** Regression test for issue #35553: daemon should start when default log driver is a plugin and log options are set.
- **Important symbols/config:**
  - Build tag `!windows`.
  - `TestDaemonStartWithLogOpt`.
  - Starts daemon, installs/enables `"dummy"` plugin as logdriver, restarts daemon with `--log-driver=test --log-opt=foo=bar`.
  - Remote-daemon and Windows conditions are skipped.
- **Dependencies:** Moby daemon harness, Docker client plugin APIs, gotest `assert`/`skip`, `testutil`.
- **Integration role:** Startup-path validation across daemon config parsing + plugin availability.
- **Risks:** Does not assert post-start functional logging, only startup success; depends on local daemon control (not remote).
- **Study notes:** Keep as guardrail when touching daemon startup config, plugin init sequence, or log-driver option validation.


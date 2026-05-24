# Research: sources/virtualization-containers/moby/integration/plugin/volumes/helpers_test.go

Source group: `group-032752-527901157fb9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/integration/plugin/volumes/helpers_test.go`

**Purpose**
- Test helper utilities for plugin-volume integration tests: build/find test plugin binaries, compose plugin config options, and create plugins with timeout handling.

**Important symbols / configuration**
- `pluginBuildLock` (`locker.New()`): per-plugin-name lock to prevent concurrent `go build` races across parallel tests.
- `ensurePlugin(t, name) string`:
  - Resolves binary at `$GOPATH/bin/<name>` (fallback GOPATH `/go`).
  - Builds `./cmd/<name>` if missing using `go build -o <installPath>`.
  - Forces `CGO_ENABLED=0`, `GO111MODULE=off`.
- `withSockPath(name)`:
  - Sets `cfg.Interface.Socket`; `createPlugin` hardcodes `"plugin.sock"`.
- `createPlugin(...)`:
  - Ensures binary, appends socket + binary options, wraps create with `context.WithTimeout(..., 60s)`, asserts success.
- `asVolumeDriver(cfg)`:
  - Declares plugin capability `volumedriver` with Docker prefix/version `1.0`.

**Dependencies**
- Internal fixtures: `internal/testutil/fixtures/plugin` (`Config`, `Create`, opts, client abstraction).
- API type: `api/types/plugin` capability structs.
- External helpers: `github.com/moby/locker`, `gotest.tools/assert`, `github.com/pkg/errors`.

**Integration role**
- Shared helper layer used by volume plugin integration tests (e.g., mounts test) to standardize plugin creation and capability wiring.

**Risks / caveats**
- Build assumptions are legacy-sensitive: `GO111MODULE=off` and GOPATH layout may fail in module-only environments.
- `exec.LookPath("go")` and local toolchain availability are hard requirements.
- Global install path (`$GOPATH/bin`) can leak state across runs; lock avoids races but not stale binaries.

**Study notes**
- Focus on how test fixtures model plugin lifecycle via Docker API.
- Verify whether newer test infra still expects GOPATH-based plugin binaries or supports module-aware builds.

---

## FILE: `sources/virtualization-containers/moby/integration/plugin/volumes/main_test.go`

**Purpose**
- Suite bootstrap for volume-plugin integration tests: tracing setup, environment detection, image preconditions, and process exit control.

**Important symbols / configuration**
- Globals: `testEnv *environment.Execution`, `baseContext context.Context`.
- `TestMain(m *testing.M)` flow:
  - `testutil.ConfigureTracing()` -> `shutdown` callback.
  - Starts OTel span `"integration/plugin/volume.TestMain"`.
  - Initializes `environment.New(ctx)` and `environment.EnsureFrozenImagesLinux(ctx, testEnv)`.
  - Prints environment, runs tests, marks span error on non-zero exit, calls shutdown, exits with `os.Exit(code)`.

**Dependencies**
- Internal: `internal/testutil`, `internal/testutil/environment`.
- Observability: `go.opentelemetry.io/otel`, `codes`.

**Integration role**
- Provides shared `baseContext` and `testEnv` consumed by individual tests (`skip` decisions, span parenting, daemon constraints).

**Risks / caveats**
- Failures during env setup panic (intentional hard-stop) rather than test skip.
- Linux frozen-image precondition may limit portability of this suite.
- Explicit `os.Exit` means deferred cleanup in `TestMain` after `m.Run` scope must be handled manually (done for tracing).

**Study notes**
- `testEnv` fields are central for skip logic across this package.
- OTel instrumentation is integrated at suite level, useful for debugging CI flakiness.

---

## FILE: `sources/virtualization-containers/moby/integration/plugin/volumes/mounts_test.go`

**Purpose**
- Regression test for plugin mount ordering issue (reference comment: `#36698`), specifically involving `/dev` bind mounts.

**Important symbols / configuration**
- `TestPluginWithDevMounts`:
  - Skips for remote daemon, Windows, rootless.
  - Starts isolated daemon with `--iptables=false --ip6tables=false`.
  - Creates temp host dir and plugin alias `"test"` using binary `"dummy"`.
  - Plugin config includes three bind mounts:
    - `/` -> `/host` (`rbind`)
    - `/dev` -> `/dev` (`rbind`)
    - `<tempdir>` -> `/etc/foo` (`rbind`)
  - Additional config: `PropagatedMount="/propagated"`, host network, `IpcHost=true`.
  - Enables plugin (`Timeout: 30`), inspects enabled state, removes plugin forcibly on defer.

**Dependencies**
- Docker client and daemon test harness: `client`, `internal/testutil/daemon`.
- Shared helpers from same package: `createPlugin`, `asVolumeDriver`.
- Fixture config type: `internal/testutil/fixtures/plugin`.
- Assertions/skips: `gotest.tools/assert`, `gotest.tools/skip`.

**Integration role**
- End-to-end validation across daemon startup, plugin creation, enablement, and inspection; ensures mount sorting/handling in daemon does not break plugin activation.

**Risks / caveats**
- Environment-heavy: requires privileged local daemon behavior unavailable in rootless/remote/Windows contexts.
- Potential flakiness from daemon startup timing and plugin runtime readiness.
- Cleanup asserts on remove errors only with `assert.Check`, so failures may be non-fatal noise if plugin state is already bad.

**Study notes**
- Regression intent is mount-order correctness, but assertion checks only final enabled state; deeper validation (effective mount layout) is indirect.
- Worth tracing daemon-side mount normalization path for stronger causal linkage to issue `#36698`.


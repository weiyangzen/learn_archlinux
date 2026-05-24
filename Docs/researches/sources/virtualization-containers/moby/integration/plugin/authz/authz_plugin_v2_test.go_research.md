# Research: sources/virtualization-containers/moby/integration/plugin/authz/authz_plugin_v2_test.go

Source group: `group-032746-edd874457c1d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/integration/plugin/authz/authz_plugin_test.go`
- **Purpose:** End-to-end integration tests for Docker authz plugin behavior (request-phase allow/deny/error, response-phase allow/deny/error, event stream, TLS user identity propagation, duplicate plugin flag handling, image load/import/export and copy APIs).
- **Important symbols/config:**
  - `authorizationController` (`ctrl`) is global mutable test control/state: expected plugin responses, version call counters, recorded URIs, observed users.
  - `testAuthZPlugin`, `unauthorizedMessage`, `errorMessage`, `serverVersionAPI`.
  - `setupTestV1()` writes `/etc/docker/plugins/authzplugin.spec` pointing to test HTTP server URL.
  - `alwaysAllowed` + `isAllowed()` ensures infra endpoints (`/_ping`, `/info`) are not blocked.
- **Dependencies:** Moby integration harness (`daemon` via global `d` from `main_test.go`), `client.APIClient`, container helper, `go-archive` for tar/copy flows, `go-connections/sockets` for direct Unix-socket HTTP.
- **Integration role:** Validates daemon-authz plugin contract across both high-level client calls and raw HTTP paths, including error formatting and HTTP status behavior (`403` on deny).
- **Risks/fragility:**
  - Global `ctrl` state would be unsafe under parallel tests (`t.Parallel` not used).
  - Touches `/etc/docker/plugins`; environment/permissions assumptions are strong.
  - Event-stream test can flake on timing (`30s` timeout, async stream EOF handling).
  - `latest` behavior isn’t involved here, but daemon/client error strings are tightly asserted and can break on wording changes.
- **Study notes:** Start with `setupTestV1` and the `ctrl` lifecycle, then map each test to `AuthZReq`/`AuthZRes` counters and URI recording to understand what phase is being exercised.

## `sources/virtualization-containers/moby/integration/plugin/authz/authz_plugin_v2_test.go`
- **Purpose:** Tests authz **plugin v2** distribution/runtime behavior (install from registry, daemon startup with plugin, disable flow, failure modes for bad/nonexistent plugins).
- **Important symbols/config:**
  - Plugin refs: `riyaz/authz-no-volume-plugin:latest`, `riyaz/authz-plugin-bad-manifest`, nonexistent ref.
  - `setupTestV2()` gates on non-Windows + Docker Hub connectivity; starts daemon once.
  - `pluginInstallGrantAllPermissions()` installs and fully drains response stream to synchronize completion.
- **Dependencies:** Docker Hub access, amd64-only skips, daemon restart semantics, plugin lifecycle APIs (`PluginInstall`, `PluginDisable`), volume APIs for blocked-operation checks.
- **Integration role:** Covers operational lifecycle beyond request/response mock server tests: real plugin artifact install, daemon restart with `--authorization-plugin`, and runtime disable recovery.
- **Risks/fragility:**
  - Uses `:latest` tag, so remote behavior may drift over time.
  - External network/registry dependency increases flake potential.
  - Architecture gating (`NotAmd64`) narrows coverage footprint.
- **Study notes:** Compare this file with `authz_plugin_test.go`: v1 tests protocol semantics via local fake plugin server; v2 tests plugin packaging/distribution and daemon boot-time integration.

## `sources/virtualization-containers/moby/integration/plugin/authz/main_test.go`
- **Purpose:** Shared suite bootstrap for authz integration tests; spins test daemon context and in-process mock authz plugin HTTP server implementing plugin RPC endpoints.
- **Important symbols/config:**
  - Globals: `testEnv`, `d`, `server`, `baseContext`.
  - `TestMain()` sets tracing, environment setup, frozen Linux images, suite setup/teardown.
  - `setupSuite()` handlers:
    - `/Plugin.Activate` returns `authorization.AuthZApiImplements`.
    - `/AuthZPlugin.AuthZReq` and `/AuthZPlugin.AuthZRes` decode auth request, enforce header/body policies, increment counters, return `ctrl`-driven response.
  - `assertAuthHeaders()` rejects auth/registry headers.
  - `assertBody()` allows body only for text/json content-types (or auth endpoint empty-body rule).
- **Dependencies:** Moby testutil/environment/daemon packages, plugin manifest/authz API structs, OpenTelemetry HTTP instrumentation.
- **Integration role:** Central test fake-plugin implementation that all authz tests depend on; effectively the authoritative “simulated plugin” contract in this suite.
- **Risks/fragility:**
  - Heavy global state coupling to `ctrl` from other files.
  - Panic-based assertion style in handlers aborts request handling hard.
  - `assertBody()` condition uses mixed `&&`/`||`; logic permits `application/json` regardless header key due precedence, which may be intentional but is subtle.
- **Study notes:** Read this file first when analyzing failures in other authz tests; most behavior is driven by these handlers, not by per-test code.

## `sources/virtualization-containers/moby/integration/plugin/authz/main_windows_test.go`
- **Purpose:** Windows stub file keeping package presence without Linux-only test bodies.
- **Important symbols/config:** No symbols; only `package authz`.
- **Dependencies:** None.
- **Integration role:** Works with `//go:build !windows` on other files so Windows builds/tests don’t include unsupported authz integration tests.
- **Risks:** None significant; purely structural.
- **Study notes:** This indicates intentional platform exclusion rather than missing implementation.


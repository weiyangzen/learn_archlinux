# Research: sources/virtualization-containers/podman/hack/podman-registry-go/registry_test.go

Source group: `group-034633-3f6e178dbc87`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/hack/podman-registry-go/registry.go`

**Purpose**
- Thin Go wrapper around the `podman-registry` helper binary to start/stop a local test registry and return runtime connection/auth metadata.

**Important symbols / configuration**
- Constants: `ImageKey`, `UserKey`, `PassKey`, `PortKey` map expected output env-style keys.
- Global `binary` (default `"podman-registry"`) controls invoked helper path/name.
- `Registry` fields: `Image`, `User`, `Password`, `Port`, internal `running`.
- `Options`: `PodmanPath`, `PodmanArgs`, `Image` customize how helper calls Podman.
- `StartWithOptions(options *Options)`:
  - Builds helper args (`-i <image>` optional, then `start`).
  - Builds `PODMAN` command string from path+args and sets process env var `PODMAN`.
  - Executes helper via `utils.ExecCmd`.
  - Parses newline-delimited `KEY="VALUE"` output into `Registry`.
  - Enforces all 4 required keys.
- `(*Registry).Stop()`:
  - Idempotent stop via `utils.ExecCmd(binary, "-P", r.Port, "stop")`.
  - Uses `running` guard.

**Dependencies**
- Stdlib: `fmt`, `os`, `strings`.
- External: `github.com/sirupsen/logrus` (unexpected key logging), `go.podman.io/podman/v6/utils` (`ExecCmd`).

**Integration role**
- Utility layer for Podman integration/e2e testing; likely used by test harnesses that need ephemeral authenticated registries without manually managing container lifecycle.

**Risks / edge cases**
- Global mutable state (`binary`) and process env mutation (`PODMAN`) are not concurrency-safe.
- Output parser uses `strings.Split(s, "=")` (not `SplitN`), so values containing `=` would break format validation.
- Unknown keys are only logged, not rejected.
- `Stop()` depends only on stored port; stale/colliding port could target wrong registry instance.

**Study notes**
- This package assumes a strict contract with the external `podman-registry` script/binary.
- `running` is in-memory state only; no reconciliation if process exits externally.
- Good candidate for future hardening: env handling via scoped command env, `SplitN(2)`, and optional strict key validation.

---

## FILE: `sources/virtualization-containers/podman/hack/podman-registry-go/registry_test.go`

**Purpose**
- Integration-style test validating that multiple registries can start and stop, and stop is idempotent.

**Important symbols / configuration**
- Overrides global `binary` to `../podman-registry` for test-local helper resolution.
- Uses `Options{PodmanPath: "../../bin/podman"}` to force specific Podman binary.
- Starts 3 registries (`for range 3`) and validates non-empty `Image/User/Password/Port`.
- Aggregates failures with `multierror` rather than failing at first error.
- Stops each registry twice to validate idempotency of `Stop()`.

**Dependencies**
- `testing`
- `github.com/hashicorp/go-multierror`
- `github.com/stretchr/testify/assert`, `require`

**Integration role**
- Verifies the wrapper against real helper behavior and Podman binary layout expected in repo build/test environment.

**Risks / limitations**
- Mutating package-global `binary` can interfere with parallel tests.
- Assumes relative paths (`../podman-registry`, `../../bin/podman`) exist; brittle outside expected repo build context.
- No `t.Parallel()` (likely intentional due to shared global/env side effects).
- Only checks non-empty outputs, not semantic validity (e.g., reachable port, usable credentials).

**Study notes**
- Test confirms lifecycle contract and idempotent stop behavior, but is environment-dependent and closer to integration than pure unit testing.
- If expanding coverage, add failure-path tests (malformed helper output, missing keys, helper command failures).


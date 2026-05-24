# Research: sources/virtualization-containers/moby/vendor/gotest.tools/v3/internal/cleanup/cleanup.go

Source group: `group-034537-84cfcfcdf35b`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/gotest.tools/v3/internal/cleanup/cleanup.go`

**Purpose**
- Provides a compatibility shim for registering test cleanup callbacks across different test contexts.
- Bridges Go 1.14+ `testing.TB.Cleanup()` and older/custom gotest.tools mechanisms.
- Supports opt-out via environment variable for cases where cleanup must be disabled.

**Important symbols / configuration**
- `cleanupT` interface: requires `Cleanup(func())` (Go 1.14+ style).
- `addCleanupT` interface: requires `AddCleanup(func())` (legacy/custom, noted as `gotest.tools/x/subtest.TestContext`).
- `logT` interface: requires `Log(...interface{})`; minimal base required by exported API.
- `helperT` interface: optional `Helper()` call for better test failure attribution.
- `var noCleanup`: computed at package init from `TEST_NOCLEANUP`; enabled only when lowercased value equals `"true"`.
- `func Cleanup(t logT, f func())`:
  1. Calls `Helper()` if available.
  2. If `noCleanup`, logs skip message and returns.
  3. Prefers `Cleanup(f)` if available.
  4. Falls back to `AddCleanup(f)` if available.
  5. Otherwise silently does nothing.

**Dependencies**
- Standard library only: `os` (env var read), `strings` (case-normalization).
- No direct `testing` import; behavior is interface-driven/dynamic type assertion.

**Integration role**
- Internal vendored utility used by test helpers to register deferred resource teardown without hard-binding to a specific test type.
- Keeps shared test utilities portable across Go versions and gotest.tools contexts.

**Risks / edge cases**
- `noCleanup` is read once at init; runtime changes to `TEST_NOCLEANUP` are ignored.
- Only exact `"true"` (case-insensitive) disables cleanup; values like `1`, `yes` won’t.
- If `t` implements neither cleanup interface, cleanup is dropped silently (possible leak in tests).
- Logging on skip assumes `t.Log` is safe/desired in all callers.

**Study notes**
- Pattern demonstrates interface-probing as version/feature detection.
- Precedence is explicit: native `Cleanup` over legacy `AddCleanup`.
- Good example of backward-compatible internal API design with minimal coupling.


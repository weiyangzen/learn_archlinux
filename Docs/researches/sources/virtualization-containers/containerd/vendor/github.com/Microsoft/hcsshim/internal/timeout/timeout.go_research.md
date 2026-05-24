# Research: sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/timeout/timeout.go

Source group: `group-028679-27fbc4189446`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/vendor/github.com/Microsoft/hcsshim/internal/timeout/timeout.go`

**Purpose**
- Centralizes operation timeout defaults for `hcsshim` internals and exposes them as package-level variables.
- Allows runtime override via environment variables, parsed once during package `init()`.

**Important Symbols / Configuration**
- `defaultTimeout = 4 * time.Minute`: baseline for most operations.
- `defaultTimeoutTestdRetry = 5 * time.Second`: special short retry timeout.
- Exported timeout vars (all `time.Duration`):  
  `SystemCreate`, `SystemStart`, `SystemPause`, `SystemResume`, `SystemSave`, `SyscallWatcher`, `Tar2VHD`, `ExternalCommandToStart`, `ExternalCommandToComplete`, `TestDRetryLoop`, `GCSConnectionTimeout`.
- `GCSConnectionTimeout` has a distinct default (`2 * time.Minute`) from the 4-minute baseline.
- Env var mapping in `init()`:
  - `HCSSHIM_TIMEOUT_SYSTEMCREATE`
  - `HCSSHIM_TIMEOUT_SYSTEMSTART`
  - `HCSSHIM_TIMEOUT_SYSTEMPAUSE`
  - `HCSSHIM_TIMEOUT_SYSTEMRESUME`
  - `HCSSHIM_TIMEOUT_SYSTEMSAVE`
  - `HCSSHIM_TIMEOUT_SYSCALLWATCHER`
  - `HCSSHIM_TIMEOUT_TAR2VHD`
  - `HCSSHIM_TIMEOUT_EXTERNALCOMMANDSTART`
  - `HCSSHIM_TIMEOUT_EXTERNALCOMMANDCOMPLETE`
  - `HCSSHIM_TIMEOUT_TESTDRETRYLOOP`
  - `HCSSHIM_TIMEOUT_GCSCONNECTION`

**Dependencies**
- Standard library only: `os` (env reads), `strconv` (int parsing), `time` (durations).

**Integration Role**
- Acts as shared timeout configuration consumed by other `hcsshim` components (compute-system lifecycle, external command handling, LCOW disk retry, GCS connection setup).
- Since this file is under `vendor/.../hcsshim/internal/timeout`, containerd’s vendored `hcsshim` behavior inherits these defaults/overrides.

**Risks / Edge Cases**
- Env format is integer seconds only (`strconv.Atoi`); duration strings like `30s` are ignored.
- Non-numeric, zero, or negative values silently fall back to defaults (no warning/logging).
- Global mutable package variables can be changed by other code after init, which may create non-obvious runtime behavior.
- Configuration is loaded at process startup (`init()`); later env changes have no effect.

**Study Notes**
- When diagnosing timeout-related behavior, first check these env vars and ensure values are positive integers in seconds.
- Distinguish `SystemStart` vs `GCSConnectionTimeout`; comments indicate different phases of UVM startup.
- For tests, deterministic behavior may require explicitly setting or resetting these exported globals.


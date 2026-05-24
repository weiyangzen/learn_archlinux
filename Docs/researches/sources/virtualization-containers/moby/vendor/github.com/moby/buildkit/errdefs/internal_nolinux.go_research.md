# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/errdefs/internal_nolinux.go

Source group: `group-033557-743577c95b6c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/errdefs/internal.go`

### Purpose
Defines BuildKit’s “internal/system error” classification wrapper and detection helpers, including a sub-classification for resource-exhaustion conditions inferred from `syscall.Errno`.

### Important symbols / configuration
- `type internalError struct { error }`
  - Wraps an underlying error while preserving unwrapping.
- `func (internalError) System() {}`
  - Marker method used for type-based classification.
- `func (err internalError) Unwrap() error`
  - Enables `errors.As`/`errors.Is` traversal.
- `type system interface { System() }`
  - Marker interface for “internal/system” errors.
- `func Internal(err error) error`
  - Nil-safe wrapper constructor.
- `func IsInternal(err error) bool`
  - True if:
    1. error chain contains `system`, or
    2. error chain contains `syscall.Errno` present in `syscallErrors()`.
- `func IsResourceExhausted(err error) bool`
  - True only when errno is mapped and marked `true` (resource exhaustion).
- `func isInternalSyscall(err syscall.Errno) (bool, bool)`
  - Lookup helper returning `(value, exists)` from platform map.

### Dependencies
- Standard: `errors`, `syscall`.
- Platform-specific dependency is indirect via `syscallErrors()` implementation selected by build tags.

### Integration role
This is the platform-agnostic core of error taxonomy used by callers to normalize low-level failures into internal/system signals and optionally flag resource pressure. It bridges explicit wrapper-based classification (`Internal`) and implicit errno-based classification.

### Risks
- Classification quality depends entirely on `syscallErrors()` coverage.
- Any wrapped error exposing `System()` is treated internal; marker misuse could overclassify.
- `syscallErrors()` allocates a map per call on Linux implementation (minor overhead in hot paths).

### Study notes
- The dual path (marker interface + errno mapping) provides resilience when not all call sites wrap errors explicitly.
- `IsResourceExhausted` is intentionally narrower than `IsInternal`.

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/errdefs/internal_linux.go`

### Purpose
Linux-specific errno policy: defines which syscall errors count as internal, and which of those are resource-exhaustion failures.

### Important symbols / configuration
- Build tag: `//go:build linux`
- `func syscallErrors() map[syscall.Errno]bool`
  - Returns map:
    - `unix.EIO` → `false`
    - `unix.ENOMEM` → `true`
    - `unix.EFAULT` → `false`
    - `unix.ENOSPC` → `true`
    - `unix.ENOTRECOVERABLE` → `false`
    - `unix.EHWPOISON` → `false`
  - Boolean meaning: `true` = resource exhaustion, `false` = internal but not resource exhaustion.

### Dependencies
- `syscall`
- `golang.org/x/sys/unix` for Linux errno constants.

### Integration role
Supplies the concrete lookup table used by `IsInternal` and `IsResourceExhausted` in `internal.go` when building on Linux.

### Risks
- Hard-coded map may become stale vs evolving kernel/runtime error semantics.
- Returns fresh map each call (repeat allocation).
- Policy choices (e.g., what is “internal”) are opinionated and may not fit all callers.

### Study notes
- `ENOMEM`/`ENOSPC` are the only entries that trigger resource-exhausted classification.
- Remaining entries are treated as internal operational faults.

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/errdefs/internal_nolinux.go`

### Purpose
Non-Linux fallback for errno policy.

### Important symbols / configuration
- Build tag: `//go:build !linux`
- `func syscallErrors() map[syscall.Errno]bool { return nil }`

### Dependencies
- `syscall` only.

### Integration role
Disables errno-based internal/resource-exhausted classification on non-Linux builds; only marker-interface wrapping (`Internal` / `System()`) can classify errors there.

### Risks
- Potential under-classification off Linux if callers rely on raw errno rather than explicit wrapping.
- Cross-platform behavior divergence may affect tests or telemetry consistency.

### Study notes
- `nil` map is safe for lookup in Go; reads return zero value + `ok=false`, so helpers naturally return `false`.


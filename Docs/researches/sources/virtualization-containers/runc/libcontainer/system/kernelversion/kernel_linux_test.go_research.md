# Research: sources/virtualization-containers/runc/libcontainer/system/kernelversion/kernel_linux_test.go

Source group: `group-037049-46ee1554d13f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/runc/libcontainer/system/kernelversion/kernel_linux.go`

- **Purpose**: Provides lightweight Linux kernel-version gating (`>=` checks) for runc/libcontainer features (commonly used by seccomp/feature-availability logic).
- **Important symbols**:
  - `KernelVersion{Kernel, Major}`: stores only `major.minor` (e.g., `4.1`), intentionally ignores patch/build suffixes.
  - `(*KernelVersion).String()`: renders `Kernel.Major` or empty string for zero-value.
  - `getKernelVersion()`: one-time fetch via `unix.Uname`, parses `uts.Release`.
  - `parseRelease(release string)`: `fmt.Sscanf("%d.%d", ...)`, tolerant of suffixes like `-generic`.
  - `GreaterEqualThan(minVersion)`: compares current kernel against required minimum.
- **Dependencies**:
  - `golang.org/x/sys/unix` for `Uname`.
  - stdlib: `bytes`, `fmt`, `sync`.
- **Integration role**: Central utility used where runtime kernel capability checks are needed without depending on distro-specific release formatting.
- **Risks / edge cases**:
  - In `getKernelVersion`, if `unix.Uname` fails, code `return`s from `once.Do` callback without setting `kernelVersionError`; function can return `(*KernelVersion)(nil), nil`.
  - `GreaterEqualThan` dereferences `kv` unconditionally; with the above state this can panic.
  - `sync.Once` caches first result forever (including parse failures), so transient startup issues persist for process lifetime.
  - Comparison model ignores patch level, so requirements needing patch granularity cannot be expressed.
- **Study notes**:
  - Parser is intentionally permissive for real-world release strings (`3.12-1-amd64`, `3.10.0-862...`).
  - Using `uint64` rejects negative values naturally via scan errors.

---

### FILE: `sources/virtualization-containers/runc/libcontainer/system/kernelversion/kernel_linux_test.go`

- **Purpose**: Validates live kernel probing, release parsing behavior, and version comparison semantics.
- **Important coverage**:
  - `TestGetKernelVersion`: sanity-checks runtime detection (`version != nil`, `Kernel != 0`).
  - `TestParseRelease`: table-driven acceptance/rejection across many kernel-string variants and malformed inputs.
  - `TestGreaterEqualThan`: behavior relative to actual host kernel (`same`, `kernel-1`, `kernel+1`, `major+1`).
- **Dependencies**:
  - stdlib: `testing`, `fmt`.
  - Internal package functions directly (`getKernelVersion`, `parseRelease`, `GreaterEqualThan`).
- **Integration role**: Protects compatibility with diverse distro kernel naming and ensures comparison contract stays stable.
- **Risks / test gaps**:
  - No test for `unix.Uname` failure path, so the potential `nil, nil` bug path is not caught.
  - Tests compare exact error strings from `fmt.Sscanf`; this is brittle across Go runtime wording changes.
  - `TestGreaterEqualThan` is environment-dependent (host kernel), so behavior is relative rather than fully deterministic.
- **Study notes**:
  - Good example of permissive parsing expectations plus strict malformed-input rejection.
  - If hardening is needed, add tests for nil-`kv` safety and explicit error propagation on uname failure.


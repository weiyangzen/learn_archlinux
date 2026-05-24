# Research: sources/virtualization-containers/buildah/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/kernelversion/kernel_linux.go

Source group: `group-027670-43b897c2ba94`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/buildah/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/kernelversion/kernel_linux.go`

### Purpose
Linux-specific utility to parse and compare kernel versions at runtime, so callers can gate behavior on minimum kernel level without probing individual features.

### Important symbols / configuration
- `type KernelVersion []uint64`
  - Numeric components of a kernel release (e.g. `4.1.2`).
  - `String()` joins components with `.`.
- `parseKernelVersion(kverStr string) (KernelVersion, error)`
  - Parses leading numeric-dot section only; stops at first non-`.` non-digit suffix.
  - Requires at least 2 numeric components.
  - Returns `errInvalidKernelVersion`-wrapped errors for malformed input.
- `var getKernelVersion = gocompat.SyncOnceValues(...)`
  - One-time cached loader using `unix.Uname`.
  - Extracts `uts.Release` up to first `\0`, then parses.
- `GreaterEqualThan(wantKver KernelVersion) (bool, error)`
  - Compares host kernel against requested version.
  - Zero-pads shorter side (`4` treated as `4.0...`).
  - Uses `gocompat.CmpCompare` and early-exits on first unequal component.

### Dependencies
- Stdlib: `bytes`, `errors`, `fmt`, `strconv`, `strings`.
- External: `golang.org/x/sys/unix` for `Uname`.
- Internal compat helpers: `.../internal/gocompat` (`SyncOnceValues`, `Max2`, `CmpCompare`).

### Integration role
Vendored low-level capability check module in `pathrs-lite` (used by Buildah vendored tree). Likely consumed by Linux-path/security-sensitive code to conditionally enable/avoid kernel-dependent logic.

### Risks / edge cases
- Parser enforces at least `major.minor`; unusual one-component kernels would error.
- Trailing suffixes are ignored intentionally; good for distro strings, but may hide nuanced backport behavior.
- `GreaterEqualThan` mutates local slices via `append`; safe here (function-scoped copies), but worth noting for future refactors.
- Caching means kernel version is read once per process lifetime.

### Study notes
- Behavior mirrors Go/runc-style version comparison semantics rather than semver.
- Good candidate for centralization (noted by in-file TODO) since similar logic is duplicated across container ecosystem projects.


# Research: sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/kernelversion/kernel_linux.go

Source group: `group-033278-7f1ab6e9c9bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/kernelversion/kernel_linux.go`

**Purpose**
- Linux-only kernel version utility for `pathrs-lite`, used to compare host kernel version against a required baseline.
- Parses numeric prefix of `uname -r` and ignores non-numeric suffixes (e.g. distro flavor tags).

**Important symbols / behavior**
- `type KernelVersion []uint64`: numeric version components.
- `(KernelVersion).String()`: dot-joins components for display.
- `parseKernelVersion(string) (KernelVersion, error)`:
  - Reads digits and `.` separators.
  - Stops parsing at first non-dot, non-digit character.
  - Requires at least 2 components, otherwise returns `errInvalidKernelVersion`.
- `var getKernelVersion = gocompat.SyncOnceValues(...)`:
  - Calls `unix.Uname`, extracts `uts.Release` up to `NUL`, parses once, caches result/error.
- `GreaterEqualThan(want KernelVersion) (bool, error)`:
  - Zero-pads shorter side, then lexicographically compares each component.
  - Returns `true` on equality.

**Dependencies**
- Standard: `bytes`, `errors`, `fmt`, `strconv`, `strings`.
- Platform: `golang.org/x/sys/unix` (`Uname`).
- Internal compat helpers: `gocompat.SyncOnceValues`, `gocompat.Max2`, `gocompat.CmpCompare`.

**Integration role**
- Centralized kernel feature gating primitive for this vendored `filepath-securejoin` subtree.
- Avoids repeated `uname`/parse overhead via one-time cache.
- Likely consumed by code paths that need kernel-minimum checks rather than probing feature behavior directly.

**Risks / edge cases**
- Parsing policy is permissive and prefix-based; malformed-but-prefix-valid release strings may still pass partially.
- Requires minimum `major.minor`; unusual kernel release formats without a dot fail.
- Caching includes failures: transient `Uname`/parse failure persists for process lifetime.
- Version-based gating can misclassify backported kernels (known tradeoff noted in package comments).

**Study notes**
- This is vendored code with provenance from Go stdlib/runc-style APIs; local modifications should be tracked carefully during upstream/vendor updates.
- Review call sites for assumptions about component count and backport behavior before changing parse/compare semantics.


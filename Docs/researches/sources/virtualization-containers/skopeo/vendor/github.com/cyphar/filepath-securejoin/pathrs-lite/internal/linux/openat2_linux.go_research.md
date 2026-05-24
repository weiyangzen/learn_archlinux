# Research: sources/virtualization-containers/skopeo/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/linux/openat2_linux.go

Source group: `group-037283-5e9309e9d554`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/linux/doc.go`

**Purpose**
- Package doc stub for `internal/linux`.
- States the package’s role: expose runtime kernel feature support checks.

**Important symbols/configuration**
- Declares package `linux`; no executable symbols in this file.

**Dependencies**
- None in this file.

**Integration role**
- Serves as package-level contract for adjacent feature-probe files (`openat2`, new mount API).

**Risks**
- None functionally; only documentation drift risk if behavior changes elsewhere.

**Study notes**
- Use this file as the “intent” anchor when reading the package: runtime capability probing, not static compile-time gating.


## `sources/virtualization-containers/skopeo/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/linux/mount_linux.go`

**Purpose**
- Detect whether the kernel supports the “new mount API” needed by this library’s Linux path/mount logic.

**Important symbols/configuration**
- `HasNewMountAPI`: lazily computed boolean via `gocompat.SyncOnceValue`.
- Probe strategy:
  - Calls `unix.OpenTree(..., "/", unix.OPEN_TREE_CLOEXEC)` as a lightweight syscall availability test.
  - Requires kernel `>= 5.2` via `kernelversion.GreaterEqualThan(...)` even if syscall exists, to avoid known backport pathologies (comment mentions RHEL8 fsopen backport concerns).
- Build tag: `//go:build linux`.

**Dependencies**
- `golang.org/x/sys/unix` for syscall wrappers/constants.
- Internal:
  - `internal/gocompat` (once-value helper),
  - `internal/kernelversion` (runtime version comparison).

**Integration role**
- Central gate for choosing code paths that rely on fsopen/fsconfig/fsmount/open_tree family.
- Likely used to avoid attempting unsupported or problematic mount operations.

**Risks**
- Conservative false negatives on kernels/backports that may partly work.
- `SyncOnceValue` means result is fixed after first call; if environment constraints changed at runtime, this probe would not re-evaluate.
- Version check ignores second return (`error`) from `GreaterEqualThan`; failures silently treated as `false` (`isNotBackport` default).

**Study notes**
- Behavior is intentionally “safety-first”: syscall presence alone is insufficient; version policy hardens against vendor backport quirks.
- Compare this with `HasOpenat2` design to see differing caching choices under runtime seccomp changes.


## `sources/virtualization-containers/skopeo/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/linux/openat2_linux.go`

**Purpose**
- Runtime detection of `openat2(2)` availability with awareness that availability can change during process lifetime (e.g., seccomp applied later).

**Important symbols/configuration**
- `sawOpenat2Error gocompat.Bool`: one-way failure latch.
- `HasOpenat2` (function var):
  - Fast-fails if latch is set.
  - Probes with `unix.Openat2(unix.AT_FDCWD, ".", &unix.OpenHow{...})`.
  - Uses `O_PATH|O_CLOEXEC` and resolve flags `RESOLVE_NO_SYMLINKS|RESOLVE_IN_ROOT`.
  - On any error, stores latch `true` and permanently reports unsupported afterwards.
- Build tag: `//go:build linux`.

**Dependencies**
- `golang.org/x/sys/unix`.
- Internal `gocompat` for atomic bool-like primitive.

**Integration role**
- Dynamic capability gate for secure path operations that prefer/require `openat2`.
- Designed for long-running processes where seccomp-bpf may later block syscall use.

**Risks**
- Any transient/non-capability error in probe path permanently disables `openat2` usage for the process.
- One-way latch favors stability over recoverability; potential false-negative lock-in.
- No distinction between “not implemented” and “blocked by policy” (both treated as unsupported).

**Study notes**
- This differs intentionally from once-cached probes: it allows initial success, then later degradation after first observed failure.
- Good example of capability detection under mutable syscall policy conditions.


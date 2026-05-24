# Research: sources/virtualization-containers/runc/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/gopathrs/openat2_linux.go

Source group: `group-037099-a81d3bbab326`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/runc/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/gopathrs/doc.go`
- **Purpose**: Package doc for `gopathrs`; states this is a Linux-only, less-complete pure-Go implementation of parts of `libpathrs`.
- **Important symbols/config**: `//go:build linux`; package declaration `package gopathrs`.
- **Dependencies**: No runtime deps in this file; references external project `libpathrs` in docs.
- **Integration role**: Defines package intent and platform scope for all sibling files.
- **Risks**: “Less complete” warns API/behavior parity with `libpathrs` is not guaranteed.
- **Study notes**: Treat this package as compatibility/security-focused path-resolution primitives, not a full filesystem abstraction.

## `sources/virtualization-containers/runc/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/gopathrs/lookup_linux.go`
- **Purpose**: Core secure path walker (`lookupInRoot`) with optional partial lookup semantics, emulating `openat2(..., RESOLVE_IN_ROOT)` behavior when needed.
- **Important symbols/config**:
  - `PartialLookupInRoot`, `completeLookupInRoot`, `lookupInRoot`.
  - `symlinkStack` + `symlinkStackEntry` to preserve dangling-symlink semantics in partial mode.
  - Uses `consts.MaxSymlinkLimit` for loop protection.
  - Prefers `lookupOpenat2`; only falls back when `openat2` is unavailable.
- **Dependencies**:
  - `golang.org/x/sys/unix` for flags/errors.
  - Internal modules: `fd`, `gocompat`, `linux`, `procfs`, `consts`.
- **Integration role**: Foundational resolver used by open/mkdir paths; returns handles plus unresolved suffix for creation workflows.
- **Risks**:
  - Complex symlink-stack invariants (`popPart`/`SwapLink`) are correctness-sensitive.
  - Fallback resolver is large and subtle; behavior drift vs kernel `openat2` is possible.
  - Race checks around `..` depend on `/proc/self/fd` validation and may still be edge-case sensitive.
- **Study notes**:
  - Key design: never “downgrade” to fallback after `openat2` exists but fails for this path.
  - Partial mode intentionally returns `(dir, remainingPath)` matching kernel-like semantics for missing paths and dangling links.

## `sources/virtualization-containers/runc/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/gopathrs/mkdir_linux.go`
- **Purpose**: Secure `mkdir -p` equivalent rooted at an fd, returning a handle to the resulting directory (`MkdirAllHandle`).
- **Important symbols/config**:
  - `ErrInvalidMode`, `modePermExt`, `toUnixMode`.
  - Rejects type bits/unknown bits; explicitly errors for suid/sgid on mkdir.
  - Uses `PartialLookupInRoot` to find deepest existing prefix.
- **Dependencies**:
  - `unix` for `Mkdirat` and mode bits.
  - Internal: `fd`, `gocompat`, `linux`, `procfs`.
- **Integration role**: Creation path paired with lookup/open logic; keeps operations fd-relative to reduce path races.
- **Risks**:
  - Explicitly does not support unresolved `..` in yet-to-be-created suffix.
  - Directory swap races after create/open are acknowledged and not fully preventable.
  - Dead-inode checks improve diagnostics but can’t eliminate all TOCTOU windows.
- **Study notes**:
  - Reopen with `O_DIRECTORY` before creation loop is a deliberate consistency/safety step.
  - `EEXIST` handling matches practical concurrent mkdir behavior.

## `sources/virtualization-containers/runc/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/gopathrs/open_linux.go`
- **Purpose**: Public helper `OpenatInRoot` for secure open rooted at fd handle.
- **Important symbols/config**: Wraps `completeLookupInRoot`; converts errors to `os.PathError` with op `securejoin.OpenInRoot`.
- **Dependencies**: `os`; internal dependency on lookup implementation.
- **Integration role**: Thin API surface exposing lookup engine for callers needing secure rooted opens.
- **Risks**: Behavior/limitations entirely inherit from `completeLookupInRoot`.
- **Study notes**: Good entry point for tracing call flow into resolver internals.

## `sources/virtualization-containers/runc/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/gopathrs/openat2_linux.go`
- **Purpose**: `openat2`-based fast/safe lookup path, including partial-lookup helper.
- **Important symbols/config**:
  - `openat2` wrapper adjusts returned file name via `/proc/self/fd` when `RESOLVE_IN_ROOT` is used.
  - `lookupOpenat2(partial bool)` dispatches full vs partial logic.
  - `partialLookupOpenat2` linearly backs up path suffix until open succeeds.
  - Uses `RESOLVE_IN_ROOT | RESOLVE_NO_MAGICLINKS`; additional resolve flags used elsewhere (mkdir path).
- **Dependencies**:
  - `unix`, `fd`, and top-level `pathrs-lite/procfs`.
- **Integration role**: Preferred resolver backend used by `lookupInRoot`; fallback path exists for kernels without `openat2`.
- **Risks**:
  - Partial lookup algorithm is linear (TODO notes binary-search improvement).
  - Error preservation via `lastError` is subtle and could affect caller-visible semantics.
  - Name-correction dup/close sequence adds fd lifecycle complexity.
- **Study notes**:
  - This file embodies the “kernel primitive first” strategy; fallback code should be treated as compatibility path, not primary behavior.


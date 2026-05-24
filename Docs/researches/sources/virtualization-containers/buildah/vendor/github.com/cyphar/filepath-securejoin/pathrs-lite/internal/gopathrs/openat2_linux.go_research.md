# Research: sources/virtualization-containers/buildah/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/gopathrs/openat2_linux.go

Source group: `group-027669-0d889b5bce1f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/gopathrs/doc.go`
- **Purpose**: Package doc stub defining `gopathrs` as a Linux-only, pure-Go, reduced-scope implementation of selected `libpathrs` APIs.
- **Important symbols/config**: Build tag `//go:build linux`; package declaration only.
- **Dependencies**: Conceptual dependency on upstream `libpathrs` behavior/semantics, but no code imports.
- **Integration role**: Entry-point documentation for the vendored internal resolver/mkdir/open helpers used by `pathrs-lite`.
- **Risks**: “Less complete” scope implies feature gaps versus `libpathrs`; callers must not assume full parity.
- **Study notes**: Treat this package as compatibility/security plumbing, not a general filesystem utility.

---

### `sources/virtualization-containers/buildah/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/gopathrs/lookup_linux.go`
- **Purpose**: Core secure path resolution inside a root fd, with complete and partial lookup variants matching `openat2(RESOLVE_IN_ROOT)` semantics as closely as possible.
- **Important symbols/config**:
  - `PartialLookupInRoot`, `completeLookupInRoot`, `lookupInRoot`.
  - `symlinkStack` + `symlinkStackEntry`: emulates dangling/tail-chained symlink behavior for partial lookups.
  - `consts.MaxSymlinkLimit` enforces ELOOP bound.
  - Uses `O_PATH|O_NOFOLLOW` and trailing-slash `"."` re-open logic to preserve kernel-like error behavior.
- **Dependencies**:
  - Internal: `fd` (dup/open/readlink), `linux` (feature detection), `procfs` (fd path checks/reopen validation), `gocompat`.
  - External: `golang.org/x/sys/unix`.
- **Integration role**: Foundational resolver used by open and mkdir flows; provides safe traversal and anti-escape checks when `openat2` is absent or for partial behavior.
- **Risks**:
  - Complex symlink-stack bookkeeping; internal consistency errors return explicit internal-error wrappers.
  - Fallback resolver increases maintenance/security burden; comments explicitly note downgrade-attack concerns if fallback is used improperly.
  - TOCTOU mitigated but not eliminated; relies on repeated procfs-based validations for `..`.
- **Study notes**:
  - Key design: try `openat2` first; only fallback when unavailable (not merely failing lookup).
  - Partial mode semantics are subtle; focus review on dangling symlink handling and `remainingPath` correctness.

---

### `sources/virtualization-containers/buildah/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/gopathrs/mkdir_linux.go`
- **Purpose**: Secure `mkdir -p`-style creation under a root fd, returning a handle to the resulting directory (`MkdirAllHandle`).
- **Important symbols/config**:
  - `ErrInvalidMode`, `modePermExt`, `toUnixMode`.
  - Rejects type/unknown bits; explicitly errors for suid/sgid expectations (Linux `mkdirat` ignores them).
  - Uses `PartialLookupInRoot` then creates remaining segments with `unix.Mkdirat`.
  - Detects unsafe `..` in yet-to-be-created suffix.
- **Dependencies**:
  - Internal: `fd`, `gocompat`, `linux`, `procfs`, and resolver from this package.
  - External: `golang.org/x/sys/unix`.
- **Integration role**: Safe directory-construction primitive for callers that need both creation and a stable opened handle without re-lookup.
- **Risks**:
  - Concurrent attacker/process may swap directories between create/open steps; code documents limited guarantees.
  - Dead-inode checks improve diagnostics but cannot prevent late races.
  - Behavior intentionally diverges from permissive `os.MkdirAll` in some edge cases (`..` handling, mode validation strictness).
- **Study notes**:
  - Security model is pragmatic: prevent obvious symlink/root-escape issues, accept unavoidable race windows.
  - Re-open to `O_DIRECTORY` ensures returned handle is directory-capable, not just `O_PATH`.

---

### `sources/virtualization-containers/buildah/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/gopathrs/open_linux.go`
- **Purpose**: Public wrapper `OpenatInRoot` to open a path safely relative to a root handle.
- **Important symbols/config**: Calls `completeLookupInRoot`; wraps failures as `os.PathError` with op `securejoin.OpenInRoot`.
- **Dependencies**: Depends directly on lookup logic in same package and Go `os`.
- **Integration role**: Thin API surface used by higher-level secure-join/open callers.
- **Risks**: Correctness/security wholly inherited from `completeLookupInRoot`; wrapper itself is minimal.
- **Study notes**: Good place for caller-facing error contract, not for resolver behavior changes.

---

### `sources/virtualization-containers/buildah/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/gopathrs/openat2_linux.go`
- **Purpose**: `openat2`-based fast/safe path opening and partial-lookup implementation.
- **Important symbols/config**:
  - `openat2(dir, path, how)`: wraps `fd.Openat2`; fixes file name via `/proc/self/fd` readlink when using `RESOLVE_IN_ROOT`.
  - `lookupOpenat2`: full vs partial dispatch.
  - `partialLookupOpenat2`: linear parent-walk fallback (`TODO` notes binary-search optimization).
  - Resolve flags: `RESOLVE_IN_ROOT`, `RESOLVE_NO_MAGICLINKS`; mkdir path uses stricter beneath/no-symlink/no-xdev elsewhere.
- **Dependencies**:
  - Internal: `fd`.
  - External/internal procfs package path here is `pathrs-lite/procfs` (not `internal/procfs`), notable for vendored layout.
  - External: `golang.org/x/sys/unix`.
- **Integration role**: Preferred backend for resolver/mkdir when kernel supports `openat2`; defines baseline security semantics.
- **Risks**:
  - Partial lookup is O(depth) string slicing/open attempts; possible performance hit on deep paths.
  - Name-fixup via dup/close is extra fd churn.
  - Mixed procfs package pathing may complicate refactors.
- **Study notes**:
  - Important policy: if `openat2` exists, lookup failures should generally be surfaced directly (avoid insecure downgrade).
  - Review callers for consistency of resolve flags across operations.


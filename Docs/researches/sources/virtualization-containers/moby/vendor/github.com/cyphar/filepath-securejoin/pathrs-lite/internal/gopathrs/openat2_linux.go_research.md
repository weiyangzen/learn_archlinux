# Research: sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/gopathrs/openat2_linux.go

Source group: `group-033277-2058c415183f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/gopathrs/doc.go`
- **Purpose**: Package-level declaration for `gopathrs`, documenting it as a pure-Go, less-complete implementation of parts of `libpathrs`.
- **Important symbols/config**: Linux-only via `//go:build linux`; no runtime logic.
- **Dependencies**: None in code; doc reference to `libpathrs`.
- **Integration role**: Entry-point documentation for internal package used by `pathrs-lite`.
- **Risks**: Minimal; main risk is expectation mismatch (“less complete” behavior vs full `libpathrs`).
- **Study notes**: Treat this package as compatibility/security-path utilities constrained to Linux.

---

### `sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/gopathrs/lookup_linux.go`
- **Purpose**: Core secure path resolution within a root fd, including full open (`completeLookupInRoot`) and partial lookup (`PartialLookupInRoot`) semantics aligned with `openat2(RESOLVE_IN_ROOT)` behavior.
- **Important symbols/config**:
  - `lookupInRoot(root, unsafePath, partial)` is the main engine.
  - `symlinkStack`, `symlinkStackEntry` emulate dangling-symlink behavior for partial lookups.
  - `consts.MaxSymlinkLimit` caps symlink traversal (`ELOOP`).
  - Uses `O_PATH|O_NOFOLLOW|O_CLOEXEC`; normalizes path with `filepath.ToSlash`.
  - Linux feature gate: `linux.HasOpenat2()` fast-paths to `lookupOpenat2`.
- **Dependencies**:
  - Internal: `fd` (dup/open/readlink), `linux`, `procfs`, `gocompat`, `consts`.
  - External: `golang.org/x/sys/unix`, stdlib `os/path/filepath/strings`.
- **Integration role**: Foundation for secure open and mkdir flows; returns fd handles instead of only strings, reducing race exposure.
- **Risks**:
  - High complexity in symlink stack bookkeeping; correctness depends on push/pop invariants.
  - Fallback path (no `openat2`) still has TOCTOU-sensitive checks, mitigated via `/proc/self/fd` verification on `..`.
  - Partial lookup error semantics rely on precise `ENOENT/ENOTDIR` handling.
- **Study notes**:
  - Key behavior to verify: trailing slash handling (`open "."`), absolute symlink reset-to-root, and dangling symlink emulation parity with kernel.
  - Good target for focused tests around chained symlinks and mixed `.`/`..`/empty components.

---

### `sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/gopathrs/mkdir_linux.go`
- **Purpose**: Secure `MkdirAll`-like directory creation under a root fd, returning a handle to the created/final directory (`MkdirAllHandle`).
- **Important symbols/config**:
  - `ErrInvalidMode`, `modePermExt`, `toUnixMode` validate mode bits strictly.
  - Rejects suid/sgid creation intent (Linux `mkdirat` ignores them).
  - Starts from `PartialLookupInRoot`, then creates missing components with `unix.Mkdirat`.
  - Reopens and walks directories with `O_DIRECTORY` (`openat2` when available, else `openat`).
  - Explicitly rejects remaining `..` components in yet-to-create suffix.
- **Dependencies**:
  - Internal: `fd`, `linux`, `procfs`, `gocompat`, plus lookup functions from same package.
  - External: `unix`, stdlib `os/filepath/strings/errors/fmt`.
- **Integration role**: Creation counterpart to secure lookup/open, optimized for workflows that need an fd immediately after mkdir recursion.
- **Risks**:
  - Acknowledged residual race: attacker can swap just-opened directories; code accepts this as consistent with `MkdirAll` semantics.
  - Behavior on unusual filesystems/ACLs intentionally avoids strict owner/mode verification to prevent false failures.
  - Returns `ENOENT`-style errors for unsupported `..` remainder, which callers must handle carefully.
- **Study notes**:
  - Review interactions between dead-inode checks and concurrent deletions.
  - Confirm call sites expect stricter mode validation than stdlib `os.MkdirAll`.

---

### `sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/gopathrs/open_linux.go`
- **Purpose**: Public wrapper `OpenatInRoot` to open a path inside root fd using complete secure lookup.
- **Important symbols/config**:
  - Calls `completeLookupInRoot`.
  - Wraps failures as `os.PathError{Op: "securejoin.OpenInRoot"}`.
- **Dependencies**: Same-package lookup logic; stdlib `os`.
- **Integration role**: Small API surface for consumers that need secure open-by-root-fd semantics.
- **Risks**:
  - Error `Op` string names `OpenInRoot` while function is `OpenatInRoot` (possibly intentional API naming continuity, but easy to misread in logs).
- **Study notes**:
  - This file is intentionally thin; most behavior auditing belongs to lookup/openat2 implementations.

---

### `sources/virtualization-containers/moby/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/gopathrs/openat2_linux.go`
- **Purpose**: `openat2`-based lookup path for secure opens; includes partial-lookup implementation using repeated subpath attempts.
- **Important symbols/config**:
  - `openat2(dir, path, how)` wrapper around `fd.Openat2`.
  - If `RESOLVE_IN_ROOT` is set, it may replace file name via `/proc/self/fd` readlink + `fd.DupWithName` for accurate `os.File.Name()`.
  - `lookupOpenat2` routes full vs partial behavior.
  - `partialLookupOpenat2` linearly trims path by slash boundaries until an existing prefix opens.
  - Open flags: `O_PATH|O_CLOEXEC`; resolve flags include `RESOLVE_IN_ROOT` and `RESOLVE_NO_MAGICLINKS`.
- **Dependencies**:
  - Internal: `fd`; external package `pathrs-lite/procfs`; `unix`; stdlib `errors/fmt/filepath/strings/os`.
- **Integration role**: Preferred safer/faster kernel-assisted resolution path when `openat2` is available; fallback is in `lookup_linux.go`.
- **Risks**:
  - Partial lookup uses linear backtracking (`TODO` notes binary-search-style improvement), potentially costly for very long paths.
  - Correctness depends on kernel `openat2` semantics and expected `ENOENT/ENOTDIR` classification.
  - Path-name rewriting logic duplicates fds and could incur extra overhead.
- **Study notes**:
  - Benchmark partial lookup on deep paths.
  - Validate that `lastError` propagation in partial mode matches caller expectations for diagnostics.


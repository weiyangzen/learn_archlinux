# Research: sources/virtualization-containers/containerd/vendor/github.com/cyphar/filepath-securejoin/pathrs-lite/internal/gopathrs/openat2_linux.go

Source group: `group-028840-48ad286fd272`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `doc.go`
**Purpose**
- Package-level doc for `gopathrs`: a Linux-only, pure-Go subset of `libpathrs` behavior.

**Important symbols/configuration**
- Build constraint: `//go:build linux`.
- Declares `package gopathrs`.
- States scope explicitly: “less complete” than upstream C library APIs.

**Dependencies**
- No runtime deps in this file.

**Integration role**
- Defines intent and scope for the internal package used by `pathrs-lite` secure path operations.

**Risks**
- “Less complete” scope means callers must not assume full `libpathrs` parity.

**Study notes**
- Treat this package as compatibility/security plumbing, not a full path-resolution framework.


## `lookup_linux.go`
**Purpose**
- Core secure path-walk implementation inside a root fd, with full lookup and partial lookup modes.
- Emulates `openat2(RESOLVE_IN_ROOT)` semantics when `openat2` is unavailable.

**Important symbols/configuration**
- `PartialLookupInRoot(root, unsafePath)` returns deepest existing handle + remaining path.
- `completeLookupInRoot` enforces full-resolution success.
- `lookupInRoot(..., partial bool)` is the main engine.
- `symlinkStack`, `symlinkStackEntry`, `SwapLink`, `PopPart`, `PopTopSymlink` track symlink-resolution state to match dangling-symlink behavior.
- Symlink traversal capped by `consts.MaxSymlinkLimit` -> `ELOOP`.
- Uses `O_PATH|O_NOFOLLOW|O_CLOEXEC` for safe component opens.
- Handles trailing `/` by explicit `"."` open to preserve directory error semantics.

**Dependencies**
- `golang.org/x/sys/unix` for Linux syscalls/flags/errors.
- Internal modules: `fd`, `linux`, `procfs`, `gocompat`, `consts`.
- `linux.HasOpenat2()` fast-paths to `lookupOpenat2`.

**Integration role**
- Foundational primitive used by open/create flows (`OpenatInRoot`, `MkdirAllHandle`).
- Provides both compatibility and security guarantees for container/runtime path handling.

**Risks**
- Complexity is high; subtle regressions possible in symlink-stack bookkeeping.
- Fallback path depends on `/proc/self/fd` consistency and `procfs.CheckProcSelfFdPath` checks; procfs behavior changes/mount constraints could affect reliability.
- Partial-lookup error return semantics intentionally nuanced (returns prior symlink context on dangling symlink).

**Study notes**
- Read this with `openat2_linux.go` side-by-side to compare intended kernel-equivalent behavior.
- Focus on transitions for `..`, absolute symlink targets, and trailing-slash handling.


## `mkdir_linux.go`
**Purpose**
- Securely create directory trees under a root fd and return a handle to the final directory (`MkdirAllHandle`), with better race properties than plain `os.MkdirAll`.

**Important symbols/configuration**
- `ErrInvalidMode`, `modePermExt`, `toUnixMode` validate/translate `os.FileMode`.
- Rejects file-type bits and unknown bits.
- Explicitly errors if suid/sgid requested for mkdir (`mkdirat` ignores them on Linux).
- Uses `PartialLookupInRoot` to find existing prefix, then creates missing suffix with `unix.Mkdirat`.
- Reopens handles as `O_DIRECTORY|O_CLOEXEC`; optionally uses `openat2` with resolve constraints.
- Rejects unresolved `..` in yet-to-be-created suffix.

**Dependencies**
- `unix`, plus internal `fd`, `linux`, `procfs`, `gocompat`.
- Relies on lookup behavior from `lookup_linux.go`.

**Integration role**
- Safe directory bootstrap primitive for callers that need both creation and an immediate trusted handle.

**Risks**
- Final-component swap race still acknowledged (limited but not fully preventable).
- Owner/mode post-create verification intentionally not strict due to ACL/mount variability.
- Behavior diverges from naive expectations for paths with unresolved `..` (hard error by design).

**Study notes**
- Key design choice: prefer predictable secure semantics over permissive compatibility in ambiguous cases.
- Error wrapping includes dead-inode diagnostics to improve attack/race observability.


## `open_linux.go`
**Purpose**
- Public internal wrapper to open a path inside a root handle using complete secure lookup.

**Important symbols/configuration**
- `OpenatInRoot(root, unsafePath)` calls `completeLookupInRoot`.
- Wraps errors in `os.PathError` with op `securejoin.OpenInRoot`.

**Dependencies**
- `os` and lookup logic from `lookup_linux.go`.

**Integration role**
- Thin entry point for secure open-by-root-handle semantics.

**Risks**
- Mostly delegation risk: correctness depends entirely on `completeLookupInRoot`.

**Study notes**
- Good file for tracing API surface to implementation core; minimal logic here.


## `openat2_linux.go`
**Purpose**
- `openat2`-based fast/safe lookup implementation, including partial lookup fallback-by-prefix search.

**Important symbols/configuration**
- `openat2(dir, path, how)` wrapper over `fd.Openat2`.
- If `RESOLVE_IN_ROOT` is set, attempts to correct file name via `/proc/self/fd` readlink and `fd.DupWithName`.
- `lookupOpenat2(root, unsafePath, partial)` chooses full or partial mode.
- `partialLookupOpenat2` iteratively trims path to deepest existing prefix (TODO notes binary-search optimization).

**Dependencies**
- `unix`, internal `fd`.
- Imports `github.com/cyphar/filepath-securejoin/pathrs-lite/procfs` (non-`internal` path), unlike other files using `.../internal/procfs`.

**Integration role**
- Preferred backend when kernel supports `openat2`; avoids more complex manual emulation path.

**Risks**
- Partial lookup is linear/backtracking by slash boundaries; may be slower on very long paths.
- Import-path split for `procfs` vs `internal/procfs` is noteworthy; could be intentional package layering, but worth verifying for maintenance clarity.
- Name-correction via fd duplication may fail independently of open success.

**Study notes**
- Compare error semantics (`ENOENT`, `ENOTDIR`, wrapped errors) with fallback walker to ensure API-level consistency.
- Track TODO for binary-search optimization as potential performance improvement area.


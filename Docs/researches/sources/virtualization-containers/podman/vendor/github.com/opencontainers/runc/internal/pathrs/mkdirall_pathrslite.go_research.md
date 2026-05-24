# Research: sources/virtualization-containers/podman/vendor/github.com/opencontainers/runc/internal/pathrs/mkdirall_pathrslite.go

Source group: `group-035424-f22c483cbe71`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/podman/vendor/github.com/opencontainers/runc/internal/pathrs/doc.go`
- **Purpose:** Package-level intent statement for `pathrs`: bridge wrappers around `filepath-securejoin` plus missing behavior from `libpathrs`/`pathrs-lite`.
- **Important symbols/config:** Defines package `pathrs`; no runtime logic.
- **Dependencies:** None in code; documentation references `filepath-securejoin` and `libpathrs`.
- **Integration role:** Establishes migration strategy: wrappers can later become stubs when full `libpathrs` builds are enabled.
- **Risks:** Architectural drift risk if wrappers and upstream `libpathrs` semantics diverge over time.
- **Study notes:** Treat this as the contract for why this internal package exists: compatibility shim first, eventual transition path second.

## `sources/virtualization-containers/podman/vendor/github.com/opencontainers/runc/internal/pathrs/mkdirall.go`
- **Purpose:** `MkdirAllParentInRoot` creates only parent directories within root and returns `(parentDirFd, trailingName)` for controlled final inode creation.
- **Important symbols/config:**  
  - `MkdirAllParentInRoot(root, unsafePath, mode)`  
  - Calls `hallucinateUnsafePath` before `filepath.Split` to preserve legacy dangling-symlink handling.
  - Rejects empty/invalid trailing component via `filepath.Join("/", filename) == "/"`.
- **Dependencies:** `fmt`, `os`, `filepath`; internal `hallucinateUnsafePath`, `MkdirAllInRoot`.
- **Integration role:** Used by higher-level creators (e.g., `CreateInRoot`) that need safe parent traversal but custom final open/create flags.
- **Risks:** Caller misuse of returned trailing component can reintroduce symlink/security bugs; function warns this explicitly.
- **Study notes:** Key pattern is “safe parent resolution + manual final step,” which mirrors secure openat-style APIs.

## `sources/virtualization-containers/podman/vendor/github.com/opencontainers/runc/internal/pathrs/mkdirall_pathrslite.go`
- **Purpose:** Safer `MkdirAllInRoot` using `pathrs-lite` handles to reduce TOCTOU issues between join/check and mkdir/open.
- **Important symbols/config:**  
  - `MkdirAllInRoot(root, unsafePath, mode)`  
  - Mode validation: rejects non-permission bits (`mode&^0o7777 != 0`), masks Linux-ignored bits to `0o1777` with warning.
  - Opens `root` with `O_DIRECTORY|O_CLOEXEC`; executes `pathrs.MkdirAllHandle` under `retryEAGAIN`.
- **Dependencies:** `pathrs-lite`, `logrus`, `unix`, internal `hallucinateUnsafePath`, `retryEAGAIN`.
- **Integration role:** Central directory-creation primitive for this package’s root-scoped operations.
- **Risks:**  
  - Compatibility behavior around pre-scoped paths and `..` is subtle.  
  - Warning-only behavior for ignored mode bits may hide caller mistakes.
- **Study notes:** This file embodies the “legacy compatibility + safer handle-based traversal” compromise.

## `sources/virtualization-containers/podman/vendor/github.com/opencontainers/runc/internal/pathrs/path.go`
- **Purpose:** Lexical path utilities plus `hallucinateUnsafePath` compatibility transformation.
- **Important symbols/config:**  
  - `IsLexicallyInRoot(root, path)` prefix check with slash normalization.  
  - `LexicallyCleanPath(path)` makes relative inputs join-safe lexically.  
  - `LexicallyStripRoot(root, path)` strips root if lexically inside, always returns absolute cleaned path.  
  - `hallucinateUnsafePath(root, unsafePath)` = strip root → `securejoin.SecureJoin` → strip root again.
- **Dependencies:** `os`, `filepath`, `strings`, `github.com/cyphar/filepath-securejoin`.
- **Integration role:** Preprocessing layer feeding safer handle-based operations while preserving older runc path expectations (including dangling symlink tolerance behavior).
- **Risks:** Pure lexical helpers do not provide symlink safety by themselves; misuse outside intended flow can create false sense of security.
- **Study notes:** Distinguish clearly between lexical normalization and race-safe filesystem access; this package intentionally combines both phases.

## `sources/virtualization-containers/podman/vendor/github.com/opencontainers/runc/internal/pathrs/procfs_pathrslite.go`
- **Purpose:** Convenience wrappers for procfs handle opens plus secure reopen with desired flags.
- **Important symbols/config:**  
  - `procOpenReopen` helper: open handle then `Reopen(handle, flags)`.  
  - `ProcSelfOpen`, `ProcPidOpen`, `ProcThreadSelfOpen` wrappers around `procfs` handle methods.  
  - `ProcThreadSelfOpen` returns `(file, closer, err)` and carefully cleans up `closer` only on error.  
  - `Reopen` wrapper adds `retryEAGAIN` around `pathrs.Reopen`.
- **Dependencies:** `pathrs-lite`, `pathrs-lite/procfs`, internal retry helpers.
- **Integration role:** Uniform procfs access pattern that preserves handle-based safety and retry behavior.
- **Risks:**  
  - `ProcThreadSelfOpen` lifecycle is easy to misuse; caller must honor returned closer semantics.  
  - Reopen failure paths rely on correct deferred cleanup discipline.
- **Study notes:** Good example of wrapping lower-level primitives into one-shot APIs while keeping thread-self special handling explicit.

## `sources/virtualization-containers/podman/vendor/github.com/opencontainers/runc/internal/pathrs/retry.go`
- **Purpose:** Generic retry loops for transient `EAGAIN` errors from path resolution/open operations.
- **Important symbols/config:**  
  - `const retryDeadline = 2 * time.Millisecond` (empirically chosen).  
  - `retryEAGAIN[T]` retries until non-`EAGAIN` or deadline exceeded.  
  - `retryEAGAIN2[T1,T2]` adapter for two return values.
- **Dependencies:** `errors`, `fmt`, `time`, `unix`.
- **Integration role:** Cross-cutting resilience utility used by open/mkdir/procfs wrappers.
- **Risks:**  
  - Fixed 2ms budget may be too small under extreme contention on some systems.  
  - Deadline error wraps last `EAGAIN`; callers must treat as transient-related failure.
- **Study notes:** This is a wall-clock retry policy layered on top of library-internal retries; useful when tracing rare flakes.

## `sources/virtualization-containers/podman/vendor/github.com/opencontainers/runc/internal/pathrs/root_pathrslite.go`
- **Purpose:** Root-scoped open/create APIs built on handle-based operations.
- **Important symbols/config:**  
  - `OpenInRoot(root, subpath, flags)`: `pathrs.OpenInRoot` handle + `Reopen` with requested flags.  
  - `CreateInRoot(root, subpath, flags, fileMode uint32)`: ensures parent dirs via `MkdirAllParentInRoot`, then `linux.Openat` with forced `O_CREAT|O_NOFOLLOW`.
  - `fileMode` uses `unix` mode bits, not `os.FileMode`.
- **Dependencies:** `pathrs-lite`, `unix`, `github.com/opencontainers/runc/internal/linux`, internal mkdir/reopen helpers.
- **Integration role:** High-level primitives likely consumed by runc internals for safe rootfs-relative file operations.
- **Risks:**  
  - `os.NewFile` name uses string concatenation `root+"/"+subpath` (label only, not security-critical) that may be misleading if cleaned path differs.  
  - Correctness depends on guarantees from `MkdirAllParentInRoot` about trailing component safety.
- **Study notes:** `CreateInRoot` is the practical culmination of this package’s model: safe parent traversal + non-following final create/openat.


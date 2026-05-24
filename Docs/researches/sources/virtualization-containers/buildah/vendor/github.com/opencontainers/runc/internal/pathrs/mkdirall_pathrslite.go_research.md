# Research: sources/virtualization-containers/buildah/vendor/github.com/opencontainers/runc/internal/pathrs/mkdirall_pathrslite.go

Source group: `group-027794-b5d3fff4dd54`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/runc/internal/pathrs/doc.go`
- **Purpose**: Package-level intent statement for `internal/pathrs`.
- **Important symbols/configuration**: Declares package `pathrs`; documents this as a wrapper layer over `filepath-securejoin` to cover missing `libpathrs`-like features and ease migration.
- **Dependencies**: Conceptual dependency on `filepath-securejoin` and eventual `libpathrs` compatibility goals.
- **Integration role**: Defines architectural boundary: callers use `pathrs` helpers instead of directly mixing securejoin/pathrs-lite semantics.
- **Risks**: Comment describes transitional intent; if implementation diverges from this contract, migration assumptions may break.
- **Study notes**: Treat this package as a compatibility/security shim, not just utility helpers.

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/runc/internal/pathrs/mkdirall.go`
- **Purpose**: `MkdirAllParentInRoot` creates only parent directories inside root and returns `(parentDirHandle, trailingName)`.
- **Important symbols/configuration**:
  - `MkdirAllParentInRoot(root, unsafePath, mode)`.
  - Uses `hallucinateUnsafePath` before `filepath.Split`.
  - Validates trailing component is not empty/root-like.
- **Dependencies**: `fmt`, `os`, `filepath`; internal `hallucinateUnsafePath`; internal `MkdirAllInRoot`.
- **Integration role**: Enables secure “prepare parent then create final inode” flows (used by `CreateInRoot`).
- **Risks**:
  - Caller must safely handle returned trailing component; docs explicitly warn about symlink-follow mistakes.
  - Misuse after split can reintroduce TOCTOU/symlink vulnerabilities.
- **Study notes**: Key detail is pre-split hallucination so dangling-symlink behavior matches legacy expectations.

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/runc/internal/pathrs/mkdirall_pathrslite.go`
- **Purpose**: Safer `MkdirAllInRoot` using `pathrs-lite` handles, mitigating race windows between path resolution and mkdir/open.
- **Important symbols/configuration**:
  - `MkdirAllInRoot(root, unsafePath, mode)`.
  - Calls `hallucinateUnsafePath`.
  - Mode validation: rejects non-permission bits (`mode&^0o7777`), warns and masks unsupported suid/sgid-like bits (`mode &= 0o1777`).
  - Opens `root` with `O_DIRECTORY|O_CLOEXEC`.
  - Wraps operation in `retryEAGAIN`.
- **Dependencies**: `github.com/cyphar/filepath-securejoin/pathrs-lite`, `logrus`, `golang.org/x/sys/unix`, `os`, `fmt`.
- **Integration role**: Core directory-creation primitive for root-scoped filesystem mutation in this package.
- **Risks**:
  - Relies on `hallucinateUnsafePath` compatibility behavior; subtle path normalization differences may affect callers expecting legacy quirks.
  - Warn-only handling for ignored mode bits may hide caller mistakes unless logs are monitored.
- **Study notes**: This file is effectively the hardened backend implementation (as indicated by `_pathrslite` naming).

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/runc/internal/pathrs/path.go`
- **Purpose**: Lexical path helpers plus `hallucinateUnsafePath` compatibility path transformation.
- **Important symbols/configuration**:
  - `IsLexicallyInRoot(root, path)` prefix-based root containment check (expects mostly-clean paths).
  - `LexicallyCleanPath(path)` cleans relative paths by anchoring to `/` first, then relativizing.
  - `LexicallyStripRoot(root, path)` absolute-clean-strip-root-then-clean.
  - `hallucinateUnsafePath(root, unsafePath)`:
    - strips lexical root,
    - runs `securejoin.SecureJoin(root, unsafePath)`,
    - strips root again to return transformed unsafe subpath.
- **Dependencies**: `os`, `filepath`, `strings`, `github.com/cyphar/filepath-securejoin`.
- **Integration role**: Normalization/compatibility layer feeding `MkdirAllInRoot` and parent-creation flows.
- **Risks**:
  - Helpers are lexical, not full symlink-safe checks by themselves.
  - Incorrect assumptions by callers about `IsLexicallyInRoot` can create security bugs.
- **Study notes**: `hallucinateUnsafePath` is the bridge between legacy tolerant path behavior and newer handle-based safe operations.

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/runc/internal/pathrs/procfs_pathrslite.go`
- **Purpose**: One-shot procfs open wrappers that combine pathrs-lite procfs handles with reopen-to-flags semantics.
- **Important symbols/configuration**:
  - `procOpenReopen(openFn, subpath, flags)`.
  - `ProcSelfOpen`, `ProcPidOpen`, `ProcThreadSelfOpen`.
  - `Reopen(file, flags)` wrapper with retry.
  - `ProcThreadSelfOpen` returns extra `procfs.ProcThreadSelfCloser` and ensures closer is called on error.
- **Dependencies**: `pathrs-lite`, `pathrs-lite/procfs`, `os`, `fmt`; retry helpers.
- **Integration role**: Standardizes procfs access patterns for call sites needing safe handle acquisition plus desired open flags.
- **Risks**:
  - `ProcThreadSelfOpen` requires caller-managed lifecycle for returned closer; mishandling could leak thread-pinned resources.
  - Reopen failures are wrapped with handle name, but retry deadline limits still apply.
- **Study notes**: This centralizes subtle procfs handling so callers avoid duplicating error-prone closer/reopen patterns.

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/runc/internal/pathrs/retry.go`
- **Purpose**: Generic retry-on-`EAGAIN` helpers with wall-clock deadline.
- **Important symbols/configuration**:
  - `const retryDeadline = 2 * time.Millisecond`.
  - `retryEAGAIN[T any](fn func() (T, error))`.
  - `retryEAGAIN2[T1, T2 any](fn func() (T1, T2, error))`.
  - Deadline rationale documented from stress-testing latency observations.
- **Dependencies**: `errors`, `fmt`, `time`, `golang.org/x/sys/unix`.
- **Integration role**: Cross-cutting resilience layer used by root/procfs/pathrs-lite operations to smooth transient openat2-related `EAGAIN`.
- **Risks**:
  - Fixed 2ms deadline may be insufficient on pathological/slow systems, producing user-visible failures.
  - Tight retry loops have no sleep/backoff (good for latency, potentially CPU-spiky under extreme contention).
- **Study notes**: Generic implementation via Go type parameters keeps wrappers concise and consistent.

### `sources/virtualization-containers/buildah/vendor/github.com/opencontainers/runc/internal/pathrs/root_pathrslite.go`
- **Purpose**: Root-scoped open/create helpers built on pathrs-lite + safe reopen/openat patterns.
- **Important symbols/configuration**:
  - `OpenInRoot(root, subpath, flags)`: obtains handle via `pathrs.OpenInRoot`, then `Reopen` with requested flags.
  - `CreateInRoot(root, subpath, flags, fileMode)`:
    - calls `MkdirAllParentInRoot(..., 0o755)`,
    - forces `O_CREAT|O_NOFOLLOW`,
    - performs `linux.Openat` on returned parent dirfd + basename.
- **Dependencies**: `pathrs-lite`, `golang.org/x/sys/unix`, internal `linux.Openat`, internal mkdir/retry helpers.
- **Integration role**: High-level API for safe file open/create under container rootfs boundaries.
- **Risks**:
  - `CreateInRoot` depends on caller-provided `flags` correctness beyond forced bits (e.g., whether `O_EXCL` is needed).
  - Returned file name is synthetic (`root+"/"+subpath`), which may not reflect kernel-resolved canonical path.
- **Study notes**: Security-critical pattern is “safe parent handle + basename openat + `O_NOFOLLOW`”.


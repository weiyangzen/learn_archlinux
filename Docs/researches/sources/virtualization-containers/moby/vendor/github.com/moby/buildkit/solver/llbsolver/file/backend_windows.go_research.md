# Research: sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/file/backend_windows.go

Source group: `group-033619-a10c75196bd2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/file/backend.go`

**Purpose**
Implements core FileOp execution primitives (`mkdir`, `mkfile`, `symlink`, `rm`, `copy`) against mounted snapshot roots, then exposes them through `Backend` methods used by BuildKit’s file solver.

**Important symbols/configuration**
- `timestampToTime(ts int64)`: protobuf-style nanoseconds to `*time.Time`; `-1` means “unset”.
- `mkdir`, `mkfile`, `symlink`: path resolution via `fs.RootPath`, ownership via `mapUserToChowner`, timestamp via `copy.Utimes`.
- `rm`/`rmPath`: wildcard-aware delete (`copy.ResolveWildcards`) with `AllowNotFound` and `AllowWildcard`.
- `docopy`: main copy engine; honors:
  - include/exclude patterns
  - `ModeStr`/`Mode`
  - `DirCopyContents`
  - `FollowSymlink`
  - `AlwaysReplaceExistingDestPaths`
  - wildcard behavior (`AllowWildcard`, `AllowEmptyWildcard`)
  - optional `AttemptUnpackDockerCompatibility` path to `unpack(...)`
- `Backend` + `ReadUserCallback`: abstracts user/group resolution from mounts.
- `cleanPath`: normalizes while preserving trailing `/.` or `/`.

**Dependencies**
- BuildKit internals: `snapshot`, `fileoptypes`, `pb`.
- Filesystem helpers: `continuity/fs`, `fsutil/copy`.
- Identity mapping: `moby/sys/user`.
- Error wrapping: `pkg/errors`.

**Integration role**
Acts as the OS-neutral coordinator for file ops: mounts refs, resolves ownership, applies action options, and dispatches platform-specific behavior through `mapUserToChowner` and `platformCopy`.

**Risks**
- `xattr` copy failures are logged and suppressed (`xattrErrorHandler`), potentially hiding metadata drift.
- `os.RemoveAll` in `rmPath` is destructive; correctness relies on `RootPath` confinement + path cleaning.
- `CreateDestPath=false` fails fast if parent missing; behavior-sensitive for callers expecting implicit parent creation.
- Error path rewriting trims root prefixes, improving UX but can obscure full host paths during deep debugging.

**Study notes**
- Trace `pb.FileActionCopy` fields to understand Dockerfile `COPY/ADD` compatibility behavior.
- Compare wildcard/path normalization edge cases with `cleanPath` + `ResolveWildcards`.
- Verify where `readUser` callback is supplied; it is a key policy injection point.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/file/backend_unix.go`

**Purpose**
Unix-specific implementations for ownership mapping and copy dispatch.

**Important symbols/configuration**
- `mapUserToChowner(user, idmap)`:
  - If `user == nil`, preserves existing ownership when available.
  - If ownership is absent and `idmap` exists, maps container root `(0,0)` to host IDs.
  - If `user` provided, maps explicit UID/GID through `idmap.ToHost`.
- `platformCopy(...)` directly calls `copy.Copy(...)`.

**Dependencies**
- `moby/sys/user` for identity mapping.
- `fsutil/copy` for chown/copy callback contract.

**Integration role**
Provides the Unix branch behind shared backend logic, ensuring correct host UID/GID translation for rootless/userns cases.

**Risks**
- Mapping errors (`ToHost`) hard-fail file operations.
- Subtle semantics when `user=nil`: ownership can vary based on existing file metadata and presence of `idmap`.

**Study notes**
- This is the critical path for user namespace correctness; pair with tests around rootless builds and chown behavior.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/file/backend_windows.go`

**Purpose**
Windows-specific ownership mapping and protected-folder-safe copy behavior.

**Important symbols/configuration**
- `mapUserToChowner`:
  - Defaults to `ContainerAdministratorSidString` when SID is missing.
  - Uses explicit SID when provided.
- `platformCopy`:
  - When copying from mount root (`src == "\"` after clean), excludes:
    - `System Volume Information`
    - `WcSandboxState`

**Dependencies**
- `buildkit/util/windows` for admin SID constant.
- `fsutil/copy` for exclusion patterns and copy execution.

**Integration role**
Prevents common Windows snapshot copy failures (“Access is denied”) and aligns ownership semantics with SID-based model.

**Risks**
- Exclusion only applies at mount-root copy; other source paths won’t auto-filter protected dirs.
- SID-defaulting to container admin may differ from least-privilege expectations.

**Study notes**
- Important for parity with Linux behavior while respecting Windows filesystem/security quirks.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/file/refmanager.go`

**Purpose**
Manages conversion between file-op refs and mounted snapshots, including mutable ref lifecycle for commit/release.

**Important symbols/configuration**
- `RefManager.Prepare(...)`:
  - Accepts `cache.ImmutableRef` or `nil`.
  - Readonly + immutable ref: mount directly.
  - Otherwise creates mutable ref via `cm.New(..., cache.WithDescription(desc), cache.CachePolicyRetain)`.
  - On error path, resets cache policy to default and releases mutable ref.
- `Commit(...)`: requires active mutable ref and commits it.
- `Mount` struct wraps `snapshot.Mountable`, optional `cache.MutableRef`, and readonly flag.

**Dependencies**
- BuildKit cache/session/snapshot abstractions.
- `bklog` for cleanup-path logging.

**Integration role**
Bridges solver-level file ops with cache/mount management, ensuring writes happen on mutable refs and are committable.

**Risks**
- Mis-typed mount/ref inputs error out at runtime (`invalid mount/ref type`).
- Forgetting `Release` in callers can leak resources.
- Cleanup path depends on deferred behavior; failures there are logged but not fatal.

**Study notes**
- Key for understanding when file ops mutate cache state versus operate read-only.
- Follow `cache.CachePolicyRetain` implications on GC behavior.

---

## `sources/virtualization-containers/moby/vendor/github.com/moby/buildkit/solver/llbsolver/file/unpack.go`

**Purpose**
Implements Docker-compatible “attempt unpack if source is archive” behavior used by copy actions.

**Important symbols/configuration**
- `unpack(...)`:
  - Resolves source/destination under roots (`fs.RootPath`).
  - Detects archive via `isArchivePath`.
  - Ensures destination exists (`copy.MkdirAll` with chown/time).
  - Untars through `chrootarchive.Untar` with `archive.TarOptions`.
  - Applies `BestEffortXattrs`, optional `IDMap`, optional `ChownOpts`.
- `isArchivePath(path)`:
  - Rejects non-regular files.
  - Opens stream via `compression.DecompressStream`.
  - Treats file as archive if first tar header can be read.

**Dependencies**
- `moby/go-archive`, `chrootarchive`, `compression`.
- `continuity/fs`, `fsutil/copy`, identity mapping package.

**Integration role**
Used from `docopy` as a fast path for `AttemptUnpackDockerCompatibility`; if unpack succeeds, normal file copy is skipped.

**Risks**
- Archive detection is heuristic (`tar.Reader.Next()`), so malformed/edge archives may fall back silently.
- `BestEffortXattrs` may mask metadata application failures.
- Untar into destination is high-impact; path safety depends on chrootarchive guarantees.

**Study notes**
- Review Docker `ADD` compatibility expectations to understand when this path should trigger.
- Security posture depends on `chrootarchive.Untar` hardening; worth auditing separately.


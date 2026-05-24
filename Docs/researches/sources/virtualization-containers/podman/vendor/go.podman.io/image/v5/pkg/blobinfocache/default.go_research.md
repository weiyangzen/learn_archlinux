# Research: sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/pkg/blobinfocache/default.go

Source group: `group-035701-c2dfb2cb4e75`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/podman/vendor/go.podman.io/image/v5/pkg/blobinfocache/default.go`

**Purpose**
- Chooses and initializes the default `BlobInfoCache` backend for Podman image operations.
- Prefers persistent SQLite cache on disk; falls back to in-memory cache when path resolution or filesystem setup fails.
- Provides cleanup helper for removing the default cache directory.

**Important symbols / configuration**
- `blobInfoCacheFilename = "blob-info-cache-v1.sqlite"`: versioned cache filename; version bump required for incompatible schema/format changes.
- `systemBlobInfoCacheDir = "/var/lib/containers/cache"`: root-user cache directory.
- `blobInfoCacheDir(sys, euid)`:
  - Honors `sys.BlobInfoCacheDir` override first.
  - For `euid == 0`, uses system path, optionally prefixed by `sys.RootForImplicitAbsolutePaths`.
  - For non-root, uses `XDG_DATA_HOME`, else `HOME/.local/share`, then appends `containers/cache`.
- `DefaultCache(sys)`:
  - Resolves directory via `rootless.GetRootlessEUID()`.
  - Creates dir with `0700`.
  - Attempts `sqlite.New(path)`, otherwise returns `memory.New()`.
  - Debug logs describe fallback reason.
- `CleanupDefaultCache(sys)`:
  - Removes resolved cache dir via `os.RemoveAll`.
  - Mirrors non-fatal behavior when dir cannot be resolved.

**Dependencies**
- Internal/backends: `blobinfocache/memory`, `blobinfocache/sqlite`.
- Context/config: `types.SystemContext`.
- Privilege detection: `internal/rootless.GetRootlessEUID()`.
- OS/path/env: `os`, `filepath`.
- Diagnostics: `logrus`.

**Integration role**
- Acts as the entry-point policy layer between callers and cache implementations.
- Encapsulates platform/user-context path selection and backend fallback logic, so image-copy consumers can use cache without handling storage errors directly.
- Supports rootless and chroot-like environments through `SystemContext` overrides.

**Risks / edge cases**
- Windows note: `os.Geteuid()` behavior may lead to “unprivileged” path branch; if `HOME` and `XDG_DATA_HOME` are missing, persistent cache is unavailable (memory fallback).
- Broad `CleanupDefaultCache` uses `RemoveAll` on resolved dir; safety depends on correct `SystemContext` overrides.
- Silent degradation to memory cache may reduce performance/persistence while only visible in debug logs.

**Study notes**
- Compare path logic with container storage rootless graph root logic (comment references libpod behavior mirror).
- Track cache schema/version coupling through `blob-info-cache-v1.sqlite`.
- Review `sqlite.New` and cache interface semantics to understand concurrency, lifecycle, and durability guarantees.


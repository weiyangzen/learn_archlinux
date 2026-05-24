# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/pkg/blobinfocache/default.go

Source group: `group-037510-e488a26c2551`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/skopeo/vendor/go.podman.io/image/v5/pkg/blobinfocache/default.go`

### Purpose
Selects and initializes the **default blob info cache** implementation for `go.podman.io/image/v5`, preferring a persistent SQLite-backed cache on disk and falling back to an in-memory cache when path resolution or filesystem setup fails.

### Important Symbols / Configuration
- `blobInfoCacheFilename = "blob-info-cache-v1.sqlite"`
  - Versioned cache filename; comment indicates bumping version on incompatible format change.
- `systemBlobInfoCacheDir = "/var/lib/containers/cache"`
  - Root-user default cache directory.
- `blobInfoCacheDir(sys *types.SystemContext, euid int) (string, error)`
  - Directory resolution logic:
  - Uses `sys.BlobInfoCacheDir` override if set.
  - For `euid == 0`, uses `/var/lib/containers/cache` (optionally prefixed by `sys.RootForImplicitAbsolutePaths`).
  - For non-root, uses `XDG_DATA_HOME` or fallback `$HOME/.local/share`, then appends `containers/cache`.
- `DefaultCache(sys *types.SystemContext) types.BlobInfoCache`
  - Builds dir, ensures it exists (`0700`), creates SQLite cache, else falls back to `memory.New()`.
- `CleanupDefaultCache(sys *types.SystemContext) error`
  - Removes computed cache directory via `os.RemoveAll`; intentionally no-op on dir-resolution failure.

### Dependencies
- Internal/local packages:
  - `internal/rootless` (`GetRootlessEUID`)
  - `pkg/blobinfocache/memory`
  - `pkg/blobinfocache/sqlite`
  - `types` (`SystemContext`, `BlobInfoCache`)
- External:
  - `github.com/sirupsen/logrus` for debug logging.
  - Standard library: `os`, `filepath`, `fmt`.

### Integration Role
This file is the **policy and bootstrap layer** for cache backend selection:
- Centralizes default cache location strategy (root vs rootless vs explicit override).
- Ensures callers can always proceed with a `BlobInfoCache` (persistent if possible, volatile otherwise).
- Mirrors rootless storage path behavior to align with broader container storage conventions.

### Risks / Edge Cases
- Silent persistence degradation: failures only log at debug level; runtime continues with memory cache, which may hide performance/caching regressions.
- `CleanupDefaultCache` uses `RemoveAll(dir)`; incorrect `SystemContext` overrides could delete unexpected directories.
- Windows note: `os.Geteuid()` behavior (`-1`) can force unprivileged path logic and memory fallback if env vars are missing.
- Directory mode fixed to `0700`; secure by default but may conflict with shared-access expectations.

### Study Notes
- Good example of “best-effort persistent cache + safe fallback” design.
- `SystemContext` is the key customization surface (`BlobInfoCacheDir`, `RootForImplicitAbsolutePaths`).
- The comments document explicit tradeoff: no global singleton DB connection to avoid long-lived FD usage despite minor performance cost.


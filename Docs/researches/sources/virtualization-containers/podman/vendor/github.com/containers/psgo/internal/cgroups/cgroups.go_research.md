# Research: sources/virtualization-containers/podman/vendor/github.com/containers/psgo/internal/cgroups/cgroups.go

Source group: `group-035173-ee076b1a8bfc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/podman/vendor/github.com/containers/psgo/internal/cgroups/cgroups.go`

### Purpose
Provides a tiny, cached runtime check for whether the host is using unified cgroup v2 mode, by inspecting the filesystem type mounted at `/sys/fs/cgroup`.

### Important symbols / configuration
- `CgroupRoot = "/sys/fs/cgroup"`  
  Hardcoded probe path for cgroup mount root.
- `cgroup2SuperMagic = 0x63677270`  
  Magic number used to identify cgroup v2 filesystem type from `statfs`.
- Package-level cache state:
  - `isUnifiedOnce sync.Once`
  - `isUnified bool`
  - `isUnifiedErr error`
- `IsCgroup2UnifiedMode() (bool, error)`  
  Executes probe once, then returns cached result/error on later calls.

### Dependencies
- `sync` for `sync.Once` thread-safe one-time initialization.
- `syscall` for `Statfs` and `Statfs_t` (low-level kernel FS metadata query).

### Integration role
This is a foundational environment-detection helper for `psgo` internals (vendored in Podman). Other logic can branch on cgroup v1 vs v2 semantics without repeatedly hitting the kernel, and with concurrency safety.

### Risks / edge cases
- Global cache is process-lifetime fixed; if mount state changes after first call, result is stale.
- Uses `syscall` directly (older low-level API); portability/maintenance concerns may exist versus `golang.org/x/sys/unix`.
- Hardcoded `CgroupRoot` assumes standard Linux layout.
- If `Statfs` fails once, that error is cached permanently.

### Study notes
- The pattern (`sync.Once` + cached value/error) is idiomatic for cheap, immutable environment probes.
- `st.Type == cgroup2SuperMagic` is the key detection condition.
- Since this is vendored code, upstream changes in `containers/psgo` may supersede local behavior during dependency updates.


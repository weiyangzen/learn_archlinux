# Research: sources/virtualization-containers/containerd/core/runtime/opts/opts_linux.go

Source group: `group-028405-6870b785a692`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/core/runtime/opts/opts_linux.go`

### Purpose
Implements a Linux-specific namespace deletion hook: `WithNamespaceCgroupDeletion` removes the cgroup directory associated with a containerd namespace when that namespace is deleted.

### Important Symbols / Configuration
- `WithNamespaceCgroupDeletion(ctx context.Context, i *namespaces.DeleteInfo) error`
  - Uses `i.Name` as the cgroup path/key.
  - Branches on cgroup mode:
    - `cgroups.Unified` (cgroup v2): `cgroup2.Load(i.Name)` then `Delete()`.
    - Otherwise (cgroup v1): `cgroup1.Load(cgroup1.StaticPath(i.Name))` then `Delete()`.
- Special-case handling:
  - For v1, `cgroup1.ErrCgroupDeleted` is treated as non-fatal (`nil`), making deletion idempotent for already-removed cgroups.

### Dependencies
- `github.com/containerd/cgroups/v3` for mode detection.
- `github.com/containerd/cgroups/v3/cgroup1` and `.../cgroup2` for loading/deleting cgroups.
- `github.com/containerd/containerd/v2/pkg/namespaces` for namespace deletion metadata.

### Integration Role
This function is an option/hook in containerd runtime namespace lifecycle logic. It ties namespace cleanup to host resource cleanup, preventing stale cgroup directories after namespace removal.

### Risks / Edge Cases
- In cgroup v2 path, missing/nonexistent cgroup errors are not normalized the way v1 is; behavior depends on `cgroup2.Load` error semantics.
- Failure to load/delete cgroup aborts hook with error, which may affect higher-level namespace deletion flow depending on caller policy.
- Namespace name is directly used as cgroup path identifier; correctness relies on upstream namespace naming/path expectations.

### Study Notes
- Compare with non-Linux or adjacent opts files to see if cleanup hooks are consistently composed.
- Verify caller behavior on returned errors to understand whether cgroup cleanup failure blocks namespace deletion or is logged/retried.
- Check cgroup2 package for equivalent “already deleted” error handling to assess idempotency parity with v1.


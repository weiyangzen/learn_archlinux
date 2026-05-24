# Research: sources/virtualization-containers/runc/tests/cmd/remap-rootfs/remap-rootfs.go

Source group: `group-037059-2630815fe1c1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/runc/tests/cmd/remap-rootfs/remap-rootfs.go`

### Purpose
Test-only CLI helper for `runc` integration tests. It rewrites ownership of every non-symlink entry in an OCI bundle’s `rootfs` so on-disk UID/GID ownership matches the bundle’s user namespace mappings from `config.json`.

### Important symbols and configuration
- `usage`: explains intent, trust assumptions, and non-idempotent behavior.
- `toHostID(mappings, id)`: maps container ID to host ID using OCI `LinuxIDMapping` ranges.
- `inodeID` + `toInodeID`: tracks `(dev,inode)` to avoid re-chowning hard-linked files.
- `remapRootfs(root, uidMap, gidMap)`:
  - Walks filesystem via `filepath.Walk`.
  - Skips symlinks.
  - Skips previously seen hard-links.
  - Computes new UID/GID using mapping tables.
  - Skips unmappable files with a diagnostic print.
  - Applies `os.Lchown`, then `os.Chmod` to restore setuid/setgid bits potentially cleared by chown.
- `main()`:
  - Requires exactly one bundle path.
  - Loads `bundle/config.json` into `specs.Spec`.
  - Validates `spec.Root` and `spec.Linux`.
  - Uses `spec.Linux.UIDMappings`/`GIDMappings`; no-op if both empty.

### Dependencies
- Standard library: filesystem traversal/stat/chown/chmod, JSON decode, path handling, CLI process/error I/O.
- `github.com/urfave/cli/v3`: command wiring and argument handling.
- `github.com/opencontainers/runtime-spec/specs-go`: OCI spec structs (`Spec`, `LinuxIDMapping`).

### Integration role
Lives under `tests/cmd`, so it is auxiliary test infrastructure, not runtime container logic. It prepares test bundles to match configured user namespaces before executing integration scenarios that require correct ownership semantics.

### Risks and edge cases
- Mapping logic appears suspicious: `toHostID` returns `m.HostID + id`; correct range translation is usually `m.HostID + (id - m.ContainerID)`. Non-zero `ContainerID` ranges may remap incorrectly.
- Non-idempotent by design; repeated runs or changed mappings can corrupt expected ownership.
- Trust assumption on bundle/config means malformed or hostile input is not hardened.
- Uses `filepath.Join(bundle, spec.Root.Path)`; absolute `Root.Path` bypasses `bundle` prefix (acceptable in trusted-test context, risky otherwise).
- Type assertion `info.Sys().(*syscall.Stat_t)` assumes Unix stat backend.

### Study notes
- Compare behavior against OCI ID-mapping semantics to confirm whether the potential offset bug is intentional/test-limited or an actual defect.
- Check test fixtures for mappings always starting at container ID 0; that would mask the offset issue.
- Review where this tool is invoked in integration scripts to understand expectations around skipped unmappable files.


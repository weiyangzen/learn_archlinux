# Research: sources/virtualization-containers/containerd/plugins/snapshots/lcow/lcow.go

Source group: `group-028615-27ca1b1b9381`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/containerd/plugins/snapshots/lcow/lcow.go`

### Purpose
Implements a Windows-only containerd snapshotter plugin (`ID: windows-lcow`) for Linux Containers on Windows (LCOW).  
It manages snapshot metadata, snapshot directories, mount descriptors, and LCOW scratch disk (`sandbox.vhdx`) creation/reuse.

### Important symbols and configuration
- `init()` registers snapshot plugin and declares platform as `linux/<GOARCH>`.
- `snapshotter` struct:
  - `root`: storage root path.
  - `ms`: `storage.MetaStore` for snapshot metadata (`metadata.db`).
  - `scratchLock`: mutex to serialize scratch VHD cache creation.
- Labels controlling behavior:
  - `rootfsSizeLabel`: scratch disk size in GB.
  - `rootfsLocLabel`: external directory for scratch cache.
  - `reuseScratchLabel`: `"true"` enables shared scratch behavior.
  - `reuseScratchOwnerKeyLabel`: owner snapshot lookup key for sharing.
- Key methods:
  - Lifecycle/metadata: `Stat`, `Update`, `Usage`, `Walk`, `Close`.
  - Snapshot ops: `Prepare`, `View`, `Commit`, `Remove`, `Mounts`.
  - Internal helpers: `createSnapshot`, `handleSharing`, `openOrCreateScratch`, `mounts`.

### Dependencies
- Windows/container stack:
  - `github.com/Microsoft/go-winio/pkg/fs` (filesystem type check).
  - `github.com/Microsoft/hcsshim/pkg/go-runhcs` (create scratch VHDX).
- containerd internals:
  - `snapshots`, `storage`, `mount`, plugin registry/types.
- Utility/runtime:
  - `continuity/fs` for disk usage, standard `os/io/path/filepath/sync/time`.

### Integration role
- Serves as the LCOW snapshot backend used by containerd snapshot APIs.
- Produces mount records of type `lcow-layer` with:
  - `ro`/`rw` option by snapshot kind.
  - `ParentLayerPaths` JSON option for parent chain.
- Uses metadata transactions for consistency; performs filesystem mutations around transaction boundaries (e.g., remove via rename to `rm-*` then delete).

### Risks and edge cases
- `NewSnapshotter` checks NTFS **before** creating `root`; if `root` does not exist yet, filesystem detection may fail depending on host behavior.
- Scratch reuse owner lookup uses substring match (`strings.Contains(info.Name, id)`), which may be ambiguous if names overlap.
- `openOrCreateScratch` temp file is always created under `s.root`, even when final scratch location is overridden by `rootfsLocLabel`.
- Label parse for `rootfsSizeLabel` ignores parse errors (`ParseInt` error dropped), silently falling back to `0`.
- `handleSharing` assumes `mounts[0]` exists; no explicit length check.
- Concurrent readers are protected only for scratch creation path; other race windows depend on external snapshot lifecycle correctness.

### Study notes
- Snapshot directory layout: `<root>/snapshots/<id>/...`, plus `<root>/metadata.db`.
- Active snapshot creation is optimized to avoid unnecessary per-layer scratch VHD creation for unpack/extract layers.
- Shared scratch uses symlink to another snapshot’s `sandbox.vhdx`, relying on downstream ref-count/mount behavior.
- `Remove` uses safe-ish two-phase cleanup (`rename` then `RemoveAll`), with warning logs on cleanup failure.


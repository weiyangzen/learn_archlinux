# Research: sources/virtualization-containers/containerd/cmd/ctr/commands/snapshots/snapshots.go

Source group: `group-028342-51617e6d3131`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/containerd/cmd/ctr/commands/snapshots/snapshots.go`

**Purpose**
- Defines the `ctr snapshots` CLI command group and most subcommands for snapshot lifecycle operations in containerd: list, diff, usage, delete, prepare/view, mounts, commit, tree, info, label, unpack.
- Bridges user CLI inputs to `SnapshotService`, `DiffService`, `ContentStore`, image unpacking, and mount activation.

**Important symbols / configuration**
- `Command`: top-level `cli.Command` registering snapshot subcommands and shared snapshotter flags.
- `listCommand`, `usageCommand`, `removeCommand`, `prepareCommand`, `viewCommand`, `mountCommand`, `commitCommand`, `treeCommand`, `infoCommand`, `setLabelCommand`, `diffCommand`, `unpackCommand`: primary command handlers.
- `withMounts(...)`: helper that handles active vs committed snapshots (direct mounts vs temporary read-only view) for diff operations.
- `snapshotTree`, `snapshotTreeNode`, `printTree`, `printNode`: in-memory parent/child graph for `tree` output.
- Label behavior:
  - GC root label (`containerd.io/gc.root`) set in `prepare`, `commit`, and optional `diff --keep`.
  - `setLabelCommand` updates snapshot labels via field paths like `labels.<key>`.
- Key flags:
  - `diff`: `--media-type`, `--ref`, `--keep`, `--label`.
  - `usage`: `-b` for raw bytes.
  - `prepare`/`view`: `--target`, `--mounts`.
  - `mounts`: `--temp` to request temporary activation through mount manager.
  - `unpack`: `--sync-fs`.

**Dependencies**
- External libs: `urfave/cli/v2`, OCI spec/digest packages.
- containerd internals:
  - `cmd/ctr/commands` for client/context setup, label parsing, JSON output.
  - `core/snapshots`, `core/mount`, `core/diff`, `core/content`.
  - `pkg/rootfs` for parent-based diff creation.
  - `pkg/progress` for human-readable size formatting.
  - `errdefs` for feature-detection fallback (`IsNotImplemented`).

**Integration role**
- Acts as the CLI façade for snapshotter-backed storage workflows.
- Connects snapshot operations to content/diff pipelines (`diff` emits blob content to stdout).
- Supports image-to-snapshot materialization (`unpack`) by matching manifest digest against `ListImages`.
- Uses leases and GC labels to control object lifetime during transient operations.

**Risks / edge cases**
- `withMounts` defers `sn.Remove(ctx, key)` but ignores remove errors; temporary view cleanup failures may be silent.
- `tree` output depends on walk order and stores children unsorted; output is deterministic only if backend walk ordering is stable.
- `printMounts` is Unix-oriented (`FIXME` noted), so portability is limited.
- `unpack` scans all images and unpacks first digest match; digest collisions across namespaces/tags may make intent ambiguous.
- `setLabelCommand` output label order is map-iteration order (non-deterministic).

**Study notes**
- Good file for understanding how `ctr` commands are wired: `commands.NewClient(...)` pattern + shared context cancellation.
- Compare `diff` code path with `rootfs.CreateDiff` and `DiffService.Compare` to understand parent-based vs explicit A/B snapshot diffs.
- The GC label usage here is important for lifecycle semantics; track where GC roots are later removed in other command flows.
- Follow `mount manager Activate` behavior to see how snapshot mounts are converted into system mounts when available.


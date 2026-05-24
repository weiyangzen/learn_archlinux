# Research: sources/virtualization-containers/containerd/vendor/github.com/containerd/zfs/v2/codecov.yml

Source group: `group-028797-86ff18a840a6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/zfs/v2/.gitignore`
- Purpose: Ignores local build/test artifacts and local vendoring noise for this vendored submodule.
- Important symbols/configuration: `*.test` (Go test binaries), `/vendor/` (module-vendor dir for local development in vendor mode).
- Dependencies: None at runtime; affects Git hygiene only.
- Integration role: Keeps upstream `containerd/zfs` tree clean when developing/testing inside vendor copies.
- Risks: If local workflows rely on checking in nested `vendor/`, this ignore rule can hide expected changes.
- Study notes: Confirms project expects occasional direct local development despite being vendored.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/zfs/v2/LICENSE`
- Purpose: Apache License 2.0 legal terms for the `containerd/zfs` subproject.
- Important symbols/configuration: Standard Apache-2.0 sections (copyright grant, patent grant, redistribution conditions, warranty disclaimer).
- Dependencies: Legal dependency for redistribution/compliance, not code.
- Integration role: Governs how this vendored component may be used/modified/distributed within containerd and downstream packages.
- Risks: Compliance risk if NOTICE/license propagation requirements are missed in redistribution.
- Study notes: Patent termination clause and attribution requirements are the key operational compliance points.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/zfs/v2/README.md`
- Purpose: High-level usage and operational setup for the ZFS snapshotter plugin.
- Important symbols/configuration: Required mountpoint pattern `/var/lib/containerd/io.containerd.snapshotter.v1.zfs` (when containerd root is `/var/lib/containerd`), snapshotter selector `--snapshotter=zfs`.
- Dependencies: ZFS filesystem configured on host; containerd with built-in snapshotter (since 1.1); Linux tested, FreeBSD expected compatible.
- Integration role: Operator-facing contract for enabling and using this snapshotter in containerd runtime flows.
- Risks: Misconfigured ZFS mountpoint/root pairing will prevent plugin from functioning.
- Study notes: “Built-in by default” means no proxy snapshotter process; focus is filesystem prep and runtime flag selection.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/zfs/v2/codecov.yml`
- Purpose: Minimal Codecov behavior config.
- Important symbols/configuration: `comment: false` disables automated PR comments from Codecov.
- Dependencies: CI/reporting tooling only.
- Integration role: Reduces noise in review workflows while still allowing coverage upload/reporting.
- Risks: Less visibility for coverage deltas in PR discussion threads.
- Study notes: Very intentional minimalism; coverage feedback likely consumed via checks/dashboard instead of comments.

## `sources/virtualization-containers/containerd/vendor/github.com/containerd/zfs/v2/zfs.go`
- Purpose: Implements containerd `snapshots.Snapshotter` backed by ZFS datasets/snapshots (Linux/FreeBSD build tag).
- Important symbols/configuration:
- `snapshotSuffix = "snapshot"`: committed state naming (`<dataset>/<id>@snapshot`).
- `maxSnapshotSize int64 = math.MaxInt64`: guard converting ZFS `Used` into snapshot usage.
- `snapshotter` struct: holds root `*zfs.Dataset` and metadata DB `*storage.MetaStore`.
- `NewSnapshotter(root)`: validates `root` is mounted as ZFS, resolves dataset from mount source, opens `metadata.db`.
- ZFS create/clone props: `mountpoint=legacy` (no auto mount management by ZFS).
- Core API methods: `Prepare`, `View`, `Commit`, `Mounts`, `Remove`, `Stat`, `Usage`, `Walk`, `Update`, `Close`.
- Dependencies:
- containerd packages: `core/mount`, `core/snapshots`, `core/snapshots/storage`.
- logging: `github.com/containerd/log`.
- ZFS bindings: `github.com/mistifyio/go-zfs/v3`.
- Go stdlib: `context`, `fmt`, `math`, `filepath`.
- Integration role:
- Bridges containerd snapshot metadata transactions with concrete ZFS dataset lifecycle.
- Uses metastore transaction boundaries plus compensating cleanup (destroy dataset/snapshot on commit failure paths).
- Returns `mount.Mount{Type:"zfs", Source:<dataset>, Options:["ro"] for views}` for runtime mount recovery/usage.
- Risks:
- Remove path notes known limitation: rollback cannot restore already-deleted ZFS datasets (`FIXME` comment).
- `Mounts()` always returns writable mount options (`readonly=false`), which may not reflect view/read-only intent.
- Correct operation depends on strict naming and parent chain assumptions (`ParentIDs[0]` clone source).
- Storage and ZFS operations are not truly atomic across systems; cleanup is best-effort on partial failures.
- Study notes:
- Transaction pattern is consistent: open metastore txn, perform metadata mutation, apply ZFS mutation, commit metadata, cleanup on failure.
- Committed snapshots map to ZFS snapshot objects; active/view map to clone/filesystem datasets.
- `Usage` only recalculates live usage for active snapshots; committed usage comes from stored metadata unless updated at commit time.


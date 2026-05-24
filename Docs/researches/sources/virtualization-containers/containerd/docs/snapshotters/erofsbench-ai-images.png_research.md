# Research: sources/virtualization-containers/containerd/docs/snapshotters/erofsbench-ai-images.png

Source group: `group-028438-4d770842596d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/containerd/docs/snapshotters/README.md`
- **Purpose:** Top-level map of containerd snapshotter ecosystem: core plugins, non-core plugins, and mount contract details.
- **Important symbols/config:** Snapshotter names (`overlayfs`, `native`, `blockfile`, `devmapper`, `btrfs`, `zfs`, `erofs`, deprecated `aufs`), plugin root path expectations for FS-specific drivers, and mount fields (`type`, `source`, optional `target`, `options`).
- **Dependencies:** Kernel/filesystem support per snapshotter (OverlayFS, btrfs, ZFS, EROFS), and runtime tools (`ctr plugins ls`, `nerdctl info`) for discovery.
- **Integration role:** Entry doc that routes readers to per-snapshotter docs and clarifies multi-mount behavior for rootfs assembly.
- **Risks:** Using deprecated/removed drivers (`aufs` removed in containerd 2.0), misconfigured plugin root filesystem type, and bind mounts failing if mount target path is not created by earlier mounts.
- **Study notes:** Treat this as the taxonomy + invariants doc before deep-diving into specific snapshotter behavior.

### `sources/virtualization-containers/containerd/docs/snapshotters/blockfile.md`
- **Purpose:** Explains blockfile snapshotter for VM-oriented container execution where host directory bind-mounts are not viable.
- **Important symbols/config:** `[plugins.'io.containerd.snapshotter.v1.blockfile']` keys: `root_path`, `scratch_file`, `fs_type` (`ext4`/`xfs`), `mount_options`, `recreate_scratch`.
- **Dependencies:** Loopback or VM block-device attach capability, prebuilt scratch image file, filesystem tools (`dd`, `mkfs`), containerd snapshotter selection (`--snapshotter blockfile` / `WithSnapshotter`).
- **Integration role:** Replaces directory-based layer materialization with per-layer block image cloning + mount/apply/unmount flow; final artifact is a mountable/attachable disk image.
- **Risks:** Copy-per-layer I/O cost, scratch-file lifecycle issues, permissions on `root_path`, slower behavior on non-sparse-supporting filesystems, and operational complexity vs overlayfs.
- **Study notes:** Compare against `virtiofs`/`9p`/`devmapper` to choose VM data path based on performance vs operational simplicity.

### `sources/virtualization-containers/containerd/docs/snapshotters/devmapper.md`
- **Purpose:** Documents devmapper snapshotter using thin-provisioned device-mapper snapshots.
- **Important symbols/config:** Required keys: `root_path`, `pool_name`, `base_image_size`; optional `async_remove`, `discard_blocks`, `fs_type`, `fs_options`.
- **Dependencies:** Preconfigured dm thin-pool, `dmsetup` (>= 1.02.110), Linux device-mapper stack, and consistent pool naming under `/dev/mapper`.
- **Integration role:** Snapshotter backend for CoW block snapshots; used via standard pull/run snapshotter selection (`--snapshotter devmapper`).
- **Risks:** Loopback setup is explicitly non-production and slow; thin-pool misprovisioning can break pulls/runs; discard settings can affect reclaim/perf; config snippet conventions differ across sections (watch plugin path naming).
- **Study notes:** The value here is production-grade block snapshotting, but setup discipline is higher than overlayfs/native.

### `sources/virtualization-containers/containerd/docs/snapshotters/erofs.md`
- **Purpose:** Deep technical spec for EROFS snapshotter + EROFS differ pipeline, including integrity modes and tar-index mode.
- **Important symbols/config:** Snapshotter keys (`enable_fsverity`, `ovl_mount_options`, `default_size`, `dmverity_mode`), diff-service ordering (`default = ["erofs","walking"]`), differ keys (`mkfs_options`, `enable_dmverity`, `enable_tar_index`), marker files (`.erofslayer`, `layer.erofs`, `layer.erofs.dmverity`).
- **Dependencies:** Kernel EROFS support (Linux >= 5.4), `erofs-utils` version-sensitive features (1.7/1.8/1.8.2 guidance), OverlayFS for active snapshots, optional dm-verity kernel support.
- **Integration role:** Alternative snapshotter with immutable-layer focus and optional lazy/remote-friendly artifacts; cooperates tightly with differ and unpack flow.
- **Risks:** Integrity features can add large unpack/runtime overhead (`set_immutable`, `fs-verity`, `dm-verity`), mode mismatch (`dmverity_mode="on"` with legacy layers) can hard-fail mounts, and config coupling between differ/snapshotter is easy to mis-set.
- **Study notes:** Key mental model: EROFS snapshotter can work without EROFS differ, but best performance/behavior requires enabling both coherently.

### `sources/virtualization-containers/containerd/docs/snapshotters/erofsbench-ai-images.png`
- **Purpose:** Referenced benchmark image artifact (likely AI-image unpacking comparison in EROFS docs).
- **Important symbols/config observed from binary text:** PNG file with embedded metadata indicating `Software: Matplotlib version 3.10.8`.
- **Dependencies:** Consumed as documentation asset by `erofs.md`; no runtime/containerd integration behavior in this file itself.
- **Integration role:** Visual evidence supporting EROFS performance claims in docs.
- **Risks:** In this chunk the content is raw/binary-like, so exact plotted values/labels cannot be reliably extracted from text dump alone.
- **Study notes:** For quantitative analysis, inspect the actual image (not binary text excerpt).

### `sources/virtualization-containers/containerd/docs/snapshotters/remote-snapshotter.md`
- **Purpose:** Defines remote snapshotter pull/unpack flow and how containerd queries/reuses remotely available snapshots.
- **Important symbols/config:** Client options `WithPullUnpack`, `WithPullSnapshotter`, `snapshots.WithLabels`, `WithImageHandlerWrapper`; label prefix `containerd.io/snapshot/`; containerd-defined label `containerd.io/snapshot.ref`; `ErrAlreadyExists` + `Stat(chainID)` handshake.
- **Dependencies:** Snapshotter plugin implementing `Prepare`/`Stat` semantics, containerd client v2 APIs, unpacker logic (`core/unpack/unpacker.go`), optional helper wrappers (`pkg/snapshotters`).
- **Integration role:** Enables skipping layer pull/unpack when matching committed snapshot already exists remotely/shared.
- **Risks:** Incorrect label prefixing or chainID metadata causes lookup failures; incorrect `ErrAlreadyExists` behavior can create false skip logic; trust/policy boundaries for remote snapshot acceptance must be explicit.
- **Study notes:** Critical contract is semantic, not just API shape: `Prepare` + `ErrAlreadyExists` must align with actual committed snapshot existence verified by `Stat`.


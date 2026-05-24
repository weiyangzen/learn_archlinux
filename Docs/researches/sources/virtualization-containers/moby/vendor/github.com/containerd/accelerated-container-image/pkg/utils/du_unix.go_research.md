# Research: sources/virtualization-containers/moby/vendor/github.com/containerd/accelerated-container-image/pkg/utils/du_unix.go

Source group: `group-033102-b6f879b74663`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/accelerated-container-image/pkg/utils/cmd.go`

- **Purpose**
  - Wraps OverlayBD/TurboOCI CLI tools (`overlaybd-create`, `overlaybd-commit`, `overlaybd-apply`, `turboOCI-apply`) into Go helpers for layer creation, sealing, commit, apply, and tar-meta conversion.
  - Implements higher-level `ConvertLayer` flow to build TurboOCI layer metadata (`ext4.fs.meta` target).

- **Important symbols / configuration**
  - Binary path constants: `obdBinCreate`, `obdBinCommit`, `obdBinApply`, `obdBinTurboOCIApply` (hard-coded under `/opt/overlaybd/bin`).
  - File constants: `writable_data`, `writable_index`, `overlaybd.sealed`, `overlaybd.commit(.temp)`.
  - `ConvertOption`:
    - Inputs: `TarMetaPath`, `Config` (`sn.OverlayBDBSConfig`), `Workdir`.
    - Output: `Ext4FSMetaPath`.
  - `defaultServiceTemplate`: service JSON used by TurboOCI apply (`cacheType=file`, `cacheSizeGB=4`, download disabled).

- **Dependencies**
  - Standard libs: `os`, `os/exec`, `path/filepath`, `encoding/json`, `context`.
  - External: `github.com/containerd/log`, `github.com/pkg/errors`, `pkg/types` OverlayBD config model.

- **Integration role**
  - Bridges container image conversion pipeline to external OverlayBD/TurboOCI executables.
  - `Create`/`Seal`/`Commit` support writable-layer lifecycle.
  - `ApplyOverlaybd` and `ApplyTurboOCI` apply layer tar + config into device format.
  - `GenerateTarMeta` and `ConvertLayer` support TurboOCI import/export path and final committed metadata artifact.

- **Risks / edge cases**
  - Absolute binary paths reduce portability and can fail in non-standard installs.
  - `GenerateTarMeta` silently returns `nil` when source tar is missing; may hide upstream workflow errors.
  - `GenerateTarMeta` uses `exec.Command` (no context), unlike other functions using `CommandContext`.
  - `ApplyTurboOCI` debug log prints `obdBinApply` while executing `obdBinTurboOCIApply` (observability mismatch).
  - `Workdir` default `"tmp_conv"` is shared/static; concurrent runs can collide.
  - Cleanup is partial; temp files/dirs can remain after failures.

- **Study notes**
  - `ConvertLayer` behavior differs by FS type:
    - Adds `--mkfs` only when `fs_type != "erofs"` and no lowers.
    - Adds `--import` only when `fs_type != "erofs"`.
  - Commit step always uses `-z --turboOCI` and writes to `Ext4FSMetaPath`.
  - `opt.Config.Upper` is mutated in-place to point at generated writable data/index/target paths.

---

## FILE: `sources/virtualization-containers/moby/vendor/github.com/containerd/accelerated-container-image/pkg/utils/du_unix.go`

- **Purpose**
  - Computes disk usage (`fs.Usage`) for directories while excluding any `mountpoint` subdirectory, for Unix-like builds only (`//go:build !windows`).

- **Important symbols / configuration**
  - `blocksUnitSize = 512`: converts `stat.Blocks` to bytes.
  - `inode{dev, ino}` and `newInode(...)`: dedupe hardlinks by device+inode.
  - Main API: `DiskUsageWithoutMountpoint(ctx, roots...)`.

- **Dependencies**
  - Standard libs: `filepath.Walk`, `syscall.Stat_t`, `context`, `os`.
  - External: `github.com/containerd/continuity/fs` (`fs.Usage` return type).

- **Integration role**
  - Utility for storage accounting of block directories where mountpoint contents should not count toward usage.
  - Likely used by snapshot/image-space accounting paths in accelerated container image stack.

- **Risks / edge cases**
  - In walk callback, `fi.Name()` is accessed before checking `err`; if `fi` is nil on error callback, this can panic.
  - Type assertion `fi.Sys().(*syscall.Stat_t)` can panic if stat data is absent/unexpected.
  - Inode map can grow large for very big trees (memory cost acknowledged by comment).

- **Study notes**
  - Uses allocated blocks (`stat.Blocks*512`), not logical file size; sparse file behavior is intentionally reflected.
  - Cancels promptly on `ctx.Done()`.
  - Skips traversal of directories named exactly `mountpoint` via `filepath.SkipDir`.


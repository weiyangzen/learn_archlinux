# Research: sources/virtualization-containers/podman/pkg/checkpoint/crutils/checkpoint_restore_utils.go

Source group: `group-034696-a0f63e4f51f6`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/pkg/checkpoint/crutils/checkpoint_restore_utils.go`

**Purpose**
- Exposes reusable checkpoint/restore utility helpers (archive import/export, rootfs diff handling, deleted-file replay, runtime capability probes, SELinux-labeled file creation, runtime extraction from checkpoint metadata).
- Intended to be reusable beyond Podman internals (comment mentions CRI-O as a candidate consumer).

**Important symbols / configuration**
- `CRImportCheckpointWithoutConfig(destination, input)`:
  - Untars checkpoint archive while excluding `config.dump` and `spec.dump`.
- `CRImportCheckpointConfigOnly(destination, input)`:
  - Untars only config/spec-relevant content by excluding logs/artifacts/stats/rootfs/network/checkpoint dirs.
- `CRRemoveDeletedFiles(id, baseDirectory, containerRootDirectory)`:
  - Reads deleted-path list from checkpoint metadata and removes each path under container root using `securejoin`.
- `CRApplyRootFsDiffTar(baseDirectory, containerRootDirectory)`:
  - Applies `rootfs-diff.tar` if present.
- `CRCreateRootFsDiffTar(changes, mountPoint, destination)`:
  - Builds `rootfs-diff.tar` for added/modified non-directory files, and `deleted.files` JSON for removals.
  - Returns list of generated metadata files to include in checkpoint archive.
- `CRCreateFileWithLabel(directory, fileName, fileLabel)`:
  - Creates file (`0600`) then sets SELinux label.
- `CRRuntimeSupportsCheckpointRestore(runtimePath)`:
  - Probes runtime by running `checkpoint --help`.
- `CRRuntimeSupportsPodCheckpointRestore(runtimePath)`:
  - Probes support for `restore --lsm-mount-context` by matching known error text patterns.
- `CRGetRuntimeFromArchive(input)`:
  - Extracts config metadata into temp dir and returns `ContainerConfig.OCIRuntime`.

**Dependencies**
- Checkpoint metadata/types/constants:
  - `github.com/checkpoint-restore/checkpointctl/lib` (`metadata.*` constants and JSON helpers).
- CRIU stats constant:
  - `github.com/checkpoint-restore/go-criu/v7/stats` (`stats.StatsDump`).
- Archive/chroot tar ops:
  - `go.podman.io/storage/pkg/archive`, `go.podman.io/storage/pkg/chrootarchive`.
- Path traversal-safe join:
  - `github.com/cyphar/filepath-securejoin`.
- SELinux labeling:
  - `github.com/opencontainers/selinux/go-selinux/label`.
- Standard libs: `os`, `io`, `exec`, `filepath`, `bytes`, `errors`, `fmt`.

**Integration role**
- Sits at the boundary between checkpoint archive format and runtime/container filesystem state.
- Supports both checkpoint creation (diff/deleted metadata generation) and restore flow (config-only import, rootfs apply, deleted-file cleanup).
- Encapsulates runtime feature detection needed to decide whether checkpoint/restore modes are viable.

**Risks / edge cases**
- `CRCreateRootFsDiffTar` uses `os.Stat(file.Path)` without joining to `mountPoint`; behavior depends on path form and current working directory.
- Same function silently ignores `os.Stat` errors (`continue`), potentially missing expected modified files.
- If writing deleted-files JSON fails, function returns `includeFiles, nil` (error swallowed), so restore fidelity can degrade silently.
- Runtime support probes rely on CLI output strings (`"flag needs an argument"` / `"requires an argument"`), which are brittle across runtime versions/localization.
- `CRRuntimeSupportsCheckpointRestore` checks process exit status of `checkpoint --help`; this is heuristic, not capability-contract based.
- Directory metadata changes are explicitly not preserved (`owner/mode` comment), so restored rootfs may diverge on directory attrs.

**Study notes**
- Track checkpoint artifact contract around:
  - `config.dump`, `spec.dump`, `rootfs-diff.tar`, deleted-files JSON, network/status files.
- Verify how `archive.Change.Path` is produced upstream (absolute vs rooted relative) to assess `os.Stat(file.Path)` correctness.
- Confirm whether swallowing `WriteJSONFile` errors is intentional compatibility behavior or a bug candidate.
- Compare runtime probing here with any higher-level runtime capability abstraction to reduce string-matching fragility.


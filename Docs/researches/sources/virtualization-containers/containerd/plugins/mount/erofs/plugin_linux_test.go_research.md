# Research: sources/virtualization-containers/containerd/plugins/mount/erofs/plugin_linux_test.go

Source group: `group-028575-6b621f4e443c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/virtualization-containers/containerd/plugins/mount/erofs/plugin_linux.go`

- **Purpose**: Linux `erofs` mount-handler plugin for containerd, with optional dm-verity setup and robust mount path handling (`fsmount` first, loop fallback for raw files).
- **Important symbols/configuration**:
  - `NewErofsMountHandler()` / `erofsMountHandler`: plugin-facing mount/unmount implementation.
  - `Mount(...)`:
    - Accepts only `m.Type == "erofs"` (`ErrNotImplemented` otherwise).
    - Parses `X-containerd.dmverity=<metadata-path>` mount option.
    - Filters out `loop` and dm-verity control option before final mount syscall.
    - Uses `doMount()` (`fsmount.Fsmount` with fallback to classic `mount()` on `ENOSYS`).
    - Falls back to loop devices on `ENOTBLK`, including `device=` options.
  - `setupDmVerityDevice(...)`: creates/reuses `/dev/mapper/containerd-erofs-<snapshotID>` and verifies root hash.
  - `waitForDevice(...)`: polls up to ~1s for mapper node.
  - `Unmount(...)`: unmounts and attempts dm-verity mapper cleanup if source path matches naming prefix.
  - `forceloop` (package global): once raw-file mount fails with `ENOTBLK`, future mounts force loop path.
  - `init()`: registers plugin as `plugins.MountHandlerPlugin` with ID `erofs`; `Config` is empty.
- **Dependencies**:
  - containerd core/internal: `core/mount`, `internal/dmverity`, `internal/fsmount`, plugin registry APIs.
  - platform/logging/error: `platforms`, `log`, `errdefs`.
  - kernel/syscalls: `golang.org/x/sys/unix`.
- **Integration role**:
  - Sits between snapshot/layer artifacts and kernel mount APIs.
  - Converts containerd mount metadata into actual mountable block device sources (loop/dm-verity) and returns `mount.ActiveMount`.
  - Ensures mount handler is discoverable through containerd plugin infrastructure.
- **Risks / edge cases**:
  - `forceloop` is global mutable state; behavior becomes process-wide after first `ENOTBLK`, and concurrent access is unsynchronized.
  - dm-verity device naming assumes source path shape (`.../snapshots/<id>/...`); unexpected layouts could cause collisions/odd names.
  - `Unmount` closes mapper by prefix match; safety depends on dm-verity close semantics when devices are shared/reused.
  - `doMount` only falls back on `ENOSYS`; other fsmount failures (policy/seccomp/LSM) do not try classic mount.
- **Study notes**:
  - This file mixes security (verity), compatibility (old/new mount APIs), and operational fallback (loop setup) in one path.
  - Good place to trace containerd behavior for EROFS layer mount failures: check dm-verity option parsing, `ENOTBLK` branch, then `forceloop` impact.

## `sources/virtualization-containers/containerd/plugins/mount/erofs/plugin_linux_test.go`

- **Purpose**: integration-style Linux tests validating EROFS + `fsmount` behavior, especially loop-device mounting and mount-option-size behavior.
- **Important symbols/configuration**:
  - `TestFsmountLoopDevice`:
    - Requires root, `mkfs.erofs`, kernel EROFS support, `fsmount` support.
    - Builds a tiny EROFS image, loop-attaches it, mounts via `fsmount.Fsmount`, verifies file content.
  - `TestMountOptionsPageSizeLimit`:
    - Constructs oversized traditional mount option string (>4096 bytes).
    - Subtest `traditional_mount_fails`: expects classic mount failure with “mount options is too long”.
    - Subtest `fsmount_succeeds`: validates basic `fsmount` success/readability.
    - Subtest `fsmount_many_options`: probes many options handling (non-fatal on many errors).
- **Dependencies**:
  - containerd: `core/mount`, `internal/fsmount`, `pkg/testutil`, `plugins/snapshots/erofs`.
  - system tools/APIs: `mkfs.erofs` executable, loop devices, kernel EROFS/fsmount, `unix` errno values.
- **Integration role**:
  - Confirms environment + syscall path assumptions used by the plugin code (especially reliance on `fsmount` and loop setup).
  - Acts as regression coverage for kernel/API behavior rather than strict unit tests of handler internals.
- **Risks / test gaps**:
  - Tests do not directly invoke `erofsMountHandler.Mount/Unmount`; dm-verity path is untested here.
  - `fsmount_succeeds` uses simple options, so it does not directly prove oversized-options success with `fsmount`.
  - `fsmount_many_options` can early-return on non-permission errors, weakening assertion strength.
  - Root + kernel/tooling prerequisites make CI portability limited.
- **Study notes**:
  - Useful for understanding practical runtime requirements (`mkfs.erofs`, kernel features).
  - If debugging field failures, replicate these tests first to isolate kernel/env issues from plugin logic.


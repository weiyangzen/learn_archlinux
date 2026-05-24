# Research: sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/loopback/loopback_unsupported.go

Source group: `group-028043-4ef1611e5cec`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/loopback/attach_loopback.go`
- **Purpose**: Linux-only attach flow for binding a sparse backing file to a free `/dev/loopN` device, with RW/RO entrypoints.
- **Important symbols/config**:
  - `ErrAttachLoopbackDevice`, `ErrGetLoopbackBackingFile`, `ErrSetCapacity`: package-level coarse error categories.
  - `AttachLoopDevice`, `AttachLoopDeviceRO`, `attachLoopDevice`: public API + shared core.
  - `getNextFreeLoopbackIndex()`: reads `/dev/loop-control` and issues `LOOP_CTL_GET_FREE`.
  - `openNextAvailableLoopback(...)`: retries up to `1000`, handles `ENXIO` and `EBUSY` races.
  - `loopInfo64{ loFlags: LoFlagsAutoClear }`: enables autoclear-on-last-close behavior.
- **Dependencies**: `os`, `syscall`, `io/fs`, `golang.org/x/sys/unix`, `logrus`, and package-local ioctl wrappers.
- **Integration role**: Main provisioning path used by higher storage layers (via vendored `containers/storage`) to create loop-backed block devices for container image/storage workflows.
- **Risks/edge cases**:
  - Error wrapping is broad (`ErrAttachLoopbackDevice`), reducing caller-level diagnostics.
  - `loopInfo64.loFileName` is set from `loopFile.Name()` (device path), which may be surprising vs backing file path expectations.
  - Verification mismatch (`dev/inode` disagreement) logs error but still returns success.
  - Fixed retry cap (`1000`) could fail under heavy contention.
- **Study notes**:
  - Observe kernel race handling choices: `LOOP_CTL_GET_FREE` is advisory; open+set is authoritative.
  - Understand cleanup behavior when `LOOP_SET_STATUS64` fails (`LOOP_CLR_FD` best effort).

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/loopback/ioctl.go`
- **Purpose**: Thin syscall wrappers around loop device ioctls.
- **Important symbols/config**:
  - `ioctlLoopCtlGetFree`, `ioctlLoopSetFd`, `ioctlLoopSetStatus64`, `ioctlLoopClrFd`, `ioctlLoopGetStatus64`, `ioctlLoopSetCapacity`.
  - Uses `syscall.Syscall(SYS_IOCTL, ...)` and returns raw `errno` when non-zero.
- **Dependencies**: `syscall`, `unsafe`, plus ioctl constants/types from sibling files.
- **Integration role**: Low-level boundary isolating raw ioctl invocations from higher attach/find/capacity logic.
- **Risks/edge cases**:
  - Direct `syscall` usage is low-level and Linux-kernel-ABI sensitive.
  - Minimal contextual error decoration at this layer.
- **Study notes**:
  - Mapping each wrapper to its caller clarifies operational flow: attach (`SET_FD`,`SET_STATUS64`), inspect (`GET_STATUS64`), resize (`SET_CAPACITY`), cleanup (`CLR_FD`).

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/loopback/loop_wrapper.go`
- **Purpose**: Defines Go mirror of `loop_info64` and re-exports loop ioctl/flag constants from `x/sys/unix`.
- **Important symbols/config**:
  - `type loopInfo64 struct { ... }` with field layout matching kernel expectations.
  - Constants: `LoopSetFd`, `LoopCtlGetFree`, `LoopGetStatus64`, `LoopSetStatus64`, `LoopClrFd`, `LoopSetCapacity`.
  - Flags/sizes: `LoFlagsAutoClear`, `LoFlagsReadOnly`, `LoFlagsPartScan`, `LoKeySize`, `LoNameSize`.
- **Dependencies**: `golang.org/x/sys/unix`.
- **Integration role**: ABI contract layer used by ioctl wrappers and attach logic.
- **Risks/edge cases**:
  - Struct layout correctness is critical; any mismatch breaks ioctl behavior.
  - Tied to Linux definitions and build-tag constrained.
- **Study notes**:
  - Worth validating against current kernel headers when upgrading dependencies.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/loopback/loopback.go`
- **Purpose**: Utilities for querying backing file identity, resizing loop capacity, and reverse-mapping backing file -> loop device.
- **Important symbols/config**:
  - `getLoopbackBackingFile`: reads `loDevice`/`loInode` via `LOOP_GET_STATUS64`.
  - `SetCapacity`: issues `LOOP_SET_CAPACITY`.
  - `FindLoopDeviceFor`: linear scan `/dev/loop0..` until first `ENOENT`.
- **Dependencies**: `os`, `fmt`, `syscall`, `logrus`, package ioctl wrappers.
- **Integration role**: Operational helpers used after attach or for discovering existing loop associations.
- **Risks/edge cases**:
  - `FindLoopDeviceFor` assumes contiguous loop node presence; stops at first missing device.
  - Opens loop devices `O_RDWR`; may fail in restricted contexts even for read-only inspection.
  - Type assertions on `stat.Sys().(*syscall.Stat_t)` assume Unix stat payload.
- **Study notes**:
  - Reverse lookup compares `(device,inode)` tuple, matching attach-time verification logic.

### `sources/virtualization-containers/buildah/vendor/go.podman.io/storage/pkg/loopback/loopback_unsupported.go`
- **Purpose**: Placeholder package file for non-Linux builds.
- **Important symbols/config**: No declarations in this snippet.
- **Dependencies**: None shown.
- **Integration role**: Keeps package presence for unsupported platforms, while Linux-specific implementations are guarded by `//go:build linux`.
- **Risks/edge cases**:
  - If callers expect loopback APIs on non-Linux, missing symbols must be handled elsewhere in the package/build graph.
- **Study notes**:
  - Confirm whether additional platform-specific stubs exist in other files for full cross-platform compile behavior.


# Research: sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/loopback/loopback_unsupported.go

Source group: `group-037580-d8c3b9de6c34`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/loopback/attach_loopback.go`

- **Purpose**: Linux-only attach flow that binds a sparse backing file to a free `/dev/loopN` device and configures loop flags.
- **Important symbols/config**:
  - `ErrAttachLoopbackDevice`, `ErrGetLoopbackBackingFile`, `ErrSetCapacity`: package-level sentinel errors.
  - `getNextFreeLoopbackIndex()`: uses `/dev/loop-control` + `LOOP_CTL_GET_FREE`.
  - `openNextAvailableLoopback()`: retries up to 1000 candidates, handles `ENXIO`/race conditions, validates block-device mode, calls `LOOP_SET_FD`.
  - `AttachLoopDevice`, `AttachLoopDeviceRO`, `attachLoopDevice`: public attach APIs; RO variant opens backing file read-only.
  - `ioctlLoopSetStatus64(..., loFlags: LoFlagsAutoClear)`: sets autoclear behavior for cleanup on last close.
- **Dependencies**:
  - Kernel loop interfaces (`/dev/loop-control`, `/dev/loopN`, ioctl wrappers).
  - `syscall`, `golang.org/x/sys/unix`, `logrus`.
  - Internal helpers from same package (`getLoopbackBackingFile`, ioctl funcs, constants).
- **Integration role**: Core allocator/attacher used by storage stack to materialize image/layer files as block devices for mount/format flows.
- **Risks**:
  - Loop device exhaustion or high contention (bounded retry may still fail).
  - Race between “free index” discovery and open/attach by other processes.
  - On backing-file mismatch check, code logs disagreement but still returns device.
  - Read-only attach does not set `LoFlagsReadOnly`; behavior relies on file open mode + kernel semantics.
- **Study notes**:
  - `loFileName` is set from `loopFile.Name()` (device path) rather than backing file path; verify intended metadata usage.
  - Error mapping intentionally collapses many syscall failures into sentinel errors for callers.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/loopback/ioctl.go`

- **Purpose**: Thin syscall wrappers for loop-related ioctls.
- **Important symbols/config**:
  - `ioctlLoopCtlGetFree`, `ioctlLoopSetFd`, `ioctlLoopSetStatus64`, `ioctlLoopClrFd`, `ioctlLoopGetStatus64`, `ioctlLoopSetCapacity`.
  - Direct `syscall.Syscall(SYS_IOCTL, ...)` usage; returns raw `syscall.Errno` as `error`.
- **Dependencies**:
  - `syscall`, `unsafe`.
  - Constants/types from `loop_wrapper.go`.
- **Integration role**: Low-level boundary isolating ioctl invocation details from higher-level attach/find/capacity logic.
- **Risks**:
  - No richer context on failures at this layer; callers must log/translate.
  - `unsafe.Pointer` struct layout correctness is critical for kernel ABI compatibility.
- **Study notes**:
  - Wrapper layer is intentionally minimal; behavior/policy is in caller files.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/loopback/loop_wrapper.go`

- **Purpose**: Defines Go-side `loop_info64` struct and exposes loop ioctl/flag constants via `x/sys/unix`.
- **Important symbols/config**:
  - `type loopInfo64` mirrors kernel loop info layout.
  - IOCTL constants: `LoopSetFd`, `LoopCtlGetFree`, `LoopGetStatus64`, `LoopSetStatus64`, `LoopClrFd`, `LoopSetCapacity`.
  - Flag/size constants: `LoFlagsAutoClear`, `LoFlagsReadOnly`, `LoFlagsPartScan`, `LoKeySize`, `LoNameSize`.
- **Dependencies**:
  - `golang.org/x/sys/unix` for authoritative Linux constants.
- **Integration role**: ABI and constant bridge used by ioctl wrappers and attach logic.
- **Risks**:
  - Any struct field order/size drift from kernel expectation would break ioctl interactions.
- **Study notes**:
  - Comments indicate read-only/write-only ioctl fields; useful when extending status handling.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/loopback/loopback.go`

- **Purpose**: Utility operations around existing loop devices: inspect backing file, resize loop capacity, reverse lookup loop device by backing file.
- **Important symbols/config**:
  - `getLoopbackBackingFile()`: reads `loDevice`/`loInode` via `LOOP_GET_STATUS64`.
  - `SetCapacity()`: issues `LOOP_SET_CAPACITY`.
  - `FindLoopDeviceFor()`: scans `/dev/loop0...` until first `ENOENT`, matching by inode+device.
- **Dependencies**:
  - `os`, `syscall`, `fmt`, `logrus`, ioctl helpers.
- **Integration role**: Supports maintenance flows after attach (capacity refresh) and discovery of loop device already mapped to a file.
- **Risks**:
  - `FindLoopDeviceFor` is O(number of loop devices) and unbounded until first missing index.
  - Assumes contiguous numbering up to first non-existent device.
  - Uses type assertion `stat.Sys().(*syscall.Stat_t)` without guard.
- **Study notes**:
  - Matching uses `(Dev, Ino)` pair, consistent with attach-time verification logic.

### FILE: `sources/virtualization-containers/skopeo/vendor/go.podman.io/storage/pkg/loopback/loopback_unsupported.go`

- **Purpose**: Placeholder file for non-Linux builds.
- **Important symbols/config**: None (empty package declaration only).
- **Dependencies**: None.
- **Integration role**: Keeps package present across platforms while Linux-specific implementations are gated by build tags in other files.
- **Risks**:
  - Non-Linux consumers get no API implementation from this file alone; build behavior depends on other platform-specific files in package.
- **Study notes**:
  - Presence suggests portability strategy is build-tag partitioning rather than runtime branching.


# Research: sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/loopback/loopback_unsupported.go

Source group: `group-035772-9b45b9df1e79`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/loopback/attach_loopback.go`

- **Purpose**
  - Implements Linux loop-device attachment flow for a sparse/backing file, including read-write and read-only entrypoints.
- **Important symbols / config**
  - Errors: `ErrAttachLoopbackDevice`, `ErrGetLoopbackBackingFile`, `ErrSetCapacity`.
  - Entry points: `AttachLoopDevice`, `AttachLoopDeviceRO`, internal `attachLoopDevice`.
  - Allocation helpers: `getNextFreeLoopbackIndex()` via `/dev/loop-control` + `LOOP_CTL_GET_FREE`.
  - Core attach loop: `openNextAvailableLoopback` with retry cap `remaining := 1000`.
  - Sets `loopInfo64` with `LoFlagsAutoClear` through `ioctlLoopSetStatus64`.
- **Dependencies**
  - OS/kernel interfaces: `os`, `syscall`, `/dev/loop*`, `/dev/loop-control`.
  - Low-level errno handling: `golang.org/x/sys/unix` (`ENXIO`).
  - Logging: `github.com/sirupsen/logrus`.
  - Internal helpers from same package: ioctl wrappers, `getLoopbackBackingFile`, constants from wrapper file.
- **Integration role**
  - Main provisioning path used by storage/container layers to bind image/sparse files to loop devices and return open device handles.
  - Auto-clear flag suggests cleanup behavior when fd closes (kernel-managed detach semantics).
- **Risks**
  - Races are possible between free-index discovery and actual open/attach; code mitigates with retry/`EBUSY` handling.
  - Device/inode mismatch after attach is only logged, not treated as hard failure.
  - Fixed retry bound (1000) could fail under heavy contention.
  - Requires kernel/device-node availability and permissions.
- **Study notes**
  - `loFileName` is filled from `loopFile.Name()` (device path), not sparse file path; validate whether this matches intended kernel metadata usage.
  - Error returns are intentionally coarse (`ErrAttachLoopbackDevice`) while detailed causes are logged.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/loopback/ioctl.go`

- **Purpose**
  - Thin syscall wrappers around loop-related `ioctl` operations.
- **Important symbols / config**
  - Wrappers: `ioctlLoopCtlGetFree`, `ioctlLoopSetFd`, `ioctlLoopSetStatus64`, `ioctlLoopClrFd`, `ioctlLoopGetStatus64`, `ioctlLoopSetCapacity`.
  - Uses `syscall.Syscall(SYS_IOCTL, ...)`; non-zero errno is returned directly as `error`.
- **Dependencies**
  - `syscall`, `unsafe`; constants and struct layout provided elsewhere in package.
- **Integration role**
  - Core boundary to kernel API; all higher-level attach/find/capacity logic relies on these wrappers.
- **Risks**
  - Direct syscall/unsafe usage is ABI-sensitive; correctness depends on exact `loopInfo64` layout and constants.
  - Minimal contextual error wrapping; callers must map/interpret errno.
- **Study notes**
  - Keep this file in sync with kernel interface expectations and any Go `syscall` deprecations or platform-specific changes.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/loopback/loop_wrapper.go`

- **Purpose**
  - Defines loop ioctl struct and re-exports Linux loop constants via `x/sys/unix`.
- **Important symbols / config**
  - Struct: `loopInfo64` mirrors kernel `loop_info64`.
  - IOCTL constants: `LoopSetFd`, `LoopCtlGetFree`, `LoopGetStatus64`, `LoopSetStatus64`, `LoopClrFd`, `LoopSetCapacity`.
  - Flag/size constants: `LoFlagsAutoClear`, `LoFlagsReadOnly`, `LoFlagsPartScan`, `LoKeySize`, `LoNameSize`.
- **Dependencies**
  - `golang.org/x/sys/unix`.
- **Integration role**
  - Type/constant compatibility layer used by `ioctl.go` and attach logic.
- **Risks**
  - Any mismatch between struct field ordering/sizes and kernel ABI can corrupt ioctl behavior.
- **Study notes**
  - `LoFlagsReadOnly`/`LoFlagsPartScan` are defined but not used in current attach path (potential future/alternate behavior points).

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/loopback/loopback.go`

- **Purpose**
  - Provides loop metadata lookup, capacity refresh, and reverse lookup (find loop device backing a given file).
- **Important symbols / config**
  - `getLoopbackBackingFile`: reads `loDevice`/`loInode` from `LOOP_GET_STATUS64`.
  - `SetCapacity`: issues `LOOP_SET_CAPACITY`.
  - `FindLoopDeviceFor`: scans `/dev/loopN` sequentially until first non-existent node.
- **Dependencies**
  - `os`, `fmt`, `syscall`, `logrus`, ioctl wrappers.
- **Integration role**
  - Utility support for resize flows and for mapping backing file -> loop device (useful for reuse/detection).
- **Risks**
  - `FindLoopDeviceFor` assumes contiguous loop numbering until first missing device; sparse numbering could cause early stop.
  - Opens loop devices read-write during scan; may fail under restricted permissions.
  - Type assertion `stat.Sys().(*syscall.Stat_t)` assumes Unix stat payload.
- **Study notes**
  - Error strategy is permissive in scan loop (ignores many errors), favoring best-effort discovery over strict diagnostics.

---

### `sources/virtualization-containers/podman/vendor/go.podman.io/storage/pkg/loopback/loopback_unsupported.go`

- **Purpose**
  - Placeholder package file for non-Linux builds.
- **Important symbols / config**
  - No symbols; only `package loopback`.
- **Dependencies**
  - None.
- **Integration role**
  - Ensures package exists across platforms while Linux-specific functionality is gated by `//go:build linux` files.
- **Risks**
  - Non-Linux consumers must tolerate missing functionality/API surface from Linux-only files.
- **Study notes**
  - Verify higher layers use build tags or platform guards when calling loopback features.


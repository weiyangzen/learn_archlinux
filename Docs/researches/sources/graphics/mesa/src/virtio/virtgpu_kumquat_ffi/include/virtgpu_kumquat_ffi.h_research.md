# Research: sources/graphics/mesa/src/virtio/virtgpu_kumquat_ffi/include/virtgpu_kumquat_ffi.h

Source group: `group-021813-ebd73bebac5d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/virtio/virtgpu_kumquat_ffi/include/.clang-format`
- **Purpose**: Defines consistent C/C++ formatting rules for the `virtgpu_kumquat_ffi` public headers.
- **Important configuration**:
  - `BasedOnStyle: LLVM` with Linux brace style (`BreakBeforeBraces: Linux`).
  - 4-space indentation (`IndentWidth: 4`, `TabWidth: 4`, `UseTab: Never`).
  - Strict single-line control formatting disabled (`AllowShortIfStatementsOnASingleLine: Never`, short loops/functions disabled).
  - `ColumnLimit: 100`.
- **Dependencies**: Used by `clang-format`; no runtime dependency.
- **Integration role**: Keeps exported ABI headers readable and stable-looking across contributors, reducing review noise for generated bindings/FFI consumers.
- **Risks**:
  - Mixed boolean style (`false` vs `None`/`Never`) is valid in clang-format but can confuse maintainers.
  - No include-order or pointer-alignment policy here; those defaults come from LLVM and may not match surrounding Mesa style.
- **Study notes**:
  - Treat this as authoritative formatting scope for this include directory.
  - If formatting differs from adjacent Mesa code, this file intentionally overrides local style.

### FILE: `sources/graphics/mesa/src/virtio/virtgpu_kumquat_ffi/include/virtgpu_kumquat_ffi.h`
- **Purpose**: C ABI header for a userspace FFI around a `virtgpu_kumquat` backend, exposing context/resource/exec/sync/snapshot operations similar to virtio-gpu DRM workflows.
- **Important symbols and structures**:
  - Opaque handle: `struct virtgpu_kumquat`.
  - Core command structs: `drm_kumquat_map`, `drm_kumquat_execbuffer`, `drm_kumquat_getparam`, `drm_kumquat_get_caps`, `drm_kumquat_resource_create_3d`, `drm_kumquat_resource_create_blob`, transfer structs, context init structs, import/export structs.
  - Capability/feature params: `VIRTGPU_KUMQUAT_PARAM_*` (3D, blob, host-visible, cross-device, fence passing, etc.).
  - Blob memory/flags: `VIRTGPU_KUMQUAT_MEM_*`, `VIRTGPU_KUMQUAT_FLAG_USE_*`.
  - Handle typing model: memory and signal handle type constants (fd, dmabuf, win32, shm, zircon, etc.).
  - Public API entrypoints: `virtgpu_kumquat_init/finish`, resource lifecycle, map/unmap, transfer, exec, wait, export/import/info, snapshot save/restore.
- **Dependencies**:
  - Standard C headers only: `stdarg.h`, `stdbool.h`, `stdint.h`, `stdlib.h`.
  - C++ compatibility via `extern "C"`.
  - Semantic dependency on virtio-gpu/DRM concepts and fence/sync object handling.
- **Integration role**:
  - Acts as ABI contract between higher-level Mesa/virtualization code and the kumquat implementation.
  - Encodes cross-process/cross-device sharing and synchronization primitives needed for GPU virtualization flows.
- **Risks / issues visible in this file**:
  - `VIRTGPU_KUMQUAT_EXECBUF_FLAGS` references `VIRTGPU_EXECBUF_*` (without `_KUMQUAT_`), likely a naming mismatch unless externally defined.
  - `#define VIRTGPU_KUMQUAT_HANDLE_TYPE_SIGNAL_SYNC_FD 0x0x20` appears to be an invalid hex literal (likely typo for `0x20`), which would break compilation.
  - Comments indicate some commands are “more emulated,” implying behavior differences from native kernel/ioctl semantics.
  - Several fields are raw pointers serialized as `uint64_t` (`command`, `addr`, `cmd`, syncobj arrays), which are ABI-sensitive and require careful lifetime/alignment handling.
  - Mixed in/out fd semantics (`fence_handle`, `os_handle`) increase ownership/close-policy ambiguity if callers are not strict.
- **Study notes**:
  - Read this as an ioctl-like command surface, not a high-level safety wrapper.
  - Verify all macro names and constants against implementation/C side before using bindings.
  - For language bindings, prioritize exact struct layout, integer widths, and pointer marshalling rules.


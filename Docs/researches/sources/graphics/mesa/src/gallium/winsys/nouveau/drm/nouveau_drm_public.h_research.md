# Research: sources/graphics/mesa/src/gallium/winsys/nouveau/drm/nouveau_drm_public.h

Source group: `group-021361-c46c14e35082`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/gallium/winsys/nouveau/drm/meson.build`
- **Purpose**: Builds the Nouveau Gallium DRM winsys static library and exports an internal Meson dependency for other Mesa components.
- **Important symbols/config**:
  - `files_libnouveauwinsys`: source set (`nouveau.h/.c`, public header, winsys entrypoint).
  - `libnouveauwinsys = static_library('nouveauwinsys', ...)`.
  - `c_args`: conditionally disables `-Wno-gnu-variable-sized-type-not-at-end` if supported.
  - `gnu_symbol_visibility: 'hidden'`: default hidden symbols.
  - `idep_libnouveauwinsys = declare_dependency(...)`: re-export include dirs + static link target.
- **Dependencies**: `dep_libdrm`, `idep_mesautil`, `idep_nvidia_headers`, and multiple Mesa include roots.
- **Integration role**: Packaging/build glue between low-level Nouveau DRM code and Gallium driver users.
- **Risks**:
  - Hidden visibility can break consumers if APIs are expected to be externally visible.
  - Broad include directory set can mask missing direct includes.
- **Study notes**: Track where `idep_libnouveauwinsys` is consumed to understand linkage boundaries.

---

### FILE: `sources/graphics/mesa/src/gallium/winsys/nouveau/drm/nouveau.c`
- **Purpose**: Core libdrm-facing implementation for Nouveau object/device lifecycle, buffer objects (BO), relocation tracking, and pushbuffer submission.
- **Important symbols/config**:
  - Debug/config env vars: `NOUVEAU_LIBDRM_DEBUG`, `NOUVEAU_LIBDRM_OUT`, `NOUVEAU_LIBDRM_{VRAM,GART}_LIMIT_PERCENT`.
  - Object lifecycle: `nouveau_object_new/del`, class-specific paths for channel/notifier/subchannel.
  - Device bring-up: `nouveau_device_new`, `nouveau_device_info`, `nouveau_getparam`.
  - BO management: `nouveau_bo_new/map/name_get/name_ref/prime_handle_ref/set_prime/wait/wrap/ref`.
  - Pushbuffer path: `nouveau_pushbuf_new/space/validate/refn/reloc/data/kick`, internal `pushbuf_submit/flush/kref/krel`.
  - Bufctx tracking: `nouveau_bufctx_new/refn/mthd/reset/del`.
- **Dependencies**:
  - Kernel/user ABI: `drmCommandWrite*`, `drmIoctl`, `drmPrime*`, `DRM_NOUVEAU_*` ioctls.
  - Mesa util: atomics, mutex, linked-list, mmap wrappers.
  - NVIF ioctl structs and class identifiers.
- **Integration role**: This is the execution engine below Gallium Nouveau screens/contexts, translating driver resource and command usage into DRM/NVIF ioctls.
- **Risks**:
  - **Concurrency/refcount complexity**: global BO list + atomic refs + lock-scoped wrap paths are easy to regress.
  - **Error-path fragility**: many staged allocations/ioctls; partial teardown correctness is critical.
  - **Kernel ABI coupling**: strict reliance on struct/ioctl contracts; version mismatch causes runtime failures.
  - **Pushbuffer limits/flush behavior**: subtle ordering and ENOSPC retry paths can cause hangs/corruption if modified incorrectly.
  - **Potential suspicious call site**: `nouveau_object_subchan_del` uses `drmCommandWrite(obj->parent->handle, ...)` rather than fd-derived handle; worth validating against intended ABI usage.
- **Study notes**:
  - Read in flow order: `nouveau_drm_new` → `nouveau_device_new` → `nouveau_client_new` → BO API → pushbuf validate/submit.
  - Map each public API in `nouveau.h` to implementation here; most driver-facing behavior is concentrated in this file.

---

### FILE: `sources/graphics/mesa/src/gallium/winsys/nouveau/drm/nouveau.h`
- **Purpose**: Internal API/ABI header for Nouveau DRM winsys objects and operations.
- **Important symbols/config**:
  - Class constants: `NOUVEAU_FIFO_CHANNEL_CLASS`, `NOUVEAU_NOTIFIER_CLASS`.
  - BO flags: placement/access/reloc/mapping bits (`NOUVEAU_BO_*`).
  - Core structs: `nouveau_drm`, `nouveau_device`, `nouveau_client`, `nouveau_bo`, `nouveau_pushbuf`, `nouveau_bufctx`, `nouveau_object`.
  - Inline root resolver: `nouveau_drm(struct nouveau_object *obj)` walks parent chain.
  - Public function declarations for object/device/BO/bufctx/pushbuf lifecycle and submission.
- **Dependencies**: Mesa list API, Nouveau DRM UAPI header, `nv_device_info.h`.
- **Integration role**: Contract between low-level DRM implementation (`nouveau.c`) and higher Nouveau Gallium code.
- **Risks**:
  - Flag semantics are dense and overloaded; misuse can silently alter memory placement/sync behavior.
  - Parent-chain assumptions in `nouveau_drm()` require valid object hierarchy.
- **Study notes**: Treat as the authoritative surface; pair each declaration with callsites in winsys/screen code.

---

### FILE: `sources/graphics/mesa/src/gallium/winsys/nouveau/drm/nouveau_drm_public.h`
- **Purpose**: Minimal external-facing header exposing DRM screen creation entrypoint.
- **Important symbols/config**:
  - `struct pipe_screen *nouveau_drm_screen_create(int drmFD);`
  - Forward declarations only (`pipe_screen`, `pipe_screen_config`, `renderonly`).
- **Dependencies**: Gallium `pipe_screen` ecosystem, but avoids pulling heavy headers here.
- **Integration role**: Public bridge from loader/platform code into Nouveau Gallium screen creation.
- **Risks**:
  - Very thin API; error details are not surfaced (NULL-only failure signal at call boundary).
- **Study notes**: Follow into `nouveau_drm_winsys.c` for actual initialization logic.

---

### FILE: `sources/graphics/mesa/src/gallium/winsys/nouveau/drm/nouveau_drm_winsys.c`
- **Purpose**: Creates/initializes Nouveau Gallium `pipe_screen` from a DRM fd and dispatches to chipset-specific screen constructors.
- **Important symbols/config**:
  - `nouveau_screen_create(...)`: internal constructor callback.
  - Chipset dispatch:
    - `nv30_screen_create` for 0x30/0x40/0x60 families.
    - `nv50_screen_create` for 0x50/0x80/0x90/0xa0.
    - `nvc0_screen_create` for 0xc0+ listed families.
  - `nouveau_drm_screen_create(int fd)`: wraps `u_pipe_screen_lookup_or_create(os_dupfd_cloexec(fd), ..., nouveau_screen_create)`.
- **Dependencies**:
  - Low-level API from `nouveau.c` (`nouveau_drm_new`, `nouveau_device_new`).
  - Gallium utility cache/factory helper `u_pipe_screen_lookup_or_create`.
  - Nouveau screen backends (`nouveau_screen.h`, `nouveau_winsys.h`).
- **Integration role**: Top-level winsys entrypoint tying fd ownership, chipset detection, and per-architecture screen initialization.
- **Risks**:
  - Unknown/unlisted chipset path logs and fails; new hardware requires table updates.
  - Correct resource cleanup depends on goto-chain correctness on each failure path.
- **Study notes**: This is the key control-point for driver bring-up; when debugging init failures, instrument here first (fd validity, chipset, backend selection).


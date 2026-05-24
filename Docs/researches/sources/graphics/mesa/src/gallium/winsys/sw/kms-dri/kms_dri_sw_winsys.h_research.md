# Research: sources/graphics/mesa/src/gallium/winsys/sw/kms-dri/kms_dri_sw_winsys.h

Source group: `group-021370-3525a4088b16`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/graphics/mesa/src/gallium/winsys/sw/kms-dri/kms_dri_sw_winsys.c`

**Purpose**
- Implements a Gallium `sw_winsys` backend that uses Linux DRM/KMS dumb buffers for software rendering paths.
- Provides allocation/import/export/map/unmap of displaytargets and tracks them in-process via a buffer-object list.

**Important symbols and configuration**
- Core structs:
- `kms_sw_winsys`: wraps `sw_winsys`, stores DRM fd and `bo_list`.
- `kms_sw_displaytarget`: backing object (format, size, KMS handle, mapped pointers, ref/map counts, planes, mutex).
- `kms_sw_plane`: per-plane view (`stride`, `offset`, dimensions) into one displaytarget; supports multi-plane/subresource-style offsets.
- Entry point:
- `kms_dri_create_winsys(int fd)`: fills function table on `sw_winsys`.
- Key ops:
- Create: `kms_sw_displaytarget_create` (DRM dumb create), `kms_sw_displaytarget_create_mapped` (wrap existing memory / optional prime handle import).
- Import/export: `kms_sw_displaytarget_from_handle`, `kms_sw_displaytarget_get_handle`.
- Mapping lifecycle: `kms_sw_displaytarget_map` / `kms_sw_displaytarget_unmap`.
- Lifetime: `kms_sw_displaytarget_destroy`, plus ref lookup `kms_sw_displaytarget_find_and_ref`.
- Debug gate:
- `DEBUG_PRINT` active only when `MESA_DEBUG` is set at compile time.

**Dependencies**
- DRM/libdrm ioctls and PRIME helpers: `DRM_IOCTL_MODE_CREATE_DUMB`, `...MAP_DUMB`, `...DESTROY_DUMB`, `drmPrimeFDToHandle`, `drmPrimeHandleToFD`.
- Mesa/Gallium utility APIs: format size/block helpers, list utilities, mutex (`simple_mtx`), `sw_winsys` frontend contract, winsys handle types.
- POSIX memory/syscalls: `mmap`, `munmap`, `lseek`.

**Integration role**
- Serves as the software winsys implementation for KMS/DRI loader paths.
- Exposes buffer sharing via both KMS handle and dma-buf FD (`WINSYS_HANDLE_TYPE_KMS`/`FD`) with linear modifier.
- `displaytarget_display` intentionally asserts; presentation is expected to be handled by loader/swap path, not here.

**Risks / edge cases**
- Thread-safety is only on map/unmap (`map_lock`); `bo_list` and `ref_count` are not globally synchronized.
- `displaytarget_map` always issues `MAP_DUMB` ioctl even if already mapped; could be unnecessary overhead.
- `map_count` is aggregate for both RO/RW mappings; unmap semantics depend on balanced calls.
- In `create_mapped`, `mapped` may point to external memory while destroy path may still attempt dumb-buffer destroy if handle imported later.
- PRIME import sizing relies on `lseek(fd, SEEK_END)` for dma-buf length; correctness depends on fd behavior.
- `is_displaytarget_format_supported` currently returns `true` unconditionally (no capability filtering).

**Study notes**
- Track ownership model carefully: API returns `sw_displaytarget*` that is actually a `kms_sw_plane*`; parent BO is reached via `plane->dt`.
- Plane deduplication is by `offset` only (`get_plane`), not by full tuple `(format,stride,size)`.

---

### FILE: `sources/graphics/mesa/src/gallium/winsys/sw/kms-dri/kms_dri_sw_winsys.h`

**Purpose**
- Minimal public header for this winsys module.

**Important symbols and configuration**
- Forward-declares `struct sw_winsys`.
- Declares factory: `struct sw_winsys *kms_dri_create_winsys(int fd);`.
- Include guard: `KMS_DRI_SW_WINSYS`.

**Dependencies**
- Depends on external definition of `sw_winsys` from Gallium frontend headers in consumers.

**Integration role**
- Provides the constructor interface consumed by code wiring KMS DRI software winsys instances.

**Risks / notes**
- Intentionally narrow API surface; all behavior detail lives in `.c`.

---

### FILE: `sources/graphics/mesa/src/gallium/winsys/sw/kms-dri/meson.build`

**Purpose**
- Build definition for the KMS DRI software winsys library.

**Important symbols and configuration**
- Defines static library target: `libswkmsdri`.
- Sources: `kms_dri_sw_winsys.c`, `kms_dri_sw_winsys.h`.
- `gnu_symbol_visibility : 'hidden'`.
- Include dirs: `inc_gallium`, `inc_include`, `inc_src`, `inc_gallium_aux`.
- Dependencies: `dep_libdrm`, `idep_mesautil`.

**Dependencies**
- Hard dependency on libdrm and Mesa util internal dependency set.

**Integration role**
- Produces the static component linked into Gallium software/KMS paths; encapsulates this backend as a separate build unit.

**Risks / notes**
- Static-only target means linkage/inclusion is controlled by higher-level Meson graph; missing parent wiring would silently exclude backend functionality.


# Research: sources/graphics/mesa/src/gallium/winsys/sw/dri/dri_sw_winsys.h

Source group: `group-021367-7975cfa0e52f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/winsys/sw/dri/dri_sw_winsys.c`
**Purpose**  
Implements a Gallium `sw_winsys` backend for DRI software rendering: allocation/import of software display targets, CPU mapping/unmapping, and presenting pixel data to a DRI drawable via loader callbacks.

**Important symbols/configuration**  
- `struct dri_sw_displaytarget`: per-surface state (`format`, `width/height`, `stride`, `data/mapped`, `shmid`, dma-buf `fd/offset/size`, `unbacked`, `front_private`).
- `struct dri_sw_winsys`: wraps `sw_winsys` and stores `drisw_loader_funcs`.
- Build-time/platform gates:
- `HAVE_SYS_SHM_H`: enables SysV SHM allocation (`alloc_shm`).
- `DETECT_OS_POSIX`: enables dma-buf import path (`mmap`, `munmap`, `lseek`).
- Core entry points wired in `dri_create_sw_winsys()`:
- create/destroy: `dri_sw_displaytarget_create`, `_create_mapped`, `_destroy`
- map/unmap: `dri_sw_displaytarget_map`, `_unmap`
- handle interop: `_from_handle`, `_get_handle`
- present: `dri_sw_displaytarget_display`

**Dependencies**  
- Mesa/Gallium utils: format math (`util_format_get_stride`, `util_format_get_nblocksy`, blocksize), alignment/memory helpers.
- DRI loader API (`drisw_loader_funcs`): `get_image`, `put_image`, `put_image2`, `put_image_shm`.
- POSIX/SysV APIs: `mmap/munmap`, `shmget/shmat/shmdt/shmctl`, `close`, `lseek`.

**Integration role**  
Acts as the bridge between Gallium software resources and window-system presentation paths. It supports:
- local allocations (aligned heap),
- SHM-backed front-buffer transfer when loader supports it,
- dma-buf import for external memory handles.

**Risks / caveats**  
- `is_displaytarget_format_supported()` always returns true (no format/usage filtering).
- `dri_sw_displaytarget_from_handle()` does not validate allocation failure before dereferencing `sw`.
- Size calculations use `unsigned`; large dimensions/stride can overflow.
- dma-buf path has placeholder logic (`success = false`) and minimal validation (offset/stride vs mapped size not checked).
- SHM is marked for deletion early and also `IPC_RMID` is attempted again on destroy; errors are ignored.
- `create_mapped` marks target `unbacked`; lifetime/ownership of external `data` is entirely external.

**Study notes**  
Track data ownership by path (`unbacked`, `fd`, `shmid`, heap) and map/unmap side effects (`get_image` on read, `put_image2` on write). This file is the concrete behavioral core; follow calls from Gallium screen/resource code into these hooks for end-to-end flow.

---

### `sources/graphics/mesa/src/gallium/winsys/sw/dri/dri_sw_winsys.h`
**Purpose**  
Public local header exposing factory creation of the DRI software winsys object.

**Important symbols/configuration**  
- Include guard: `DRI_SW_WINSYS`.
- Declares `dri_create_sw_winsys(const struct drisw_loader_funcs *lf)`.

**Dependencies**  
- `frontend/drisw_api.h` for `drisw_loader_funcs`.
- Forward declaration of `struct sw_winsys`.

**Integration role**  
Defines the construction boundary used by callers to obtain a configured `sw_winsys` implementation backed by DRI loader callbacks.

**Risks / caveats**  
Very small surface area; primary risk is ABI/API drift if callback struct contract changes upstream.

**Study notes**  
Use this as the entry-point anchor when tracing where the backend is instantiated.

---

### `sources/graphics/mesa/src/gallium/winsys/sw/dri/meson.build`
**Purpose**  
Build definition for the DRI software winsys static library.

**Important symbols/configuration**  
- Creates `libswdri = static_library('swdri', ...)`.
- Sources listed: `dri_sw_winsys.c`, `dri_sw_winsys.h`.
- `gnu_symbol_visibility : 'hidden'`.
- Include dirs: `inc_gallium`, `inc_include`, `inc_src`, `inc_gallium_aux`.
- Dependency: `idep_mesautil`.

**Dependencies**  
Relies on Mesa utility internal dependency set and Gallium/include directory topology provided by parent Meson files.

**Integration role**  
Packages this winsys backend as a static archive for linkage into higher-level Gallium/DRI software-rendering components.

**Risks / caveats**  
Behavioral platform support is mostly governed in C by preprocessor macros; Meson here does not directly express SHM/POSIX feature toggles, so those come from broader configuration.

**Study notes**  
When debugging missing symbols or feature paths, inspect parent Meson options and generated config headers that control `HAVE_SYS_SHM_H` / OS detection.


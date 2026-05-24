# Research: sources/graphics/mesa/src/gallium/winsys/sw/gdi/gdi_sw_winsys.h

Source group: `group-021368-770a42459fa9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/graphics/mesa/src/gallium/winsys/sw/gdi/gdi_sw_winsys.c`
- **Purpose:** Implements a Gallium `sw_winsys` backend that stores software-rendered display targets in CPU memory and presents them to a Windows `HDC` via GDI (`StretchDIBits`).
- **Important symbols/configuration:**  
  - `struct gdi_sw_displaytarget`: format/size/stride/data plus `BITMAPV5HEADER` metadata for GDI blit.  
  - `struct gdi_sw_winsys`: `sw_winsys` vtable + `acquire_hdc/release_hdc` callbacks.  
  - `gdi_sw_is_displaytarget_format_supported`: whitelist of a few RGB(A)/BGR(A) formats.  
  - `gdi_sw_displaytarget_create`: computes `stride` with alignment, allocates buffer, fills BMP header/masks for select formats.  
  - `gdi_sw_display`: final presentation path (`StretchDIBits`).  
  - `gdi_create_sw_winsys`: wires function pointers into `sw_winsys` interface.  
  - `gdi_sw_acquire_hdc_by_value` / `gdi_sw_release_hdc_by_value`: helper callbacks when drawable handle is already an `HDC`.
- **Dependencies:** Windows GDI (`windows.h`, `HDC`, `BITMAPV5HEADER`, `StretchDIBits`) + Mesa/Gallium utility and winsys interfaces (`u_format`, `u_memory`, `frontend/sw_winsys.h`).
- **Integration role:** Adapter layer between Gallium softpipe/llvmpipe-style frontbuffer flushing and native Win32 drawing surfaces.
- **Risks/limitations:**  
  - `displaytarget_from_handle` and `displaytarget_get_handle` are unimplemented (`assert(0)`), so interop/import-export paths are absent.  
  - `displaytarget_display` ignores `nboxes/box`; always blits full surface (possible perf/partial-update correctness issues).  
  - No error checks for `acquire_hdc` failure or `StretchDIBits` result.  
  - `map/unmap` are no-op synchronization-wise; assumes trivial CPU access model.  
  - `gdi_create_sw_winsys` uses a local `static` pointer unnecessarily; can complicate reasoning about lifecycle/threading.  
  - BMP mask handling is selective; alpha mask/format nuance may not fully match all advertised formats.
- **Study notes:** Focus on the `sw_winsys` vtable contract and how DIB header fields (`bV5Height` negative for top-down, bit masks, compression mode) map Gallium pixel formats to GDI expectations.

### `sources/graphics/mesa/src/gallium/winsys/sw/gdi/gdi_sw_winsys.h`
- **Purpose:** Public interface for the GDI software winsys implementation.
- **Important symbols/configuration:** Declares `gdi_create_sw_winsys`, `gdi_sw_display`, and the by-value `HDC` acquire/release helpers; documents callback intent for `flush_frontbuffer` drawable handle usage.
- **Dependencies:** `windows.h`, Mesa compiler/util headers, and `frontend/sw_winsys.h` ABI.
- **Integration role:** Entry point header consumed by code that needs to instantiate/use this winsys backend on Windows.
- **Risks/limitations:** API exposes raw `void *` drawable handle + callback discipline; misuse/casting errors are possible if caller contracts are violated.
- **Study notes:** Treat this as the minimal boundary: creation plus presentation helpers; implementation details remain in `.c`.

### `sources/graphics/mesa/src/gallium/winsys/sw/gdi/meson.build`
- **Purpose:** Build definition for the GDI winsys component.
- **Important symbols/configuration:** Creates static library `libwsgdi` from `gdi_sw_winsys.c`; sets include dirs (`inc_src`, `inc_include`, `inc_gallium`, aux/frontends/drivers) and dependency `idep_mesautil`.
- **Dependencies:** Meson build graph + Mesa utility internal dependency.
- **Integration role:** Packages this backend as a static object library for linkage into relevant Gallium frontend/driver targets.
- **Risks/limitations:** Single-source static lib implies feature scope is entirely in one C file; missing platform guards here could rely on higher-level Meson logic to avoid non-Windows builds.
- **Study notes:** Cross-check where `libwsgdi` is linked to understand runtime selection/activation path.


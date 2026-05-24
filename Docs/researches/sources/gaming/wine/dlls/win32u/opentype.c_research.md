# Research: sources/gaming/wine/dlls/win32u/opentype.c

Source group: `group-019638-13425a2bc1bc`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/gaming/wine/dlls/win32u/opengl.c`

- **Purpose**: Main `win32u` OpenGL/WGL bridge in Wine. It initializes GL/EGL backends, exposes WGL-facing entrypoints, manages drawables/contexts/pbuffers, and wires extension function pointers into `display_funcs`.
- **Important symbols/config**
  - Core globals: `driver_funcs` (backend vtable), `display_funcs` (published OpenGL function table), `display_egl`, `devices_egl`, `pixel_formats`, `global_extensions`.
  - Drawable lifecycle: `opengl_drawable_create/add_ref/release`, `context_sync_drawables`, `set_window_opengl_drawable`, `set_dc_opengl_drawable`.
  - EGL backend path (`#ifdef SONAME_LIBEGL`): `egl_init`, `init_egl_platforms`, `egldrv_*` callbacks.
  - Fallback backend: `nulldrv_*` callbacks and hardcoded `nulldrv_pixel_formats`.
  - WGL ops: pixel format set/get, context create/reset/destroy/current, swap control, pbuffer create/query/bind/release.
  - Renderer query extension (`WGL_WINE_query_renderer`) and Win32 handle import wrappers (`glImportMemory*`, `glImportSemaphore*`).
- **Dependencies**
  - Internal Wine subsystems: `ntgdi_private.h`, `ntuser_private.h`, `win32u_private.h`, `opengl_driver.h`, client surface/window/DC helpers, D3DKMT helpers.
  - Platform libs: `dlopen/dlsym`, `pthread_once`, `EGL`/`GL` entrypoints via dynamic loading.
- **Integration role**
  - Serves as the central contract between `opengl32` and host GL driver logic in `win32u`.
  - Coordinates window/DC state with GL surface ownership and thread-local current context (`NtCurrentTeb()->glContext`).
  - Bridges Windows-style shared resources/semaphores to Linux FD-based GL import APIs.
- **Risks / edge cases**
  - Heavy state coupling across DC/window/context objects; drawable ownership mistakes can cause stale surfaces or leaks.
  - Many paths tolerate partial backend support; subtle behavior differences between EGL and null backend are possible.
  - Memory-DC pbuffer emulation and flush/readback paths are complex and performance-sensitive.
  - Extension-driven behavior: missing symbols or mismatched capabilities can degrade features silently.
- **Study notes**
  - Read in order: `display_funcs_init` → backend init (`egl_init`/`nulldrv`) → context/drawable sync path (`win32u_wglMakeContextCurrentARB`, `context_sync_drawables`) → swap/flush path.
  - For debugging rendering bugs, focus on drawable reuse (`current_drawable` vs `unused_drawable`) and window resize-triggered FBO rebuild.

---

## `sources/gaming/wine/dlls/win32u/opentype.c`

- **Purpose**: Lightweight OpenType/TrueType parser utilities for font validation, table lookup, name extraction, and metadata derivation.
- **Important symbols/config**
  - Table parsing: `opentype_get_table_ptr`, `opentype_get_ttc_sfnt_v1`.
  - Required table checks: `head`, `hhea`, `OS/2`; rejects bitmap-only/embedded bitmap fonts (`EBSC/EBDT/CBDT` logic).
  - Name handling: `opentype_enum_font_names`, `opentype_enum_family_names/style/full`, with platform/encoding/language mapping.
  - Properties: `opentype_get_properties` fills `version`, `FONTSIGNATURE`, `NTM_*` flags, `weight`, detects CFF (`NTM_PS_OPENTYPE`).
- **Dependencies**
  - Uses GDI/NT headers and endian conversion macros (`GET_BE_WORD/DWORD`).
  - Relies on callback-based consumers (`opentype_enum_names_cb`) for name records.
- **Integration role**
  - Provides shared parsing primitives used by font loading/selection paths in `win32u` without pulling a full shaping stack.
- **Risks / edge cases**
  - Partial spec coverage (notably `name` format 1 language-tag handling is `FIXME`).
  - Potential bounds sensitivity around malformed tables; code checks offsets/lengths but callers still need trusted size inputs.
  - Codepage/lang mapping falls back to ASCII/neutral in unknown cases.
- **Study notes**
  - Start with `opentype_get_ttc_sfnt_v1` for acceptance/rejection policy, then `opentype_get_properties` and name enumeration functions.

---

## `sources/gaming/wine/dlls/win32u/painting.c`

- **Purpose**: Core GDI painting primitives and null-driver fallbacks (lines/arcs/regions/polylines/beziers/gradient/scroll).
- **Important symbols/config**
  - Dispatch wrappers: `NtGdiLineTo`, `NtGdiArcInternal`, `NtGdiPolyPolyDraw`, etc., all route via `GET_DC_PHYSDEV`.
  - Fallback implementations: `nulldrv_*` versions for arc/region/poly draw behavior when driver lacks native support.
  - Bezier flattening engine: `GDI_Bezier`, `GDI_InternalBezier`, `BezierCheck`.
  - Scrolling logic: `NtUserScrollDC` computes source/update regions and delegates movement to `user_driver->pScrollDC`.
- **Dependencies**
  - Depends on DC attribute/state (`cur_pos`, `arc_direction`, `rop_mode`), region APIs, transform APIs, and user-driver hooks.
- **Integration role**
  - Acts as win32u’s “front door” for many GDI draw syscalls while preserving current-position semantics and compatibility behavior.
- **Risks / edge cases**
  - Some APIs are stubs (`NtGdiDescribePixelFormat`, `NtGdiSwapBuffers`, `NtGdiCancelDC`, `NtGdiDrawStream`).
  - Bezier recursion depth and dynamic allocations can affect performance on large vector workloads.
  - Coordinate transform + clipping complexity in `NtUserScrollDC` is error-prone.
- **Study notes**
  - For correctness issues, verify post-call cursor updates (`cur_pos`) and `NtGdiPolyPolyDraw` function-specific validation first.

---

## `sources/gaming/wine/dlls/win32u/palette.c`

- **Purpose**: Implements GDI palette object creation, mutation, realization, and palette-related syscall multiplexing.
- **Important symbols/config**
  - Object model: `PALETTEOBJ` + `palette_funcs` (`GetObject`, `Unrealize`, `Delete`).
  - Global state: `SystemPaletteUse`, `hPrimaryPalette`, `hLastRealizedPalette`.
  - Creation paths: `PALETTE_Init` (20-color system palette), `NtGdiCreatePaletteInternal`, `NtGdiCreateHalftonePalette`.
  - Ops: `get/set_palette_entries`, `NtGdiResizePalette`, `animate_palette`, `NtUserSelectPalette`, `NtUserRealizePalette`.
  - Dispatcher: `NtGdiDoPalette` routes animate/get/set/system/DIB palette functions.
- **Dependencies**
  - GDI handle/object framework (`alloc_gdi_handle`, `GDI_GetObjPtr`), DC driver palette callbacks, USER window messaging.
- **Integration role**
  - Connects logical palettes to device realization and broadcast notifications (`WM_PALETTECHANGED`) for primary palette changes.
- **Risks / edge cases**
  - Global palette state is shared and side-effectful; ordering matters for realize/unrealize behavior.
  - Many legacy palette semantics (PC_RESERVED, RC_PALETTE, system palette use modes) require compatibility-sensitive handling.
  - `NtGdiSetMagicColors` is stubbed.
- **Study notes**
  - Trace lifecycle: create/select/realize/unrealize/delete and watch `hLastRealizedPalette` short-circuit behavior.

---

## `sources/gaming/wine/dlls/win32u/path.c`

- **Purpose**: Full path subsystem (`BeginPath/EndPath`, flatten, widen, convert-to-region, path-aware driver layer).
- **Important symbols/config**
  - Path storage: `struct gdi_path` dynamic arrays (`points`, `flags`, `newStroke`, `pos`), with reserve/grow helpers.
  - Driver layer: `path_physdev`, `path_driver` table intercepting draw calls while path is open.
  - Geometry ops: `PATH_FlattenPath`, `PATH_WidenPath`, `PATH_Arc` + Bézier arc approximation, `path_to_region`.
  - Text outlines: `pathdrv_ExtTextOut` + `NtGdiGetGlyphOutline` + `PATH_add_outline`.
  - State transfer: `PATH_SavePath`/`PATH_RestorePath`.
- **Dependencies**
  - DC transforms (`lp_to_dp`, `dp_to_lp`, world->viewport matrices), pen metadata (`NtGdiExtGetObjectW`), region creation.
  - Uses Bezier flatten helper from painting module (`GDI_Bezier`).
- **Integration role**
  - Provides compatibility-accurate path recording semantics independent of the final rendering backend.
  - Enables downstream fill/stroke/clip operations and geometric conversion paths.
- **Risks / edge cases**
  - Complex geometry math (joins/caps/miter limits/arcs) and many allocations/reallocations.
  - Some error handling returns generic `ERROR_CAN_NOT_COMPLETE`; debugging requires call-path tracing.
  - Widening is substantial legacy logic and likely fragile for extreme transforms/styles.
- **Study notes**
  - Read workflow: `nulldrv_BeginPath` → pathdrv draw interceptors → `NtGdiEndPath`/flatten/widen/path-to-region.
  - If investigating visual mismatch, compare arc direction and `GM_COMPATIBLE` edge exclusion handling.

---

## `sources/gaming/wine/dlls/win32u/pen.c`

- **Purpose**: GDI pen object implementation (basic pens + extended pens), including validation, storage, selection, and object queries.
- **Important symbols/config**
  - Object model: `PENOBJ` with embedded `EXTLOGPEN` + optional `brush_pattern`.
  - Creation: `create_pen`, `NtGdiCreatePen`, `NtGdiExtCreatePen` (style/type/width/brush validation).
  - Selection: `NtGdiSelectPen` updates DC and driver (`pSelectPen`) with proper handle refcounting.
  - Object access: `PEN_GetObject`, cleanup in `PEN_DeleteObject`.
- **Dependencies**
  - GDI handle manager, brush-pattern helpers (`store_brush_pattern/free_brush_pattern`), DC physdev dispatch.
- **Integration role**
  - Supplies validated pen metadata consumed by drawing/path stroking code and physical drivers.
- **Risks / edge cases**
  - Validation matrix for `PS_*` styles, geometric vs cosmetic rules, and user-style arrays is strict; caller mistakes return `ERROR_INVALID_PARAMETER`.
  - Extended pen serialization size logic (`PEN_GetObject`) must stay ABI-correct.
- **Study notes**
  - For pen-related rendering bugs, inspect whether object type is `NTGDI_OBJ_PEN` vs `NTGDI_OBJ_EXTPEN`, then confirm selected pattern propagation.

---

## `sources/gaming/wine/dlls/win32u/printdrv.c`

- **Purpose**: Printer-driver syscall glue in `win32u`, mostly delegating document/page lifecycle calls to physical device drivers.
- **Important symbols/config**
  - Delegating wrappers: `NtGdiStartDoc`, `NtGdiEndDoc`, `NtGdiStartPage`, `NtGdiEndPage`, `NtGdiAbortDoc`.
  - Spooler helpers: `NtGdiGetSpoolMessage` (stub + throttled sleep), `NtGdiInitSpool` (stub).
- **Dependencies**
  - DC physdev dispatch (`pStartDoc`, `pEndDoc`, etc.), NT delay API, print-related Win32 headers.
- **Integration role**
  - Thin syscall bridge that lets backend print drivers implement actual print behavior.
- **Risks / edge cases**
  - `NtGdiInitSpool` and spool message handling are minimal/stubbed; advanced spooler behavior likely incomplete.
  - Return values default to `SP_ERROR` on missing DC/driver path.
- **Study notes**
  - Treat this file as dispatch infrastructure; real print behavior lives in selected `PHYSDEV` implementations.


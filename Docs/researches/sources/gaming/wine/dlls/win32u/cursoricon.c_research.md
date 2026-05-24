# Research: sources/gaming/wine/dlls/win32u/cursoricon.c

Source group: `group-019630-ba98dd3251e3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/gaming/wine/dlls/win32u/Makefile.in`
- **Purpose:** Build manifest for Wine `win32u` (user/GDI syscall-side DLL + Unix sidecar).
- **Important symbols/config:**  
  - `MODULE=win32u.dll`, `UNIXLIB=win32u.so`, `IMPORTLIB=win32u`, `IMPORTS=ntdll`  
  - `EXTRADEFS=-D_WIN32U_`, `EXTRADLLFLAGS=-nodefaultlibs`
  - Unix deps wired via `UNIX_CFLAGS` (`freetype`, `fontconfig`) and `UNIX_LIBS` (`CoreText`, `AppKit`, pthread, `-lm`).
- **Dependencies:** Very broad source aggregation (GDI, input, windowing, clipboard, OpenGL/Vulkan, D3DKMT, etc.), making this the central compilation unit list for `win32u`.
- **Integration role:** Defines how Win32 syscall entrypoints and Unix driver backends are linked together.
- **Risks/study notes:** Build behavior is highly sensitive to platform libs and source list drift; `-nodefaultlibs` means all required libs must be explicitly satisfied.

## FILE: `sources/gaming/wine/dlls/win32u/bitblt.c`
- **Purpose:** Core GDI raster transfer path (`BitBlt`, `StretchBlt`, `MaskBlt`, `TransparentBlt`, `AlphaBlend`, `PlgBlt`) plus null-driver fallbacks.
- **Important symbols/config:**  
  - Geometry/visibility helpers: `get_vis_rectangles()`, `intersect_vis_rectangles()`, `clip_visrect()`.  
  - Pixel conversion pipeline: `convert_bits()`, `stretch_bits()`, `blend_bits()`, mono palette helpers.  
  - Public entrypoints: `NtGdiPatBlt`, `NtGdiStretchBlt`, `NtGdiMaskBlt`, `NtGdiTransparentBlt`, `NtGdiAlphaBlend`, `NtGdiPlgBlt`.
- **Dependencies:** `DC`/`PHYSDEV` dispatch tables (`pGetImage`, `pPutImage`, `pStretchBlt`, `pAlphaBlend`), bitmapinfo conversion helpers, region APIs, GDI object APIs.
- **Integration role:** Central fallback and orchestration layer between logical GDI APIs and driver-specific image ops.
- **Risks/study notes:** Complex stretch/flip rounding and RTL/layout handling can cause subtle edge mismatches; many temp bitmap/DC allocations demand strict cleanup discipline; overlap/invalid-parameter checks in alpha blend are behavior-critical.

## FILE: `sources/gaming/wine/dlls/win32u/bitmap.c`
- **Purpose:** Bitmap object lifecycle and data IO (`CreateBitmap`, compatible creation, select, get/set bits, dimensions).
- **Important symbols/config:**  
  - Object vtable: `bitmap_funcs` with `BITMAP_GetObject` / `BITMAP_DeleteObject`.  
  - Creation: `NtGdiCreateCompatibleBitmap`, `NtGdiCreateBitmap` (bpp normalization, overflow checks).  
  - Data paths: `NtGdiGetBitmapBits`, `NtGdiSetBitmapBits`, stride conversion and partial-row clipping.
- **Dependencies:** GDI handle allocator/refcounting, `BITMAPOBJ`, DIB helpers (`get_dib_stride`, `put_image_into_bitmap`, `get_image_from_bitmap`), DC selection path, OpenGL drawable release hooks.
- **Integration role:** Provides in-memory/object-model bridge for all higher-level drawing code manipulating `HBITMAP`.
- **Risks/study notes:** Format/stride conversion is a common corruption surface; selection rules (single-DC ownership, compatible bpp constraints) are enforced here; negative/partial byte counts are tolerated but tricky.

## FILE: `sources/gaming/wine/dlls/win32u/brush.c`
- **Purpose:** Logical brush creation, pattern storage, selection, and query support.
- **Important symbols/config:**  
  - `BRUSHOBJ` holds `LOGBRUSH` + cached `brush_pattern`.  
  - `store_brush_pattern()` normalizes styles (`BS_PATTERN8X8`→`BS_PATTERN`, `BS_DIBPATTERNPT`→`BS_DIBPATTERN`).  
  - APIs: `NtGdiCreateSolidBrush`, `NtGdiCreatePatternBrushInternal`, `NtGdiCreateDIBBrush`, `NtGdiSelectBrush`, `NtGdiIcmBrushInfo`.
- **Dependencies:** Bitmap extraction (`get_image_from_bitmap`), DIB copy helpers, driver brush selection hook (`pSelectBrush`), GDI handle mgmt.
- **Integration role:** Converts brush definitions into driver-consumable pattern payloads for fill/render ops.
- **Risks/study notes:** Pattern ownership/lifetime is subtle (copy vs borrowed bits); invalid hatch/style fallback behavior affects app compatibility; `IcmBrushInfo` forces bottom-up data normalization.

## FILE: `sources/gaming/wine/dlls/win32u/class.c`
- **Purpose:** Window class registry, builtin class bootstrap, and winproc-handle indirection.
- **Important symbols/config:**  
  - `CLASS` metadata + shared-memory link; global `class_list`.  
  - Winproc table: `winproc_array[MAX_WINPROCS]`, `alloc_winproc()`, `get_winproc()`, ANSI/Unicode routing.  
  - Registration/query/mutation APIs: `NtUserRegisterClassExWOW`, `NtUserUnregisterClass`, `NtUserGetClassInfoEx`, `NtUserSetClassLongPtr`, `get_class_long_ptr`.
  - Builtins list (`Button`, `Edit`, `ListBox`, `#32769`, etc.) registered via `register_builtin_classes()`.
- **Dependencies:** Wine server class objects, shared-session seqlock accessors, cursor/icon helpers, startup init chain (`gdi_init`, `sysparams_init`, `winstation_init`).
- **Integration role:** Core USER class metadata authority used by window creation, message dispatch, and control behavior.
- **Risks/study notes:** Winproc entries are never freed (intentional, bounded by `MAX_WINPROCS`); cross-process class writes blocked; shared-object locking/seqlock correctness is critical.

## FILE: `sources/gaming/wine/dlls/win32u/clipboard.c`
- **Purpose:** Clipboard API implementation with server-backed state plus client-side cached object handles.
- **Important symbols/config:**  
  - Global lock: `clipboard_mutex`.  
  - Cache structs/lists: `cached_formats`, `formats_to_free`, `seqno` tracking.  
  - APIs include open/close/empty/enumeration/listeners/get/set data, delayed rendering, viewer chain updates.
- **Dependencies:** Wine server clipboard requests, `user_driver->pUpdateClipboard()`, GDI object conversion/freeing, `KeUserModeCallback` for marshaling and format rendering.
- **Integration role:** Synchronizes Win32 clipboard semantics (owner-rendered formats, sequence numbers, viewers) across process and Unix driver boundary.
- **Risks/study notes:** Stale-cache invalidation and seqno matching are correctness-critical; format-specific free paths (bitmap/palette/metafile vs global memory) are easy leak/double-free surfaces; callback/message reentrancy around clipboard ownership is sensitive.

## FILE: `sources/gaming/wine/dlls/win32u/clipping.c`
- **Purpose:** DC clipping/visibility region management and clip-related GDI APIs.
- **Important symbols/config:**  
  - Region composition: `update_dc_clipping()` combines vis/clip/meta regions and pushes to `pSetDeviceClipping`.  
  - Core helpers: `clip_device_rect`, `clip_visrect`, `get_clip_rect`, `create_default_clip_region`.  
  - APIs: `NtGdiExtSelectClipRgn`, `NtGdiExcludeClipRect`, `NtGdiIntersectClipRect`, visibility tests, `NtGdiGetRandomRgn`, `NtGdiSetMetaRgn`.
- **Dependencies:** DC transforms (`lp_to_dp`/`dp_to_lp`), region APIs, RTL mirroring helpers, window DPI mapping helpers.
- **Integration role:** Shared geometric gatekeeper for all drawing paths that need accurate clip/vis region behavior.
- **Risks/study notes:** RTL mirroring and logical/device coordinate conversions are easy off-by-one sources; `GetRandomRgn` has complex mode flags (mirror/monitor DPI) and deserves focused behavior testing.

## FILE: `sources/gaming/wine/dlls/win32u/cursoricon.c`
- **Purpose:** Cursor/icon object storage, shared cache, animated frame handling, drawing, and metadata queries.
- **Important symbols/config:**  
  - `cursoricon_object` supports static + animated (`ani`) frames, shared-resource identity (`module`, `rsrc`, `resname`).  
  - Handle lifecycle: `alloc_cursoricon_handle`, `free_icon_handle`, `NtUserDestroyCursor`.  
  - Data/query/render APIs: `NtUserSetCursorIconData`, `NtUserGetCursorFrameInfo`, `NtUserGetIconInfo`, `NtUserDrawIconEx`.
- **Dependencies:** USER handle table, GDI bitmap ops (`BitBlt`/`StretchBlt`/`AlphaBlend`), server cursor state (`set_cursor`), user-driver cursor hooks.
- **Integration role:** Central icon/cursor abstraction consumed by class registration, cursor management, and UI painting paths.
- **Risks/study notes:** Animated frame dedup/free logic is intricate; shared icons must not be freed via normal path; some flags are explicitly unimplemented (`DI_NOMIRROR`); drawing path mixes alpha and mask semantics depending on destination format.

## FILE: `sources/gaming/wine/dlls/win32u/d3dkmt.c`
- **Purpose:** Wine-side implementation of many `D3DKMT` kernel-thunk APIs for adapters/devices/resources/sync primitives, with Vulkan-assisted GPU discovery/memory info.
- **Important symbols/config:**  
  - Runtime descriptor structs (`d3dkmt_dxgi_desc`, `d3d9/d3d11/d3d12` variants + `C_ASSERT` layout checks).  
  - Object model: `d3dkmt_object` + typed wrappers (`resource`, `mutex`, `adapter`, `device`), local/global/shared handle system.  
  - Core infra: `d3dkmt_object_create/open/query/update/free`, server request shims, `alloc_object_attributes()` for named/shared objects.
  - Public APIs cover open/create/destroy resource/sync/mutex/device/adapter, share/open by NT handle/name, vidpn source ownership, memory budget query.
- **Dependencies:** Wine server object APIs, pthread locking, NT object/security structures, Vulkan instance/physical-device APIs, D3D/DXGI headers.
- **Integration role:** Compatibility layer enabling Windows graphics runtime expectations (shared resources, keyed mutex, sync objects, GPU identity/memory) over Wine’s server + Unix graphics stack.
- **Risks/study notes:** Large surface is partially stubbed/semi-stubbed (`FIXME` / `STATUS_NOT_IMPLEMENTED` / placeholder returns), so behavior coverage is uneven; handle-table concurrency and error-path cleanup are critical; object attribute/security marshalling is complex and high-risk for edge-case failures.


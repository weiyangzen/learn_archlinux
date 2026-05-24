# Research: sources/gaming/wine/dlls/ddraw/ddraw_classes.idl

Source group: `group-018722-301ec0218c6a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/gaming/wine/dlls/ddraw/Makefile.in`
- **Purpose:** Build recipe for `ddraw.dll` (Wine’s DirectDraw/legacy D3D bridge module).
- **Important symbols/configuration:**  
  `MODULE = ddraw.dll`, `IMPORTLIB = ddraw`, `VER_OLESELFREGISTER = 1`, and version metadata (`5,3,1,904`).
- **Dependencies:** Links against `dxguid`, `uuid`, `wined3d`, `user32`, `gdi32`, `advapi32`.
- **Integration role:** Declares all compilation units for the DLL (`ddraw.c`, `surface.c`, `device.c`, `clipper.c`, etc.), showing this module is the integration point for both DirectDraw and old Direct3D COM layers.
- **Risks:** Strong coupling to `wined3d` + Win32 user/GDI APIs; missing/incorrect import list would fail at link/runtime; OLE self-registration implies registration path must stay consistent with IDL/spec exports.
- **Study notes:** Use this file as the index for subsystem mapping (surface/device/palette/clipper/material/light/viewport/executebuffer).

---

### `sources/gaming/wine/dlls/ddraw/clipper.c`
- **Purpose:** Implements `IDirectDrawClipper` COM object lifecycle and clip-region behavior.
- **Important symbols/configuration:**  
  `ddraw_clipper_vtbl`, `ddraw_clipper_is_valid()`, `ddraw_clipper_init()`, `unsafe_impl_from_IDirectDrawClipper()`.  
  Methods implemented: `SetHWnd`, `GetClipList`, `SetClipList`, `GetHWnd`, `Initialize`, `IsClipListChanged` (stub-like).
- **Dependencies:** Internal state from `ddraw_private.h`; Win32 GDI/window APIs (`GetDC`, `GetRandomRgn`, `CreateRectRgnIndirect`, `CombineRgn`, `ExtCreateRegion`); global `wined3d_mutex_*` synchronization.
- **Integration role:** Created via `DirectDrawCreateClipper` in `ddraw.c`; used by surfaces (clip list / window clipping semantics) to emulate legacy DirectDraw behavior.
- **Risks:**  
  `IsBadReadPtr()`-based validation is legacy and race-prone; `IsClipListChanged` always returns `FALSE`; `GetClipList` assumes valid output pointers and depends on caller correctness; mixed HWND-region and explicit-region paths increase state edge cases.
- **Study notes:** Trace clipper attachment flow in `surface.c` to see how window clip regions propagate into blit/flip paths.

---

### `sources/gaming/wine/dlls/ddraw/ddraw.c`
- **Purpose:** Core DirectDraw/Direct3D implementation layer: COM interface plumbing, cooperative level/mode control, surface/device creation, capability enumeration, and wined3d bridging.
- **Important symbols/configuration:**  
  `exclusive_ddraw` / `exclusive_window` global exclusivity tracking; `deviceidentifier`; `device_list7`; multi-version `QueryInterface` / `AddRef` / `Release`; `ddraw_set_cooperative_level()`; `ddraw_create_swapchain()` / `ddraw_attach_d3d_device()`; `ddraw_get_d3dcaps()`; `ddraw_find_decl()`; vtables for DDraw1/2/4/7 and D3D1/2/3/7.
- **Dependencies:**  
  `ddraw_private.h`, `ddrawi.h`, `d3dhal.h`, Wine exception helpers; heavy `wined3d` API usage (device, swapchain, caps, formats, modes, raster status, resources); Win32 windowing/GDI (`CreateWindowExA`, `ClipCursor`, `SetWindowPos`, etc.).
- **Integration role:** Central dispatcher connecting external COM entrypoints to per-object implementations (`surface.c`, `device.c`, `palette.c`, `light.c`, `material.c`, `viewport.c`, `vertexbuffer.c`, `executebuffer.c`), while normalizing old DirectX behavior onto `wined3d`.
- **Risks:**  
  High state complexity (exclusive/fullscreen transitions, lost-device semantics, swapchain recreation); several partial stubs (`WaitForVerticalBlank`, `StartModeTest`, `EvaluateMode`, partial `DuplicateSurface`) can affect compatibility; behavior intentionally deviates for app quirks; concurrency depends on disciplined mutex usage across callbacks and lists.
- **Study notes:** Prioritize reading `surface.c` + `device.c` next; map call chains from `SetCooperativeLevel`/`SetDisplayMode` to swapchain and surface loss/restore handling for debugging regressions.

---

### `sources/gaming/wine/dlls/ddraw/ddraw.spec`
- **Purpose:** DLL export table for `ddraw.dll` (stdcall exports + private COM registration exports + legacy stubs).
- **Important symbols/configuration:**  
  Real exports: `DirectDrawCreate`, `DirectDrawCreateClipper`, `DirectDrawCreateEx`, enumeration variants (`A/W`, `ExA/ExW`), `GetSurfaceFromDC`, and private `DllCanUnloadNow`/`DllGetClassObject`/`DllRegisterServer`/`DllUnregisterServer`.  
  Many legacy entries are declared `stub`.
- **Dependencies:** Must match implementation signatures in C and IDL/COM registration paths.
- **Integration role:** ABI contract between Windows apps and Wine’s ddraw implementation; controls which APIs are callable and how unresolved legacy hooks degrade.
- **Risks:** Stubbed exports may satisfy loader expectations but fail runtime feature checks; signature drift here causes hard ABI breakage.
- **Study notes:** Cross-check stubs against app compatibility reports if specific titles probe old `DDHAL32_*` or vidmem helper exports.

---

### `sources/gaming/wine/dlls/ddraw/ddraw_classes.idl`
- **Purpose:** COM class declarations and registration metadata for ddraw coclasses.
- **Important symbols/configuration:**  
  `DirectDraw` CLSID `d7b70ee0-4340-11cf-b063-0020afc2cd35`,  
  `DirectDraw7` CLSID `3c305196-50db-11d3-9cfe-00c04fd930c5`,  
  `DirectDrawClipper` CLSID `593817a0-7db3-11cf-a2de-00aa00b93356`; all `threading(both)`, `interface IDirectDraw7` or `IDirectDrawClipper`.
- **Dependencies:** `#pragma makedep register` ties into Wine build/registration generation.
- **Integration role:** Drives COM registration consumed by `DllGetClassObject`/register functions; aligns CLSID activation with implementation in `ddraw.c` and related object factories.
- **Risks:** CLSID/threading mismatch would break COM activation in apps expecting native DirectDraw class identities.
- **Study notes:** Verify class factory/object creation table in `main.c` (or equivalent) matches these CLSIDs.

---

### `sources/gaming/wine/dlls/ddraw/ddraw_private.h`
- **Purpose:** Internal contract/header for all ddraw module components: core structs, flags, helper macros, and cross-file function declarations.
- **Important symbols/configuration:**  
  `struct ddraw`, `struct ddraw_surface`, `struct d3d_device`, `struct ddraw_clipper`, `struct ddraw_palette`, `struct d3d_light/material/viewport/execute_buffer/vertex_buffer`; state flags (`DDRAW_*`), device states, swapchain/window constants, format helpers, structure copy macros.
- **Dependencies:** Includes Win32 headers, `d3d.h`, `ddraw.h`, Wine list/debug utilities, and `wine/wined3d.h`.
- **Integration role:** Shared ABI between translation units in this DLL; defines ownership/refcount/state model and helper conversion utilities used everywhere.
- **Risks:** Large shared mutable structures and many inline helpers make invariant violations easy (refcount ownership, texture location sync, lost-surface state); macros like size-copy can hide partial-structure semantics bugs if misused.
- **Study notes:** Treat as the canonical map of object relationships; when debugging, start here to understand which object owns which `wined3d` resource and which interface refcount gate triggers destruction.


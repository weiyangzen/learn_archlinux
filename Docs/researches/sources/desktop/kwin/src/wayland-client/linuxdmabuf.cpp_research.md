# Research: sources/desktop/kwin/src/wayland-client/linuxdmabuf.cpp

Source group: `group-011457-1489ba05402c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/desktop/kwin/src/wayland-client/CMakeLists.txt`
- **Purpose:** Registers Wayland client helper sources in the `kwin` target and sets up a dedicated logging category.
- **Important config/symbols:**  
  - `target_sources(kwin PRIVATE linuxdmabuf.cpp viewporter.cpp)` wires both protocol wrappers into the build.  
  - `ecm_qt_declare_logging_category(... IDENTIFIER KWIN_WAYLAND_CLIENT CATEGORY_NAME kwin_wayland_client)` generates logging declarations used by dmabuf code.
- **Dependencies:** KDE ECM Qt logging macros; generated header `waylandclientlogging.h`.
- **Integration role:** Build-system glue for the Wayland client-side protocol adapters.
- **Risks:** If this logging category declaration changes or is removed, `qCWarning/qCDebug(KWIN_WAYLAND_CLIENT, ...)` sites in `linuxdmabuf.cpp` break.

## `sources/desktop/kwin/src/wayland-client/linuxdmabuf.cpp`
- **Purpose:** Implements client-side wrappers for `zwp_linux_dmabuf_v1` and feedback protocol objects, including dmabuf import and format/modifier discovery.
- **Important symbols/configuration:**  
  - `LinuxDmabufFeedbackV1` handles protocol callbacks: `done`, `format_table`, `main_device`, `tranche_*`.  
  - `LinuxDmabufV1` binds global, tracks default feedback, and imports buffers via `zwp_linux_buffer_params_v1_create_immed`.  
  - `deserializeDeviceId()` expects `wl_array` size exactly equal to `sizeof(dev_t)`.
- **Dependencies:**  
  - Generated protocol header `wayland-linux-dmabuf-v1-client-protocol.h`.  
  - DRM APIs (`drmGetDeviceFromDevId`, `drmDevicesEqual`, `drmFreeDevice`) from `xf86drm.h`.  
  - Internal types: `GraphicsBuffer`, `DmaBufAttributes`, `MemoryMap`, `FormatModifierMap`.
- **Integration role:** Bridges KWin graphics buffers to Wayland dmabuf buffers and exposes compositor feedback (device path + supported format/modifier tranches).
- **Risks:**  
  - `tranche_formats()` trusts compositor-provided `index` values without explicit bounds check against mapped table size (potential OOB read on malformed input).  
  - `m_formats` is appended to on tranche parsing and not reset on `done`; stale entries may persist across feedback updates if protocol content shrinks.  
  - Multi-GPU handling is explicitly incomplete (`TODO`, ignores non-main-device tranche).  
  - `importBuffer()` assumes valid dmabuf attributes and caller-managed lifetimes; misuse can cause protocol errors/lifetime bugs.
- **Study notes:** Verify callers of `formats()`/`tranches()` to confirm whether cumulative `m_formats` is intentional and whether update sequencing relies primarily on `tranches()`.

## `sources/desktop/kwin/src/wayland-client/linuxdmabuf.h`
- **Purpose:** Declares exported Wayland dmabuf client API used by other KWin components.
- **Important symbols/configuration:**  
  - `LinuxDmabufFeedbackV1` (`QObject`) exposes `formats()`, `devicePath()`, `tranches()`, and `changed()` signal.  
  - `Tranche` models per-tranche format/modifier map plus `scanout` flag.  
  - `LinuxDmabufV1` exposes `handle()`, `mainDevice()`, `formats()`, `importBuffer(...)`, `getSurfaceFeedback(...)`.
- **Dependencies:** Qt core containers/signals, Wayland forward declarations, `core/drm_formats.h`, `utils/memorymap.h`, `core/graphicsbuffer` contract via pointer usage.
- **Integration role:** Public interface boundary for dmabuf protocol handling in KWin’s Wayland client layer.
- **Risks:** Lifetime contract is caller-heavy (`importBuffer` comment), so misuse by consumers is easy if ownership rules are not enforced consistently.
- **Study notes:** Track all `getSurfaceFeedback()` consumers to confirm they connect `changed()` and refresh capability decisions correctly.

## `sources/desktop/kwin/src/wayland-client/viewporter.cpp`
- **Purpose:** Implements thin RAII wrappers for the Wayland `wp_viewporter` protocol and per-surface `wp_viewport`.
- **Important symbols/configuration:**  
  - `Viewport::setSource(const RectF&)` converts doubles to `wl_fixed` and calls `wp_viewport_set_source`.  
  - `Viewport::setDestination(const QSize&)` sets integer destination size.  
  - `Viewporter::createViewport(wl_surface*)` creates per-surface viewport object.
- **Dependencies:** Generated `wayland-viewporter-client-protocol.h`, Wayland registry binding APIs, `Rect/RectF` types from core geometry.
- **Integration role:** Encapsulates crop/scale configuration for Wayland surfaces using the viewporter extension.
- **Risks:** No local validation of negative/invalid sizes or protocol constraints; relies on caller correctness and compositor protocol enforcement.
- **Study notes:** Inspect call sites for source/destination updates to ensure commit ordering and object lifetime match Wayland expectations.

## `sources/desktop/kwin/src/wayland-client/viewporter.h`
- **Purpose:** Declares exported wrapper classes for viewporter protocol objects.
- **Important symbols/configuration:**  
  - `Viewport` API: `setSource(QSize)`, `setSource(RectF)`, `setDestination(QSize)`.  
  - `Viewporter` API: constructor from registry global and `createViewport(wl_surface*)`.  
  - Both store raw Wayland handles as `*const` members and destroy them in destructors (implemented in `.cpp`).
- **Dependencies:** Forward-declared Wayland protocol structs; geometry include `core/rect.h`; STL `std::unique_ptr` usage in API.
- **Integration role:** Header-level client abstraction used by higher-level rendering/surface code when viewporter extension is available.
- **Risks:** Wrapper is intentionally minimal; no ownership sharing or nullability safeguards in API surface.
- **Study notes:** Confirm whether protocol version passed to constructor is capped externally; wrapper itself does not guard version-specific behavior.


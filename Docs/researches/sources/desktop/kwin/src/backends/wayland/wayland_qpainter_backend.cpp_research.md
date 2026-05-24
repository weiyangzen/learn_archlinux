# Research: sources/desktop/kwin/src/backends/wayland/wayland_qpainter_backend.cpp

Source group: `group-011245-a56eae669aac`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/backends/wayland/CMakeLists.txt`
- **Purpose:** Registers the Wayland backend implementation units into the `kwin` target.
- **Important symbols/config:** `target_sources(kwin PRIVATE ...)` selects backend modules; `target_link_libraries(...)` links `Plasma::KWaylandClient`, `Wayland::Client`, `gbm::gbm`.
- **Dependencies:** Build-time coupling to KWayland client wrappers, raw Wayland client protocol, and GBM buffer management.
- **Integration role:** Defines the backend’s compilation and link surface; missing entries here would silently exclude runtime features.
- **Risks:** Tight library coupling means protocol/ABI changes in Wayland or KWayland can break this backend at build/runtime.
- **Study notes:** Cross-check this list against backend class factories (`WaylandBackend::create*Backend`) when adding/removing modules.

### `sources/desktop/kwin/src/backends/wayland/color_manager.cpp`
- **Purpose:** Implements Wayland color-management protocol glue: capability discovery, color description encoding/decoding, and surface feedback propagation.
- **Important symbols/config:** `ColorManager`, `ImageDescriptionListener`, `ColorSurfaceFeedback`; protocol listeners `wp_color_manager_v1_listener`, `wp_image_description_info_v1_listener`; unit scales `s_primariesUnit=1e-6`, `s_minLuminanceUnit=1e-4`.
- **Dependencies:** `core/colorspace.h` (`ColorDescription`, `Colorimetry`, `TransferFunction`) and generated `wayland-color-management-v1-client-protocol.h`.
- **Integration role:** Supplies per-surface image description objects and receives compositor-preferred color info used by outputs/layers.
- **Risks:**  
  - `createImageDescription()` has an explicit TODO assuming immediate compositor object creation (potential lifetime race on other compositors).  
  - `target_primaries` handler uses division by `s_primariesUnit` while other handlers multiply; this looks inconsistent and may inflate coordinates.
  - `supportedIntent()` is ignored, so render-intent negotiation is effectively hardcoded elsewhere.
- **Study notes:** Verify protocol unit conventions against the spec and audit all `primaries` conversion paths for symmetry.

### `sources/desktop/kwin/src/backends/wayland/color_manager.h`
- **Purpose:** Declares color-management helper classes used by Wayland display/output/layer code.
- **Important symbols/config:** `ColorManager::supports*`, `createImageDescription()`, `ImageDescriptionListener::done` signal, `ColorSurfaceFeedback::preferredColorChanged`.
- **Dependencies:** Qt object/signals system plus Wayland color-management protocol types.
- **Integration role:** Header-level contract for color capability checks and asynchronous preferred-color feedback plumbing.
- **Risks:** Raw protocol pointers are owned/destroyed manually; misuse outside these wrappers risks double-destroy or use-after-free.
- **Study notes:** Track where `ColorSurfaceFeedback` instances are created to understand output color-state updates end-to-end.

### `sources/desktop/kwin/src/backends/wayland/wayland_backend.cpp`
- **Purpose:** Core nested-Wayland backend runtime: display init, output lifecycle, input device adaptation, pointer lock handling, and buffer import.
- **Important symbols/config:** `WaylandBackend`, `WaylandSeat`, `WaylandInputDevice`, `WaylandBuffer`; `WaylandBackendOptions`; `importBuffer()` SHM/DMABUF path; compositor choices from `supportedCompositors()`.
- **Dependencies:** KWayland input/surface APIs, `WaylandDisplay`, DRM/GPU manager/render device stack, `Compositor` output-layer queries, low-level `wl_*`.
- **Integration role:** Central orchestrator that binds protocol objects to KWin abstractions (`OutputBackend`, `InputBackend`, render backends).
- **Risks:**  
  - `createOutput()` blocks on `wl_display_roundtrip()` until ready; host compositor misbehavior can stall startup.  
  - Pointer-lock toggle bound to `KEY_RIGHTCTRL` in keyboard handler is hardwired behavior.  
  - Buffer cache keyed by `GraphicsBuffer*` relies on `defunct` signal timing for cleanup.
- **Study notes:** Follow `importBuffer()` + `WaylandBuffer::lock/unlock` to understand lifetime ownership between KWin and host compositor releases.

### `sources/desktop/kwin/src/backends/wayland/wayland_backend.h`
- **Purpose:** Declares backend-side input, seat, buffer wrapper, and main Wayland backend interfaces/options.
- **Important symbols/config:** `WaylandBackendOptions` (`socketName`, output count/scale/size/fullscreen), `pointerLockChanged` signal, backend factory overrides.
- **Dependencies:** KWin core backend interfaces (`OutputBackend`, `InputBackend`, `InputDevice`), Qt containers/smart pointers, forward-declared Wayland/KWayland types.
- **Integration role:** Defines the cross-module API consumed by EGL/QPainter backends and outputs.
- **Risks:** Interface exposes many raw pointers (`DrmDevice*`, `RenderDevice*`, protocol objects); callers must handle nullability and lifetime discipline.
- **Study notes:** Compare declarations with cpp behavior for ownership assumptions (notably `m_renderDevice` non-owning pointer).

### `sources/desktop/kwin/src/backends/wayland/wayland_display.cpp`
- **Purpose:** Owns the Wayland connection/registry and binds all required globals; runs an event thread coordinating nonblocking dispatch.
- **Important symbols/config:** `WaylandEventThread`, `WaylandDisplay::initialize()`, `registry_global()` protocol binding switch, fatal capability checks.
- **Dependencies:** Raw Wayland client API, generated protocol headers, KWayland wrappers, Linux polling/pipe primitives.
- **Integration role:** Supplies shared protocol managers (`compositor`, `seat`, `dmabuf`, `viewporter`, `colorManager`, etc.) to backend/output/layer components.
- **Risks:**  
  - Missing required globals cause hard failure; optional globals are tolerated.  
  - Event-thread synchronization (`prepare_read`/`dispatch_pending`) is subtle; regressions here can deadlock or spin.  
  - Destructor assumes event thread exists if object lived through init path.
- **Study notes:** Re-read `dispatch()`/`run()` interplay to understand wake/flush ordering and why `aboutToBlock/awake` hooks are used upstream.

### `sources/desktop/kwin/src/backends/wayland/wayland_display.h`
- **Purpose:** Declares the protocol-object registry and accessor surface for Wayland runtime services.
- **Important symbols/config:** Accessors for required/optional globals (`linuxDmabuf`, `presentationTime`, `tearingControl`, `fractionalScale`, `colorManager`, etc.).
- **Dependencies:** QObject plus forward-declared Wayland protocol structs and KWayland wrappers.
- **Integration role:** Stable read API for all backend subcomponents to query host compositor capabilities.
- **Risks:** Wide nullable accessor set means callers must feature-gate correctly before use.
- **Study notes:** Map each accessor to `registry_global()` binding branch to see version caps and fatal vs non-fatal expectations.

### `sources/desktop/kwin/src/backends/wayland/wayland_egl_backend.cpp`
- **Purpose:** Implements OpenGL/EGL rendering path on nested Wayland outputs, including layer swapchains and cursor layer updates.
- **Important symbols/config:** `WaylandEglLayer`, `WaylandEglCursorLayer`, `WaylandEglBackend`; `bufferAgeEnabled` via `KWIN_USE_BUFFER_AGE`; format selection via `filterAndSortFormats`.
- **Dependencies:** EGL/GL context stack, DRM formats/modifiers, `EglSwapchain`, `GLRenderTimeQuery`, backend DMABUF format table.
- **Integration role:** Provides `compatibleOutputLayers()` for compositor rendering and commits produced buffers through `WaylandLayer`/cursor paths.
- **Risks:**  
  - Format negotiation failure returns no frame path (`Could not find a suitable render format`).  
  - Heavy reliance on successful `makeCurrent()` each frame.  
  - Cursor and primary paths diverge; behavior mismatches can appear under scaling/hotspot transforms.
- **Study notes:** Inspect layer z-order creation (`primary` + 4 generic + cursor) to understand multi-layer composition semantics.

### `sources/desktop/kwin/src/backends/wayland/wayland_egl_backend.h`
- **Purpose:** Declares EGL backend classes and layer contracts for GL rendering on Wayland.
- **Important symbols/config:** `WaylandEglLayer::doBeginFrame/doEndFrame`, cursor-layer specialization, backend `init()` + output-layer compatibility.
- **Dependencies:** `EglBackend`, native fence support, damage journal, shared `WaylandLayer` base.
- **Integration role:** Header contract used by compositor/render scheduling and by `WaylandBackend` backend factory.
- **Risks:** Layer classes hold backend raw pointers; teardown ordering must remain strict to avoid dangling access.
- **Study notes:** Compare with QPainter backend headers to see shared layer contract and backend-specific differences.

### `sources/desktop/kwin/src/backends/wayland/wayland_layer.cpp`
- **Purpose:** Shared non-cursor Wayland surface layer logic: subsurface setup, viewport/tearing/color controls, and commit path.
- **Important symbols/config:** `WaylandLayer::test()`, `setBuffer()`, `commit()`, synchronized subsurface mode, color-surface feature gating.
- **Dependencies:** `WaylandOutput`, `WaylandDisplay`, KWayland `Surface/SubSurface`, color manager, viewporter, tearing-control protocol.
- **Integration role:** Common commit engine used by both EGL and QPainter primary/generic layers.
- **Risks:**  
  - `test()` rejects non-sRGB when color protocol unsupported, potentially disabling advanced color paths silently.  
  - Fractional scaling workaround notes expected blur in some cases.  
  - `m_fractionalScale` exists but is not actively used here.
- **Study notes:** Follow commit ordering with `WaylandOutput::present()`; subsurfaces commit before main surface for atomicity.

### `sources/desktop/kwin/src/backends/wayland/wayland_layer.h`
- **Purpose:** Declares reusable Wayland layer base state for buffer commits and protocol sidecars.
- **Important symbols/config:** Owned `m_surface`, `m_subSurface`, protocol handles (`m_tearingControl`, `m_colorSurface`, `m_viewport`), `m_pendingBuffer/m_pendingDamage`.
- **Dependencies:** `OutputLayer`, `GraphicsBuffer`, Wayland protocol forward declarations.
- **Integration role:** Unifies common layer data model so EGL/QPainter implementations only provide rendering specifics.
- **Risks:** Multiple optional protocol handles increase conditional complexity in commit/test behavior.
- **Study notes:** Track which members are written only in ctor/dtor versus per-frame to isolate stateful bugs.

### `sources/desktop/kwin/src/backends/wayland/wayland_logging.cpp`
- **Purpose:** Defines backend logging category.
- **Important symbols/config:** `Q_LOGGING_CATEGORY(KWIN_WAYLAND_BACKEND, "kwin_wayland_backend", QtWarningMsg)`.
- **Dependencies:** Qt logging framework.
- **Integration role:** Central category used for warnings/critical diagnostics across backend files.
- **Risks:** Default threshold `QtWarningMsg` suppresses lower verbosity unless overridden.
- **Study notes:** Useful anchor for runtime debugging (`QT_LOGGING_RULES`).

### `sources/desktop/kwin/src/backends/wayland/wayland_logging.h`
- **Purpose:** Exposes logging category declaration for backend modules.
- **Important symbols/config:** `Q_DECLARE_LOGGING_CATEGORY(KWIN_WAYLAND_BACKEND)`.
- **Dependencies:** `<QLoggingCategory>`.
- **Integration role:** Enables uniform `qCWarning/qCDebug/qCCritical` usage without duplicate category definitions.
- **Risks:** None significant; standard Qt logging pattern.
- **Study notes:** Keep include lightweight to avoid unnecessary compile dependencies.

### `sources/desktop/kwin/src/backends/wayland/wayland_output.cpp`
- **Purpose:** Implements nested Wayland output/window lifecycle, frame presentation tracking, cursor surface handling, pointer lock, scale/configure updates, and per-output layer commits.
- **Important symbols/config:** `WaylandOutput`, `WaylandCursor`, `FrameData`, presentation listeners, fractional scale listener, `updateColor()`, `inhibitShortcuts()`.
- **Dependencies:** `RenderLoop`, `OutputFrame`, KWayland xdg shell/decoration/pointer constraints, presentation-time/tearing/fractional-scale/color protocols.
- **Integration role:** Bridge between compositor output pipeline and host compositor surface/frame callbacks; owns output-local policy (title, dpms, locking).
- **Risks:**  
  - Configure throttling tied to refresh (`1000000/refreshRate`) may delay resize reactions.  
  - Frame queue (`m_frames`) assumes callback ordering; protocol anomalies could desync.  
  - Window title uses literal em dash and state text; UX/localization coupling with lock state.
- **Study notes:** Trace `present()` -> callbacks -> `framePresented()` for timing/safety margin derivation.

### `sources/desktop/kwin/src/backends/wayland/wayland_output.h`
- **Purpose:** Declares output and cursor classes for nested Wayland backend presentation.
- **Important symbols/config:** Output methods `present()`, `testPresentation()`, pointer lock API, configure/color helpers, frame callback statics.
- **Dependencies:** `BackendOutput`, Qt timers, KWayland shell/pointer types, protocol forward declarations.
- **Integration role:** Public contract used by render backends (`setOutputLayers`, `outputLayers`) and backend control paths.
- **Risks:** Mix of protocol raw pointers and Qt/KWayland smart ownership requires strict destructor ordering.
- **Study notes:** Header clearly exposes which behaviors are output-local versus backend-global (good navigation point for future changes).

### `sources/desktop/kwin/src/backends/wayland/wayland_qpainter_backend.cpp`
- **Purpose:** Implements software rendering path (QPainter) for nested Wayland, with primary and cursor layers and SHM-backed swapchains.
- **Important symbols/config:** `WaylandQPainterPrimaryLayer`, `WaylandQPainterCursorLayer`, `WaylandQPainterBackend`, `QPainterSwapchain`, `ShmGraphicsBufferAllocator`.
- **Dependencies:** QPainter backend abstractions, SHM graphics buffers, shared `WaylandLayer`/`WaylandOutput` commit logic.
- **Integration role:** Fallback/alternative compositor path when EGL is unavailable or not selected.
- **Risks:**  
  - Uses linear SHM formats; performance and bandwidth can degrade at high resolutions/scales.  
  - Cursor path bypasses `WaylandLayer` (direct cursor update), so behavior can differ from EGL cursor pipeline.
- **Study notes:** Compare damage handling (`DamageJournal`) here vs EGL buffer-age behavior for repaint efficiency differences.

### `sources/desktop/kwin/src/backends/wayland/wayland_qpainter_backend.h`
- **Purpose:** Declares QPainter backend and its per-output layer classes.
- **Important symbols/config:** `doBeginFrame/doEndFrame`, `accumulateDamage`, allocator accessor, compatible-layer override.
- **Dependencies:** `QPainterBackend`, damage journal, shared Wayland layer base.
- **Integration role:** Header-level interface for software composition path used by backend factory.
- **Risks:** Backend owns allocator and layer creation; output add/remove ordering must stay aligned with `WaylandBackend` signals.
- **Study notes:** Good entry point for understanding non-GL rendering control flow before diving into cpp implementation.


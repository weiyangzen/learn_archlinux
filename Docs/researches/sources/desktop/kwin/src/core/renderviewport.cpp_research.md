# Research: sources/desktop/kwin/src/core/renderviewport.cpp

Source group: `group-011248-c92395515f55`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/src/core/outputlayer.h`
- **Purpose:** Abstract per-output composition layer contract (primary plane, cursor-only plane, overlays), including repaint tracking and frame lifecycle (`beginFrame`/`endFrame`).
- **Important symbols/config:** `OutputLayerType`, `OutputLayerBeginFrameInfo`, scanout APIs (`importScanoutBuffer`, `setScanoutCandidate`), geometry/transforms (`sourceRect`, `targetRect`, `offloadTransform`, `bufferTransform`), color pipeline (`setColor`), z-order (`zpos`, `minZpos`, `maxZpos`), format filtering (`filterAndSortFormats`).
- **Dependencies:** `BackendOutput`, `RenderLoop`, `Region`, `RenderTarget`, `ColorPipeline`, DRM format maps/modifiers, `SurfaceItem`, `OutputFrame`.
- **Integration role:** Sits between compositor scheduling and backend planes; coordinates repaint regions, direct scanout attempts, and per-layer color/format capabilities.
- **Risks:** Disabling primary layer can break output; async cursor-only layers can desync assumptions; incorrect transform/rect setup causes sampling/presentation errors; wrong alpha/format filtering can block hardware paths.
- **Study notes:** Trace concrete subclasses implementing `doBeginFrame`/`doEndFrame` and `supportedDrmFormats()` to understand backend-specific plane behavior.

### FILE: `sources/desktop/kwin/src/core/pixelgrid.h`
- **Purpose:** Utility helpers for snapping points/rects/sizes to integer pixel boundaries, including scale-aware snapping.
- **Important symbols/config:** `snapToPixelGrid*`, `snapToPixels(...)` overloads with `scale`.
- **Dependencies:** Qt geometry types and `<cmath>` rounding behavior.
- **Integration role:** Used in coordinate conversion paths to avoid subpixel drift and off-by-one rendering artifacts.
- **Risks:** Rounding strategy (`std::round`) may differ from floor/ceil expectations; repeated snap/unsnap cycles can accumulate layout shifts.
- **Study notes:** Compare with call sites that use `roundedIn/Out` to understand containment vs coverage guarantees.

### FILE: `sources/desktop/kwin/src/core/rect.cpp`
- **Purpose:** Non-inline operators for debug printing and binary serialization of `Rect` and `RectF`.
- **Important symbols/config:** `operator<<` for `QDebug`, `operator<<`/`>>` for `QDataStream`.
- **Dependencies:** `rect.h`, Qt debug/data stream APIs.
- **Integration role:** Enables logging and persistence/IPC transport of geometry primitives.
- **Risks:** Serialization is coordinate-based (`left/top/right/bottom`); any semantic change in `Rect` edges must keep stream compatibility.
- **Study notes:** Validate stream round-trips with both empty and negative/normalized cases.

### FILE: `sources/desktop/kwin/src/core/rect.h`
- **Purpose:** Defines KWin-native `Rect` (int) and `RectF` (float) with half-open edge semantics and QRect-compatible API surface.
- **Important symbols/config:** Edge semantics (`right = x+width`, `bottom = y+height`), extensive geometry ops (`contains`, `intersects`, `united`, `intersected`, scaling, rounding), implicit conversion operators to Qt rect types.
- **Dependencies:** Qt core geometry types, margins, `Q_GADGET`/`Q_PROPERTY`, `<algorithm>`, `<cmath>`.
- **Integration role:** Core geometric foundation for regions, render viewport mapping, and output/layer geometry.
- **Risks:** Semantic mismatch with Qt’s inclusive `QRect` edges; implicit conversions can hide off-by-one; exact float equality in `RectF::operator==` is strict.
- **Study notes:** Focus on conversion constructors/operators and `rounded`/`roundedIn`/`roundedOut` behavior to avoid subtle clipping bugs.

### FILE: `sources/desktop/kwin/src/core/region.cpp`
- **Purpose:** Implements `Region` and `RegionF` boolean ops and construction using banded scanline algorithms.
- **Important symbols/config:** Internal band ops (`sliceBand`, `mergeBands`, `subtractBands`, `xorBands`, `intersectBands`, `coalesceBands`), constructors from `QRegion`, conversion to `QRegion`, sorting/building paths (`fromSortedRects`, `fromUnsortedRects`, `fromRectsSortedByY`), scaling/rounding conversions.
- **Dependencies:** `region.h`, `rect.h`, Qt containers/spans/streams/debug, C++ ranges/memcpy.
- **Integration role:** High-performance clip/damage math for compositor repaint regions and coordinate transforms.
- **Risks:** Algorithms assume ordering invariants; float variant uses exact comparisons (no epsilon); `bandByY` is linear scan (possible hotspot); `std::memcpy` assumes trivially copyable storage semantics.
- **Study notes:** Read long internal comments—they document the sweep-line invariants and are essential for safe modifications.

### FILE: `sources/desktop/kwin/src/core/region.h`
- **Purpose:** Public API for `Region`/`RegionF`, including boolean algebra, translation/scaling, and factory constructors with ordering contracts.
- **Important symbols/config:** Strong invariants on sorted/banded rectangles; `infinite()` sentinel regions; operator overload set mirroring set operations.
- **Dependencies:** `core/rect.h`, `QRegion`, `QSpan`, Qt containers.
- **Integration role:** Shared abstraction for damage tracking, clipping, and geometry exchange across rendering pipeline.
- **Risks:** Incorrect use of `fromSortedRects` with invalid inputs can violate internal assumptions; `infinite()` relies on extreme numeric bounds that require careful arithmetic handling.
- **Study notes:** Treat `rects()` output as canonical sorted form; if building custom regions, prefer `fromUnsortedRects` unless invariants are guaranteed.

### FILE: `sources/desktop/kwin/src/core/renderbackend.cpp`
- **Purpose:** Base runtime behavior for render timing queries and default backend fallbacks.
- **Important symbols/config:** `RenderTimeSpan::operator|`, `CpuRenderTimeQuery`, `OutputFrame` lifecycle (`presented`, destructor drop notification), default `RenderBackend` stubs (`supportedFormats`, `testImportBuffer`).
- **Dependencies:** `renderbackend.h`, `renderloop_p.h`, Qt app/thread APIs, DRM format constants.
- **Integration role:** Connects frame completion timing to `RenderLoopPrivate` and presentation feedback distribution.
- **Risks:** `OutputFrame` must be finalized on main thread; forgetting to call `presented()` triggers dropped-frame path; default format support is minimal (`XRGB8888 + LINEAR`).
- **Study notes:** Track where `OutputFrame` instances are created/consumed to verify proper completion semantics.

### FILE: `sources/desktop/kwin/src/core/renderbackend.h`
- **Purpose:** Declares rendering backend interface and frame-level metadata/timing abstractions.
- **Important symbols/config:** `PresentationFeedback` interface, `RenderTimeQuery` hierarchy, `OutputFrame` metadata (content type, presentation mode, HDR/brightness hints), `RenderBackend` virtual API.
- **Dependencies:** DRM format types, render target/effect globals, Qt object system.
- **Integration role:** Backend implementations plug into compositor through this contract; `OutputFrame` carries scheduling and presentation data end-to-end.
- **Risks:** Optional metadata fields may be silently ignored if not propagated; interface allows backend heterogeneity, so callers must handle missing capabilities.
- **Study notes:** Compare backend subclasses for real behavior of `compatibleOutputLayers()` and buffer import testing.

### FILE: `sources/desktop/kwin/src/core/renderdevice.cpp`
- **Purpose:** Manages per-DRM render device resources across EGL and Vulkan, including Vulkan device discovery and reset handling.
- **Important symbols/config:** Env flags `KWIN_DISABLE_VULKAN`, `KWIN_VULKAN_VALIDATION`; Vulkan instance/device creation; required extension set; DRM-node matching via `VK_EXT_physical_device_drm`; lazy EGL context caching; merged import format capability map.
- **Dependencies:** `DrmDevice`, `EglDisplay/EglContext`, `VulkanDevice`, Vulkan RAII API, env helpers, logging categories.
- **Integration role:** Central hardware abstraction used to allocate/import GPU resources and recover from device loss.
- **Risks:** Strict extension requirements can disable Vulkan path; float/equality and device-node matching edge cases may skip valid devices; reset flow is asynchronous and requires resource lifecycle discipline.
- **Study notes:** Validate behavior on software DRM/faux devices and multi-GPU systems; inspect `VulkanDevice::supportedFormats()` for import compatibility impact.

### FILE: `sources/desktop/kwin/src/core/renderdevice.h`
- **Purpose:** Declares `RenderDevice` API for DRM/EGL/Vulkan access and format capability querying.
- **Important symbols/config:** `open(path, authenticatedFd)`, `eglContext(shareContext)` lazy semantics, `allImportableFormats()`, reset state query `isInReset()`.
- **Dependencies:** QObject, Vulkan RAII types, DRM format map.
- **Integration role:** Entry point for backend/device setup and rendering context acquisition.
- **Risks:** Ownership is strict (`unique_ptr` members); consumers must tolerate null Vulkan device and temporary reset windows.
- **Study notes:** Audit call sites for reset-aware resource allocation retries.

### FILE: `sources/desktop/kwin/src/core/renderjournal.cpp`
- **Purpose:** Implements adaptive estimator for future render time using smoothed mean + variance margin.
- **Important symbols/config:** `mix(...)`, time constants (`500ms` mean, `6s` variance), clamped update ratios, conservative output `m_result + 2*m_variance`.
- **Dependencies:** `<algorithm>`, `<cmath>`, chrono.
- **Integration role:** Feeds `RenderLoop` scheduling decisions (`expectedCompositingTime`).
- **Risks:** Heuristic tuning may under/over-estimate on bursty workloads; long idle gaps intentionally alter weighting.
- **Study notes:** Replay telemetry to verify estimator stability under mode switches (vsync/async/VRR).

### FILE: `sources/desktop/kwin/src/core/renderjournal.h`
- **Purpose:** Declares small stateful render-time predictor.
- **Important symbols/config:** `add(renderTime, presentationTimestamp)`, `result()`, internal state (`m_result`, `m_variance`, `m_lastAdd`).
- **Dependencies:** chrono, optional.
- **Integration role:** Lightweight scheduling primitive embedded in render loop private state.
- **Risks:** Assumes monotonic presentation timestamps; bad input order can distort estimates.
- **Study notes:** Confirm timestamp source consistency with `RenderLoopPrivate::notifyVblank`.

### FILE: `sources/desktop/kwin/src/core/renderloop.cpp`
- **Purpose:** Implements per-output compositor scheduling, frame pacing, buffering mode selection, and VRR/tearing-aware repaint timing.
- **Important symbols/config:** `scheduleRepaint` logic, expected compositing time from `RenderJournal` + safety margin, dynamic double/triple buffering hysteresis, `maxPendingFrameCount`, delayed VRR timer, performance CSV logging via `KWIN_LOG_PERFORMANCE_DATA`.
- **Dependencies:** `RenderLoopPrivate`, `RenderJournal`, workspace/window/surface state, Qt timers/events, presentation modes.
- **Integration role:** Central timing controller emitting `frameRequested` and consuming frame completion (`OutputFrame::presented` path).
- **Risks:** Complex branching by presentation mode can cause frame drops/jitter if assumptions break; timestamp anomalies are corrected but can perturb pacing; VRR gating tied to active-window heuristics.
- **Study notes:** Correlate `pendingFrameCount`, `presentationMode`, and `nextPresentationTimestamp` in traces when diagnosing stutter.

### FILE: `sources/desktop/kwin/src/core/renderloop.h`
- **Purpose:** Public scheduler interface for compositing per output.
- **Important symbols/config:** Inhibit/uninhibit lifecycle, frame preparation guards, repaint scheduling API with optional `Item`/`OutputLayer`, timing getters, presentation mode setters, signals (`frameRequested`, `framePresented`).
- **Dependencies:** QObject and compositor-global enums/types.
- **Integration role:** Contract between compositor core and backend presentation pipeline.
- **Risks:** Misordered `prepareNewFrame`/`newFramePrepared` calls can suppress repaint scheduling; direct-connection requirement for `frameRequested` is operationally important.
- **Study notes:** Verify signal connection type and ensure pending-frame accounting matches backend behavior.

### FILE: `sources/desktop/kwin/src/core/renderloop_p.h`
- **Purpose:** Private state and helper API backing `RenderLoop`.
- **Important symbols/config:** Timers (`compositeTimer`, `delayedVrrTimer`), pacing state (`lastPresentationTimestamp`, `nextPresentationTimestamp`, `pendingFrameCount`), buffering hysteresis fields, debug output stream.
- **Dependencies:** `renderbackend.h` (for `RenderTimeSpan`/`PresentationMode`), `renderjournal.h`.
- **Integration role:** Encapsulates scheduling internals and frame completion bookkeeping.
- **Risks:** State machine complexity; incorrect transitions can deadlock scheduling or overqueue frames.
- **Study notes:** Use this header as map of all mutable scheduler state when reading cpp logic.

### FILE: `sources/desktop/kwin/src/core/rendertarget.cpp`
- **Purpose:** Implements `RenderTarget` wrapper over either `GLFramebuffer` or `QImage`, with transform/color metadata.
- **Important symbols/config:** Constructors set transform from FBO color attachment content transform; `transformedSize/Rect`, accessors for framebuffer/texture/image.
- **Dependencies:** OpenGL utils/framebuffer abstractions, color description, output transform.
- **Integration role:** Uniform render destination abstraction used by viewport/projection and composition steps.
- **Risks:** Assumes either framebuffer or image is valid (`Q_UNREACHABLE` otherwise); transform correctness depends on texture metadata.
- **Study notes:** Inspect all construction sites to confirm lifetime/ownership of raw pointers.

### FILE: `sources/desktop/kwin/src/core/rendertarget.h`
- **Purpose:** Declares render destination abstraction with geometry transform and colorspace context.
- **Important symbols/config:** Dual constructors (GPU FBO vs CPU image), `colorDescription()` for color-managed rendering.
- **Dependencies:** `colorspace.h`, `output.h`, `QImage`.
- **Integration role:** Common input to rendering and coordinate mapping code.
- **Risks:** Value object stores raw pointers without ownership; caller must guarantee target object lifetime.
- **Study notes:** Verify usage where render path can switch between software and GL.

### FILE: `sources/desktop/kwin/src/core/renderviewport.cpp`
- **Purpose:** Implements mapping between logical, device, and render-target coordinate spaces plus projection matrix construction.
- **Important symbols/config:** `createProjectionMatrix`, mapping families (`mapTo/FromDeviceCoordinates*`, `mapToRenderTarget*`, texture-space variants), scale/offset/transform composition, pixel snapping.
- **Dependencies:** `RenderTarget`, `OutputTransform`, `Rect/Region`, `pixelgrid` helpers, `QMatrix4x4`.
- **Integration role:** Critical geometry bridge for drawing, damage mapping, and transformed outputs.
- **Risks:** Multiple rounding policies (`rounded`, `roundedOut`, `roundedIn`) can affect clip coverage; transform+offset composition order is sensitive.
- **Study notes:** Validate mappings with rotated outputs and non-integer scale factors to catch alignment regressions.

### FILE: `sources/desktop/kwin/src/core/renderviewport.h`
- **Purpose:** Declares immutable viewport mapping utility used during a render pass.
- **Important symbols/config:** Stored immutable state (`m_transform`, `m_renderRect`, `m_scaledRenderRect`, `m_renderOffset`, matrix), comprehensive geometry conversion API.
- **Dependencies:** `output.h`, `region.h`, `QMatrix4x4`.
- **Integration role:** Shared helper for renderer/effects to convert between coordinate domains consistently.
- **Risks:** API overload richness can invite misuse (aligned vs contained vs raw float mapping).
- **Study notes:** Standardize call-site conventions for when to use aligned vs contained conversions.

### FILE: `sources/desktop/kwin/src/core/session.cpp`
- **Purpose:** Session backend factory and errno-to-session-error mapping.
- **Important symbols/config:** Ordered backend preference (`Logind`, `ConsoleKit`, `Noop`), `Session::create()` overloads, `errorFromErrno()` mapping (`EBUSY` special-cased).
- **Dependencies:** Session backend implementations (`session_logind`, `session_consolekit`, `session_noop`), libc `errno`.
- **Integration role:** Chooses runtime session control provider for device/session management.
- **Risks:** Backend order determines behavior; narrow errno mapping may collapse actionable failures into generic `Other`.
- **Study notes:** Confirm environment/packaging determines which backend constructors succeed first.


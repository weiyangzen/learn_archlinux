# Research: sources/desktop/kwin/src/plugins/screencast/outputscreencastsource.cpp

Source group: `group-011377-acabb07dde65`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/plugins/screencast/CMakeLists.txt`
- Purpose: Builds the `screencast` KWin plugin and declares all source units.
- Important symbols/configuration: `kcoreaddons_add_plugin(... INSTALL_NAMESPACE "kwin/plugins")`, logging category `kwin_screencast` (`KWIN_SCREENCAST`, default `Warning`), links `kwin`, `KF6::I18n`, `PkgConfig::PipeWire`, `Libdrm::Libdrm`.
- Dependencies: KWin core plugin API, PipeWire, libdrm, KDE i18n.
- Integration role: Entry point for plugin compilation and runtime logging wiring.
- Risks: Missing/incorrect PipeWire or DRM linkage breaks screencast plugin build/runtime.
- Study notes: Use this file first to map plugin boundaries and external libs.

### `sources/desktop/kwin/src/plugins/screencast/filteredsceneview.cpp`
- Purpose: Specialized `SceneView` that filters captured windows and forces repaints when capture-exclusion changes.
- Important symbols/configuration: `addWindowFilter(...)` for PID hiding and `Window::excludeFromCapture()`, `prePaint()` stamps `m_nextPresentationTimestamp`, `setRefreshRate()`.
- Dependencies: `SceneView`, `Window`, `Workspace`, damage/repaint pipeline.
- Integration role: Shared scene-capture primitive used by output/region screencast sources.
- Risks: Infinite repaint on every exclusion toggle (`Region::infinite()`); capture filtering correctness depends on window PID/exclusion semantics.
- Study notes: Verify where `m_nextPresentationTimestamp`/`m_refreshRate` are consumed (likely inherited `SceneView` behavior).

### `sources/desktop/kwin/src/plugins/screencast/filteredsceneview.h`
- Purpose: Declares `FilteredSceneView` override surface.
- Important symbols/configuration: ctor with `std::optional<pid_t> pidToHide`, `prePaint(...) override`, `setRefreshRate(uint)`.
- Dependencies: `scene/scene.h` (`SceneView` hierarchy).
- Integration role: Minimal API used by `OutputScreenCastSource` and `RegionScreenCastSource`.
- Risks: Header does not show extra members; behavior relies on base-class internals.
- Study notes: Pair with `scene/scene.h` for full repaint/timestamp semantics.

### `sources/desktop/kwin/src/plugins/screencast/main.cpp`
- Purpose: Plugin factory entry for screencast manager.
- Important symbols/configuration: `ScreencastManagerFactory`, `Q_PLUGIN_METADATA(... "metadata.json")`, `create()` returns `ScreencastManager`.
- Dependencies: KWin `PluginFactory`, Qt plugin macros.
- Integration role: Runtime load hook that instantiates screencast subsystem.
- Risks: Plugin metadata/factory mismatch would prevent loading.
- Study notes: Confirms manager is singleton-like per plugin instance.

### `sources/desktop/kwin/src/plugins/screencast/metadata.json`
- Purpose: Plugin metadata.
- Important symbols/configuration: `"EnabledByDefault": true`.
- Dependencies: KDE plugin metadata loader.
- Integration role: Enables screencast plugin automatically.
- Risks: Default-enabled means failures here can affect all users, not opt-in users only.
- Study notes: No feature flags exposed in this file.

### `sources/desktop/kwin/src/plugins/screencast/outputscreencastsource.cpp`
- Purpose: Screencast source for a single logical output.
- Important symbols/configuration: `drmFormat() = DRM_FORMAT_ARGB8888`, `resume()/pause()` lifecycle, `render(GLFramebuffer*)` damage-driven paint path, PID hide via `FilteredSceneView`, optional cursor embedding.
- Dependencies: Workspace/output model, OpenGL (`GLTexture`, `GLFramebuffer`), `ScreencastLayer`, compositor EGL backend.
- Integration role: Supplies frames/clock/geometry mapping to `ScreenCastStream`.
- Risks: Assumes EGL backend (`static_cast<EglBackend*>`), potential null `m_output` access after output removal if teardown ordering is off.
- Study notes: Compare with region/window sources to understand shared render contract.

### `sources/desktop/kwin/src/plugins/screencast/outputscreencastsource.h`
- Purpose: Interface/state for output screencast source.
- Important symbols/configuration: Overrides full `ScreenCastSource` contract, stores `QPointer<LogicalOutput>`, owns `ScreencastLayer`/`FilteredSceneView`/cursor view.
- Dependencies: `screencastsource.h`, Qt object lifetime tools.
- Integration role: Concrete source consumed by stream manager for output capture requests.
- Risks: `QPointer` protects deletion detection but methods still need null-safe access patterns.
- Study notes: Lifecycle flag `m_active` guards idempotent pause/resume.

### `sources/desktop/kwin/src/plugins/screencast/pipewirecore.cpp`
- Purpose: Creates and manages shared PipeWire core/loop connection.
- Important symbols/configuration: `pw_init/pw_deinit`, `pw_loop_new`, `QSocketNotifier` drives `pw_loop_iterate`, `onCoreError` handles `-EPIPE`.
- Dependencies: PipeWire C API, Qt event loop, KDE i18n/logging.
- Integration role: Shared backend connection used by multiple streams.
- Risks: Manual loop enter/leave and C resource ownership are error-prone; failure states propagated via `m_error` and signal.
- Study notes: This object bridges PipeWire polling into Qt main loop without a dedicated thread.

### `sources/desktop/kwin/src/plugins/screencast/pipewirecore.h`
- Purpose: Declares PipeWire core wrapper and failure signal.
- Important symbols/configuration: public raw `pwCore/pwContext/pwMainLoop`, `init()`, `isValid()`, `pipewireFailed`.
- Dependencies: PipeWire headers, QObject.
- Integration role: Shared connection object cached by manager.
- Risks: Exposes raw pointers publicly, increasing accidental misuse risk.
- Study notes: `self()` is declared but not defined in provided files; check elsewhere before assuming singleton usage.

### `sources/desktop/kwin/src/plugins/screencast/regionscreencastsource.cpp`
- Purpose: Screencast source for arbitrary screen region.
- Important symbols/configuration: Region+scale ctor validation, output-removal handling (`close()` vs pause/resume workaround), dynamic `refreshRate()` from intersecting outputs, cursor inclusion by region intersection.
- Dependencies: Workspace outputs, OpenGL capture path, `FilteredSceneView`, `ScreencastLayer`.
- Integration role: Implements region capture requested by screencast protocol.
- Risks: Uses `workspace()->outputs().front()` without empty-check; TODO indicates temporary output-layer coupling.
- Study notes: Timestamp uses steady clock (`m_last`) instead of output render-loop clock.

### `sources/desktop/kwin/src/plugins/screencast/regionscreencastsource.h`
- Purpose: Declares region source behavior/state.
- Important symbols/configuration: immutable `m_region`, `m_scale`, `m_pidToHide`; explicit `close()`.
- Dependencies: `core/rect.h`, source interface.
- Integration role: Concrete source for region requests in manager.
- Risks: Immutable region/scale simplify logic but require recreate for reconfiguration.
- Study notes: `m_closed` prevents duplicate `closed()` emissions.

### `sources/desktop/kwin/src/plugins/screencast/screencastbuffer.cpp`
- Purpose: Allocates and binds PipeWire buffers to KWin graphics buffers (DMA-BUF or MemFd).
- Important symbols/configuration: `DmaBufScreenCastBuffer::create`, `MemFdScreenCastBuffer::create`, explicit sync metadata wiring (`SPA_META_SyncTimeline`), timeline pre-signal.
- Dependencies: DRM allocator path (`EglBackend`/`DrmDevice`), SHM allocator, PipeWire SPA buffer layout.
- Integration role: Low-level memory bridge used by stream buffer callbacks.
- Risks: Strict data-block count checks can reject client buffers; sync timeline setup failures abort DMA-BUF path.
- Study notes: Good place to inspect explicit-sync interoperability details.

### `sources/desktop/kwin/src/plugins/screencast/screencastbuffer.h`
- Purpose: Buffer object model for stream rendering.
- Important symbols/configuration: base `ScreenCastBuffer` with `m_age`, DMA-BUF variant with texture/fbo/sync timeline, MemFd variant with mapped `GraphicsBufferView`.
- Dependencies: Graphics buffer abstractions, PipeWire.
- Integration role: Enables unified age/damage tracking independent of backing type.
- Risks: Manual ownership (`new`/`delete`) demands strict callback cleanup.
- Study notes: `m_age` ties directly to `DamageJournal` incremental repaint logic in stream code.

### `sources/desktop/kwin/src/plugins/screencast/screencastlayer.cpp`
- Purpose: Lightweight `OutputLayer` implementation for offscreen screencast rendering.
- Important symbols/configuration: `setRenderLoop(nullptr)` to avoid driving real output, beginFrame returns external framebuffer target, `supportedDrmFormats()` passthrough.
- Dependencies: KWin output-layer abstraction.
- Integration role: Adapts scene rendering pipeline to arbitrary screencast framebuffers.
- Risks: `m_buffer` is externally set each frame; misuse/order bugs could render to invalid target.
- Study notes: `doEndFrame()` always true and `releaseBuffers()` no-op emphasize wrapper-only role.

### `sources/desktop/kwin/src/plugins/screencast/screencastlayer.h`
- Purpose: Declares screencast output layer adapter.
- Important symbols/configuration: stores immutable format map, transient framebuffer pointer and damage region.
- Dependencies: `core/outputlayer.h`.
- Integration role: Shared by output and region sources for rendering into stream buffers.
- Risks: Raw `GLFramebuffer*` lifetime managed externally.
- Study notes: No QObject/Q_SIGNALS here; pure rendering adapter.

### `sources/desktop/kwin/src/plugins/screencast/screencastmanager.cpp`
- Purpose: Top-level orchestrator for Wayland screencast requests and stream creation.
- Important symbols/configuration: handlers for window/output/virtual-output/region requests, compositing-type guard (`OpenGLCompositing`), per-client PID hiding (`connection()->processId()`), cached `PipeWireCore`.
- Dependencies: Wayland screencast protocol interfaces, workspace/output backend, source classes, `ScreenCastStream`.
- Integration role: Entry control plane from protocol request to active PipeWire node.
- Risks: Hard requirement on OpenGL compositor; virtual output lifecycle tied to stream `finished` signal correctness.
- Study notes: `integrateStreams()` centralizes signal wiring and error propagation.

### `sources/desktop/kwin/src/plugins/screencast/screencastmanager.h`
- Purpose: Declares manager plugin API surface.
- Important symbols/configuration: private stream* methods by capture type, `getPipewireConnection()` cache.
- Dependencies: plugin base, Wayland screencast v1 headers.
- Integration role: Plugin-owned lifecycle root for all screencast sessions.
- Risks: No explicit teardown logic in header; relies on QObject graph and stream self-closing.
- Study notes: Good map for request routing paths.

### `sources/desktop/kwin/src/plugins/screencast/screencastsource.cpp`
- Purpose: Minimal constructor definition for abstract source base.
- Important symbols/configuration: empty `ScreenCastSource::ScreenCastSource()`.
- Dependencies: QObject base via header.
- Integration role: Common polymorphic base for output/region/window sources.
- Risks: None in this unit; behavior defined by subclasses.
- Study notes: Mainly exists for MOC/translation unit completeness.

### `sources/desktop/kwin/src/plugins/screencast/screencastsource.h`
- Purpose: Abstract capture-source contract used by stream engine.
- Important symbols/configuration: required methods for timing, format, rendering, cursor mapping, lifecycle; signals `frame()` and `closed()`.
- Dependencies: Qt QObject and KWin geometric/render types.
- Integration role: Decouples capture domain (window/output/region) from PipeWire streaming logic.
- Risks: Contract is broad; incomplete subclass implementations can break stream assumptions.
- Study notes: Use as checklist when auditing any new capture source implementation.

### `sources/desktop/kwin/src/plugins/screencast/screencaststream.cpp`
- Purpose: Core PipeWire stream engine: format negotiation, buffer lifecycle, rendering, cursor metadata, damage tracking, sync handling.
- Important symbols/configuration: DRM↔SPA format table, stream state/param callbacks, DMA-BUF modifier negotiation and fallback to MemFd, explicit sync timeline support, cursor modes (`Hidden/Embedded/Metadata`), frame pacing via `max_framerate`.
- Dependencies: PipeWire/SPA APIs, EGL/OpenGL backend, KWin cursor/compositor/source abstractions, DRM formats.
- Integration role: Data plane between KWin rendering and PipeWire node consumers.
- Risks: High complexity around modifier negotiation and sync can cause black/corrupt frames; fallback logic mutates offered modifiers over time; Nvidia/software special-case sync (`glFinish`) may impact latency.
- Study notes: Most critical file for behavior/perf/correctness; trace `createStream() -> onStreamParamChanged() -> newStreamParams() -> record()`.

### `sources/desktop/kwin/src/plugins/screencast/screencaststream.h`
- Purpose: Declares stream state machine and buffer/render pipeline interface.
- Important symbols/configuration: `Content` flags, cursor state struct, `m_dmabufParams` (fixated params), buffer/dequeue lists, `DamageJournal`.
- Dependencies: PipeWire structs/events, KWin DRM format utilities, Qt timer/signals.
- Integration role: Runtime state container for each active screencast session.
- Risks: Large mutable state surface increases ordering/race bug risk under asynchronous callbacks.
- Study notes: Header gives quick inventory for debugging lifecycle bugs.

### `sources/desktop/kwin/src/plugins/screencast/screencastutils.h`
- Purpose: Helper utilities for texture readback and region scaling.
- Important symbols/configuration: `grabTexture()` with transform handling, `mirrorVertically()`, NVIDIA/OpenGLES readback workaround, `scaleRegion(...)`.
- Dependencies: OpenGL/EGL context abstractions, GL shader/framebuffer utilities.
- Integration role: Shared rendering utility used by source implementations for `QImage` capture.
- Risks: Readback path is performance-sensitive; transform/invert mistakes would flip or rotate captured frames incorrectly.
- Study notes: Static-inline style means behavior is compile-time included in callers.

### `sources/desktop/kwin/src/plugins/screencast/windowscreencastsource.cpp`
- Purpose: Screencast source for a window and its popup transient subtree.
- Important symbols/configuration: recursive `add()` for popup transients, offscreen watch/unwatch with `refOffscreenRendering`, render via `scene->renderer()->renderItem(...)`, cursor inclusion requires both geometry intersection and focused top-level match.
- Dependencies: Window/workspace/input/cursor subsystems, scene renderer, OpenGL readback helpers.
- Integration role: Source backend for window-specific screencast requests.
- Risks: Dynamic window list updates require careful signal cleanup; bounding rect and target scale derived from first window may be fragile if list changes unexpectedly.
- Study notes: Distinct from output/region paths because it renders selected items, not full scene view.

### `sources/desktop/kwin/src/plugins/screencast/windowscreencastsource.h`
- Purpose: Declares window-source state and overrides.
- Important symbols/configuration: `m_windows` list, `m_active`, `m_renderCursor`, helpers `add/watch/unwatch/boundingRect`.
- Dependencies: `window.h`, base source interface.
- Integration role: Concrete capture source paired with `ScreenCastStream`.
- Risks: Assumes non-empty `m_windows` in several methods (index `m_windows[0]` in cpp).
- Study notes: Audit call paths that can trigger methods after all windows close to ensure no stale access.


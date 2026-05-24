# Research: sources/desktop/kwin/src/backends/drm/drm_egl_layer_surface.cpp

Source group: `group-011241-2094c9d0514e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/desktop/kwin/src/backends/drm/drm_crtc.cpp`
- **Purpose:** Implements `DrmCrtc` runtime behavior: property refresh, mode query, gamma ramp sizing, disable sequence, and current framebuffer tracking.
- **Important symbols/config:** `modeId`, `active`, `vrrEnabled`, `gammaLut*`, `ctm`, `degammaLut*`, `sharpnessStrength`; `postBlendingPipeline`; `gammaRampSize()` clamps atomic LUT size to `<=4096` (Intel issue workaround).
- **Dependencies:** `DrmObject` property querying, `DrmGpu` capability checks, `DrmAtomicCommit`, color-op classes (`DrmLutColorOp16`, `LegacyMatrixColorOp`), libdrm CRTC calls.
- **Integration role:** Supplies CRTC property state consumed by `DrmPipeline` atomic/legacy commits and color-management setup.
- **Risks:** Pipeline initialization is one-time (`if (!postBlendingPipeline)`), so later property capability changes may not rebuild ops; platform-specific exclusions (e.g., skip CTM on Nvidia) and known DEGAMMA instability.

### `sources/desktop/kwin/src/backends/drm/drm_crtc.h`
- **Purpose:** Declares CRTC object abstraction and exposed DRM properties/state.
- **Important symbols/config:** Public `DrmProperty` fields (mode/active/VRR/LUT/CTM/sharpness), `postBlendingPipeline`, `m_postBlendingColorOps`, `m_primaryPlane`, `m_currentBuffer`.
- **Dependencies:** Inherits `DrmObject`; references `DrmAtomicCommit`, `DrmFramebuffer`, `DrmPlane`, color-op types.
- **Integration role:** Shared state hub used by GPU/pipeline/output code for modeset, color pipeline matching, and buffer lifecycle.
- **Risks:** Public mutable properties increase coupling across backend components.

### `sources/desktop/kwin/src/backends/drm/drm_egl_backend.cpp`
- **Purpose:** GL/GBM DRM render backend bootstrap and layer factory.
- **Important symbols/config:** `initializeEgl()`, `init()`, `compatibleOutputLayers()`, `createDrmPlaneLayer(...)`, `createLayer(DrmVirtualOutput*)`.
- **Dependencies:** `EglBackend` base, `DrmBackend`/`DrmGpu`, EGL context creation, Wayland init.
- **Integration role:** Connects compositor rendering stack to DRM plane/virtual-output layer implementations.
- **Risks:** Backend lifetime ordering matters (`releaseBuffers()` + `cleanup()` before detaching render backend).

### `sources/desktop/kwin/src/backends/drm/drm_egl_backend.h`
- **Purpose:** Declares EGL GBM backend interface for DRM rendering.
- **Important symbols/config:** `DrmRenderBackend` virtual factory methods and `drmDevice()`/`compatibleOutputLayers()` contracts.
- **Dependencies:** `drm_render_backend.h`, `opengl/eglbackend.h`, DRM plane/gpu/output forward declarations.
- **Integration role:** Polymorphic backend used by DRM platform to create pipeline layers.
- **Risks:** Minimal state (`m_backend` raw pointer) assumes external ownership discipline.

### `sources/desktop/kwin/src/backends/drm/drm_egl_layer.cpp`
- **Purpose:** Per-plane EGL layer implementation handling begin/end frame, presentation tests, and direct scanout import.
- **Important symbols/config:** `targetFor()` chooses `BufferTarget::Dumb` for cursor on non-atomic/VM paths; `importScanoutBuffer()` has many safety gates; env `KWIN_DRM_NO_DIRECT_SCANOUT`.
- **Dependencies:** `EglGbmLayerSurface`, `DrmOutput` state (shadow buffer, transforms, tradeoff), GPU import.
- **Integration role:** Bridge between compositor damage/render and scanout-ready framebuffer selection.
- **Risks:** Direct-scanout eligibility is strict; many early exits can reduce performance but avoid correctness/driver bugs.

### `sources/desktop/kwin/src/backends/drm/drm_egl_layer.h`
- **Purpose:** Declares EGL DRM pipeline layer class wrapping `EglGbmLayerSurface`.
- **Important symbols/config:** Overrides `doBeginFrame`, `doEndFrame`, `preparePresentationTest`, `currentBuffer`, `releaseBuffers`, private `importScanoutBuffer`.
- **Dependencies:** Inherits `DrmPipelineLayer`; depends on `drm_egl_layer_surface.h`.
- **Integration role:** Concrete layer type created by EGL backend for real DRM planes.
- **Risks:** Scanout buffer and rendered surface buffer dual-path increases state complexity.

### `sources/desktop/kwin/src/backends/drm/drm_egl_layer_surface.cpp`
- **Purpose:** Core EGL/GBM swapchain manager for DRM layers, including multi-GPU import/copy, shadow-buffer color transforms, damage tracking, and sync fences.
- **Important symbols/config:**  
  - Env: `KWIN_USE_BUFFER_AGE`, `KWIN_DRM_FORCE_GL_FINISH_MGPU_COPY`, `KWIN_DRM_FORCE_GL_FINISH_PRESENT`, `KWIN_DRM_NO_DCC_WORKAROUND`.  
  - `Surface` with `gbmSwapchain`, optional `shadowSwapchain`, `importSwapchain` (GPU copy), `importDumbSwapchain` (CPU copy).  
  - Import modes: `None`, `GpuCopy`, `DumbBuffer`.
- **Dependencies:** EGL/GL classes (`EglSwapchain`, `EGLNativeFence`, shaders), `DrmGpu::importBuffer`, `MultiGpuSwapchain`, `QPainterSwapchain`, color profile/shader stack.
- **Integration role:** Produces the actual framebuffer objects handed to DRM commit code; central for format/modifier negotiation and color-path fallback.
- **Risks:** High complexity around synchronization, damage journals, and cross-GPU paths; fallback heuristics mitigate known driver issues but are brittle.

### `sources/desktop/kwin/src/backends/drm/drm_egl_layer_surface.h`
- **Purpose:** Declares `EglGbmLayerSurface` API/state model.
- **Important symbols/config:** `BufferTarget`, nested `Surface` struct (swapchains, color-management state, damage journals, timing query), import helpers.
- **Dependencies:** Output-layer/color types, DRM plane/GPU, GL texture/swapchain abstractions.
- **Integration role:** Reusable rendering surface engine used by `EglGbmLayer`.
- **Risks:** Large internal state surface; correctness depends on consistent recreation/reset paths.

### `sources/desktop/kwin/src/backends/drm/drm_gpu.cpp`
- **Purpose:** Main DRM device controller: resource discovery (planes/crtcs/connectors), output hotplug handling, CRTC assignment testing, modeset orchestration, fb import/cache, leasing, and render-device selection.
- **Important symbols/config:**  
  - Env: `KWIN_DRM_USE_MODIFIERS`, `KWIN_DRM_USE_COLOR_PIPELINE`, `KWIN_DRM_NO_AMS`, `KWIN_DRM_PENDING_CONFIG_TIMEOUT`.  
  - Key flows: `initDrmResources()`, `updateOutputs()`, `testPendingConfiguration()`, `assignOutputLayers()`, `maybeModeset()/doModeset()`, `importBuffer()`.
- **Dependencies:** libdrm capabilities/events, `DrmPipeline`, `DrmOutput`, `GpuManager`, `RenderDevice`, commit thread/event handler.
- **Integration role:** Orchestrator between kernel DRM state and KWin output/pipeline/render layers.
- **Risks:** Many driver-specific branches and fallback modes; recursive CRTC assignment + repeated atomic tests may be costly under unstable hardware states.

### `sources/desktop/kwin/src/backends/drm/drm_gpu.h`
- **Purpose:** Declares `DrmGpu` and `DrmLease` public/private control surface.
- **Important symbols/config:** Capability getters, output management APIs, buffer import, modeset queueing, signals (`outputAdded/Removed`, `renderDeviceChanged`), internal maps for planes/crtcs/pipelines.
- **Dependencies:** Core DRM types, `DrmPipeline`, Qt eventing.
- **Integration role:** Primary backend object used by platform, outputs, and render backends.
- **Risks:** Broad responsibility and internal mutable state make this a key regression hotspot.

### `sources/desktop/kwin/src/backends/drm/drm_layer.cpp`
- **Purpose:** Generic DRM output-layer plumbing and plane-to-layer policy.
- **Important symbols/config:** `planeToLayerType()`, zpos derivation (`determineZpos*`), legacy format defaults (`XRGB8888`, cursor `ARGB8888+LINEAR`), low-bandwidth format selection.
- **Dependencies:** `DrmPlane`, `DrmPipeline`, `DrmOutput`, output-layer base API.
- **Integration role:** Common behavior for EGL and QPainter layer subclasses.
- **Risks:** Static policy choices (layer type/zpos/legacy formats) can limit hardware-specific optimization.

### `sources/desktop/kwin/src/backends/drm/drm_layer.h`
- **Purpose:** Declares `DrmOutputLayer` and abstract `DrmPipelineLayer`.
- **Important symbols/config:** Required override `currentBuffer()`, format support/recommended sizes interfaces, plane pointer ownership model.
- **Dependencies:** `OutputLayer`, `DrmPlane`, color pipeline types.
- **Integration role:** Contract that all DRM-presentable layer implementations follow.
- **Risks:** Abstract API is minimal; feature expansion tends to push complexity into concrete subclasses.

### `sources/desktop/kwin/src/backends/drm/drm_logging.cpp`
- **Purpose:** Defines DRM logging category.
- **Important symbols/config:** `Q_LOGGING_CATEGORY(KWIN_DRM, "kwin_wayland_drm", QtWarningMsg)`.
- **Dependencies:** Qt logging.
- **Integration role:** Shared diagnostics channel across DRM backend.
- **Risks:** Default warning threshold can hide debug-only insights unless category is enabled.

### `sources/desktop/kwin/src/backends/drm/drm_logging.h`
- **Purpose:** Declares DRM logging category symbol.
- **Important symbols/config:** `Q_DECLARE_LOGGING_CATEGORY(KWIN_DRM)`.
- **Dependencies:** Qt debug/logging headers.
- **Integration role:** Included nearly everywhere in DRM backend.
- **Risks:** None significant.

### `sources/desktop/kwin/src/backends/drm/drm_object.cpp`
- **Purpose:** Base DRM object implementation for property querying and metadata.
- **Important symbols/config:** `DrmObject::queryProperties(...)`; `DrmPropertyList::addProperty/takeProperty`; `typeName()` mapping.
- **Dependencies:** libdrm object/property APIs, logging.
- **Integration role:** Foundation for connectors/crtcs/planes property refresh cycles.
- **Risks:** Property-query failure paths degrade backend capabilities; warnings are emitted but recovery depends on callers.

### `sources/desktop/kwin/src/backends/drm/drm_object.h`
- **Purpose:** Declares abstract `DrmObject` and `DrmPropertyList`.
- **Important symbols/config:** pure virtual `disable()` and `updateProperties()`, static query helper.
- **Dependencies:** DRM property types and unique-pointer helpers.
- **Integration role:** Common interface enabling generic “unused object disable” during modesets.
- **Risks:** Requires derived classes to implement robust disable semantics or stale KMS state can persist.

### `sources/desktop/kwin/src/backends/drm/drm_output.cpp`
- **Purpose:** Physical output state machine: capability computation, mode/state queuing/apply, present/test logic, brightness/color management, KMS color offloading decisions.
- **Important symbols/config:**  
  - Env: `KWIN_DRM_DISABLE_TRIPLE_BUFFERING`, `KWIN_DRM_ALLOW_INTEL_COLORSPACE`, `KWIN_DRM_ALLOW_NVIDIA_COLORSPACE`, `KWIN_DRM_PREFER_COLOR_DEPTH`.  
  - Key flows: `queueChanges/applyQueuedChanges`, `testPresentation/present`, `tryKmsColorOffloading`, `createColorDescription`, `needsShadowBuffer`.
- **Dependencies:** `DrmPipeline`, `DrmConnector/EDID`, color pipeline/profile classes, render loop, brightness device.
- **Integration role:** Converts user/system output policy into concrete pipeline state and color path (direct KMS vs shadow buffer).
- **Risks:** Dense policy matrix (HDR/WCG/ICC/brightness/VRR/tearing) with many fallbacks; subtle regressions likely around color correctness/perf tradeoffs.

### `sources/desktop/kwin/src/backends/drm/drm_output.h`
- **Purpose:** Declares `DrmOutput` public interface and internal helpers.
- **Important symbols/config:** lease APIs, async present, queued change workflow, color/wire helpers, `m_nextState`.
- **Dependencies:** `DrmAbstractOutput`, pipeline/connector/lease abstractions.
- **Integration role:** Primary backend output object for real connectors.
- **Risks:** Stateful transitions (`m_state` vs `m_nextState`) require careful ordering across callers.

### `sources/desktop/kwin/src/backends/drm/drm_pipeline.cpp`
- **Purpose:** Atomic DRM pipeline commit engine and shared pipeline state operations.
- **Important symbols/config:** `commitPipelines*`, `prepareAtomic*`, `present()`, `testPresent()`, `prepareAtomicModeset()`; env `KWIN_DRM_FORCE_SCALING_MODE`; ABM mapping table.
- **Dependencies:** `DrmAtomicCommit`, connector/crtc/plane properties, commit thread, color pipeline matching.
- **Integration role:** Converts pending per-output layer/state into testable/committable DRM atomic requests.
- **Risks:** Atomic correctness depends on full property coverage and ordering; test-vs-commit semantics and modeset flags are subtle.

### `sources/desktop/kwin/src/backends/drm/drm_pipeline.h`
- **Purpose:** Declares `DrmPipeline` API/state for present/test/modeset in atomic and legacy paths.
- **Important symbols/config:** `Error` and `CommitMode` enums; pending vs next `State`; setters/getters for mode/range/presentation/color/HDR/WCG/BPC/layers.
- **Dependencies:** Connector/plane/blob/color types, commit thread.
- **Integration role:** Central per-output transaction model used by GPU/output code.
- **Risks:** Shared mutable `State` object is large; partial updates can produce hard-to-debug invalid-argument failures.

### `sources/desktop/kwin/src/backends/drm/drm_pipeline_legacy.cpp`
- **Purpose:** Legacy KMS implementation (`drmModeSetCrtc`, pageflip, cursor ioctl, gamma table).
- **Important symbols/config:** `presentLegacy`, `legacyModeset`, `applyPendingChangesLegacy`, `setLegacyGamma`, `setCursorLegacy`.
- **Dependencies:** libdrm legacy APIs, `DrmLegacyCommit`, layer buffer access.
- **Integration role:** Fallback path when atomic modesetting is unavailable/disabled.
- **Risks:** Feature limitations (no complex plane color transforms), strict geometry assumptions, manual handle conversion for cursor path.

### `sources/desktop/kwin/src/backends/drm/drm_plane.cpp`
- **Purpose:** Plane object implementation: property refresh, format/modifier discovery, size hints, color pipeline object enumeration, and plane property setters.
- **Important symbols/config:** `inFormats`/`IN_FORMATS_ASYNC`, `rotation`, `colorPipeline`, `zpos`; low-bandwidth format derivation; fallback formats if driver reports none.
- **Dependencies:** libdrm plane/resource APIs, `DrmColorOp`, `DrmAtomicCommit`.
- **Integration role:** Capability source for layer format selection, transforms, async tearing support, and per-plane color pipeline use.
- **Risks:** Driver metadata quality varies; fallback assumptions (implicit/linear modifiers) can affect compatibility/performance.

### `sources/desktop/kwin/src/backends/drm/drm_plane.h`
- **Purpose:** Declares DRM plane abstraction, properties, and transformation/color enums.
- **Important symbols/config:** `TypeIndex`, `Transformation` flags, `supportsTransformation`, `formats/lowBandwidthFormats/tearingFormats`, `colorPipelines`.
- **Dependencies:** `DrmObject`, DRM format map types, color-op classes.
- **Integration role:** Interface consumed by pipeline/layer code for per-plane commit preparation.
- **Risks:** Exposes many raw properties; misuse can bypass validation expected in pipeline code.

### `sources/desktop/kwin/src/backends/drm/drm_pointer.h`
- **Purpose:** RAII deleter specializations for libdrm structs.
- **Important symbols/config:** `DrmDeleter<T>` specializations + `DrmUniquePtr<T>` alias.
- **Dependencies:** libdrm/free functions.
- **Integration role:** Memory-safety layer used throughout DRM backend.
- **Risks:** Missing specialization for a new libdrm type would reintroduce manual free risks.

### `sources/desktop/kwin/src/backends/drm/drm_property.cpp`
- **Purpose:** Runtime DRM property wrapper behavior (update from kernel, legacy set, enum mapping, range checks, immutable blob handling).
- **Important symbols/config:** `update(DrmPropertyList&)`, `setPropertyLegacy`, enum/bitmask translation maps, `possibleEnumValues`.
- **Dependencies:** `DrmObject`, libdrm property APIs, logging.
- **Integration role:** Core translation layer between human-readable property names/enums and raw kernel values.
- **Risks:** Incorrect enum map assumptions can silently misconfigure commits; legacy set path reports errors but caller must handle failure.

### `sources/desktop/kwin/src/backends/drm/drm_property.h`
- **Purpose:** Declares `DrmProperty` and typed `DrmEnumProperty<Enum>`.
- **Important symbols/config:** enum conversion helpers (`hasEnum`, `valueForEnum`, `enumForValue`), range metadata, immutable blob access.
- **Dependencies:** DRM headers, Qt containers.
- **Integration role:** Typed property API used by all DRM object classes.
- **Risks:** Bitmask translation logic is compact but nontrivial; edge-case enum values need careful review.

### `sources/desktop/kwin/src/backends/drm/drm_qpainter_backend.cpp`
- **Purpose:** Software/QPainter DRM backend setup and layer factory.
- **Important symbols/config:** Constructor sets render backend and immediately creates layers; destructor releases buffers and detaches.
- **Dependencies:** `QPainterBackend`, `DrmBackend`, `DrmQPainterLayer`, virtual output layer.
- **Integration role:** Non-GL rendering path for DRM outputs.
- **Risks:** Immediate layer creation at backend construction time assumes output/resource readiness.

### `sources/desktop/kwin/src/backends/drm/drm_qpainter_backend.h`
- **Purpose:** Declares QPainter DRM render backend interface.
- **Important symbols/config:** Implements `DrmRenderBackend` factories and `compatibleOutputLayers`.
- **Dependencies:** `drm_render_backend.h`, QPainter backend API.
- **Integration role:** Backend polymorphic counterpart to EGL backend.
- **Risks:** Same raw backend pointer ownership assumption as EGL backend.

### `sources/desktop/kwin/src/backends/drm/drm_qpainter_layer.cpp`
- **Purpose:** QPainter layer implementations for real DRM planes and virtual outputs.
- **Important symbols/config:** Swapchain fit/recreate logic, `DamageJournal`, CPU render-time query, framebuffer import via `DrmGpu::importBuffer`.
- **Dependencies:** `QPainterSwapchain`, `DrmPipeline`, graphics buffer views.
- **Integration role:** Software-rendered frame production for scanout/presentation tests.
- **Risks:** CPU path performance bottlenecks; import failures produce runtime warnings and present failure.

### `sources/desktop/kwin/src/backends/drm/drm_qpainter_layer.h`
- **Purpose:** Declares `DrmQPainterLayer` and `DrmVirtualQPainterLayer`.
- **Important symbols/config:** Required frame lifecycle overrides and state (`m_swapchain`, `m_currentFramebuffer`, damage journal, render timing).
- **Dependencies:** `DrmPipelineLayer`, render backend timing types, `QImage`.
- **Integration role:** Concrete layer types instantiated by QPainter backend.
- **Risks:** Virtual layer scanout device is `nullptr` (intentional), so feature assumptions must account for non-DRM scanout.

### `sources/desktop/kwin/src/backends/drm/drm_render_backend.h`
- **Purpose:** Minimal abstract factory interface for DRM render backends.
- **Important symbols/config:** `createDrmPlaneLayer(...)` and `createLayer(DrmVirtualOutput*)`.
- **Dependencies:** DRM plane/gpu/output layer forward declarations.
- **Integration role:** Decouples DRM core from EGL vs QPainter rendering implementations.
- **Risks:** Narrow interface pushes backend-specific policy outside this contract.

### `sources/desktop/kwin/src/backends/drm/drm_virtual_egl_layer.cpp`
- **Purpose:** EGL layer for virtual DRM outputs using GBM swapchain and software vsync timing.
- **Important symbols/config:** swapchain reuse with old/new damage journals, direct scanout gate via `KWIN_DRM_NO_DIRECT_SCANOUT`, format/modifier selection from dmabuf tranches.
- **Dependencies:** `EglGbmBackend`, `EglSwapchain`, `EGLNativeFence`, virtual output state.
- **Integration role:** Rendering target for virtual monitors under EGL backend.
- **Risks:** Format/modifier compatibility depends on tranche ordering; direct scanout criteria strict and easy to miss.

### `sources/desktop/kwin/src/backends/drm/drm_virtual_egl_layer.h`
- **Purpose:** Declares virtual EGL output layer class.
- **Important symbols/config:** swapchain/damage/query state, `importScanoutBuffer` override, supported format export.
- **Dependencies:** `DrmOutputLayer`, EGL swapchain types.
- **Integration role:** Virtual output counterpart to physical `EglGbmLayer`.
- **Risks:** Tracks multiple swapchain generations; stale state risk if release/recreate ordering changes.

### `sources/desktop/kwin/src/backends/drm/drm_virtual_output.cpp`
- **Purpose:** Virtual output implementation with software vblank and configurable modes.
- **Important symbols/config:** `SoftwareVsyncMonitor`, `applyChanges()` mode/custom-mode merge, `recreateSurface()` calls backend factory.
- **Dependencies:** `DrmBackend`, render backend/layer abstractions, output configuration model.
- **Integration role:** Enables headless/virtual display endpoints within DRM backend architecture.
- **Risks:** Presentation is timer-driven (`testPresentation` always true), so it doesn’t validate hardware-like constraints.

### `sources/desktop/kwin/src/backends/drm/drm_virtual_output.h`
- **Purpose:** Declares virtual output API and state.
- **Important symbols/config:** `primaryLayer()`, `applyChanges`, stored frame for vsync completion callback.
- **Dependencies:** `DrmAbstractOutput`, `SoftwareVsyncMonitor`, `DrmOutputLayer`.
- **Integration role:** Backend output type for non-physical connectors.
- **Risks:** Simpler model than physical outputs; behavior divergence can hide issues until real hardware testing.

### `sources/desktop/kwin/src/backends/drm/overview.md`
- **Purpose:** High-level orientation document for DRM/KMS and GBM concepts relevant to this backend.
- **Important symbols/config:** Explains connectors/crtcs/planes/framebuffers, legacy vs atomic commit flags, modifier semantics, and common pitfalls.
- **Dependencies:** External references (kernel docs, drmdb, Mesa GBM source).
- **Integration role:** Conceptual map that matches code structure (`DrmGpu`, `DrmPipeline`, planes/layers, swapchains).
- **Risks:** Informational only; may lag behind implementation details or latest kernel/userspace behavior.
- **Study notes:** Read this first, then map terms to `drm_gpu.cpp` resource discovery and `drm_pipeline*.cpp` commit paths.


# Research: sources/desktop/kwin/src/backends/drm/drm colorops diagram.svg

Source group: `group-011240-ee006eede1f1`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/desktop/kwin/src/backends/drm/CMakeLists.txt`
- **Purpose:** Registers the DRM backend implementation units into `kwin` and links DRM-specific external libs.
- **Important symbols/config:** `target_sources(kwin PRIVATE ...)` includes core backend, pipeline, commit, connector/CRTC/plane, EGL/QPainter, color-op, and virtual output files. `target_link_libraries(... gbm::gbm PkgConfig::Libxcvt)`.
- **Dependencies:** GBM (`gbm::gbm`) for buffer management; `libxcvt` for modeline generation.
- **Integration role:** Build-level composition root for the DRM backend.
- **Risks/study notes:** Source list is long and manual; missing a new `.cpp` here silently drops features at link time.

### FILE: `sources/desktop/kwin/src/backends/drm/drm color operations.md`
- **Purpose:** Design note for mapping KWin `ColorPipeline` to kernel DRM `COLOR_PIPELINE`.
- **Important symbols/config:** Describes operation types (1D LUT/curve, matrix, multiplier, 3D LUT), recursive assignment strategy, and scaling+inverse-scaling insertion.
- **Dependencies:** Relies conceptually on `core/colorpipeline` semantics and hardware block capabilities.
- **Integration role:** Spec for `drm_colorop.cpp` matching/programming logic.
- **Risks/study notes:** Heuristic matching and inserted transforms are correctness-critical; watch for color-space/range drift and hardware-specific bypass constraints.

### FILE: `sources/desktop/kwin/src/backends/drm/drm colorops diagram.svg`
- **Purpose:** Visual companion to the color-op design doc (KWin pipeline vs AMD hardware pipeline mapping).
- **Important symbols/config:** Encodes example ops, inserted scaling/inverse scaling, and bypass blocks; marked “edit only with draw.io”.
- **Dependencies:** Documentation artifact; not runtime code.
- **Integration role:** Aids reasoning/debugging of recursive assignment behavior.
- **Risks/study notes:** Large generated SVG can be noisy in diffs; preserve draw.io workflow to avoid accidental corruption.

### FILE: `sources/desktop/kwin/src/backends/drm/drm_abstract_output.cpp`
- **Purpose:** Minimal base implementation for DRM outputs.
- **Important symbols/config:** `DrmAbstractOutput` constructs `RenderLoop`; `renderLoop()` returns owned loop.
- **Dependencies:** `core/renderbackend`, `drm_backend`, `drm_gpu`, `drm_layer`.
- **Integration role:** Shared output base used by concrete DRM outputs/virtual outputs.
- **Risks/study notes:** Thin wrapper; lifecycle correctness mostly depends on subclasses and `RenderLoop` consumers.

### FILE: `sources/desktop/kwin/src/backends/drm/drm_abstract_output.h`
- **Purpose:** Declares abstract DRM output type extending `BackendOutput`.
- **Important symbols/config:** `Q_OBJECT`, `renderLoop() override`, `friend class DrmGpu`, `std::unique_ptr<RenderLoop> m_renderLoop`.
- **Dependencies:** `core/backendoutput.h`.
- **Integration role:** Common contract for output handling in `DrmBackend`/`DrmGpu`.
- **Risks/study notes:** `friend` indicates tight coupling with `DrmGpu`; useful spot to inspect for ownership assumptions.

### FILE: `sources/desktop/kwin/src/backends/drm/drm_backend.cpp`
- **Purpose:** Main DRM output backend: GPU discovery, hotplug handling, output enumeration, backend creation, output config application.
- **Important symbols/config:** `KWIN_DRM_DEVICES`; `splitPathList` supports escaped delimiters; udev add/remove/change handling; primary GPU sorting heuristic; virtual output add/remove; `applyOutputChanges`.
- **Dependencies:** Session, udev monitor, libinput backend, EGL/QPainter backends, DRM GPU/output/pipeline stack, Qt eventing.
- **Integration role:** Central orchestrator between session/device events and per-GPU/per-output logic.
- **Risks/study notes:** Hotplug/session resume paths can delete GPUs during updates; primary GPU removal exits process; config apply depends on per-GPU test and rollback sequencing.

### FILE: `sources/desktop/kwin/src/backends/drm/drm_backend.h`
- **Purpose:** Interface/state for `DrmBackend`.
- **Important symbols/config:** Output backend overrides, GPU management APIs (`primaryGpu`, `findGpu`, `updateOutputs`), signals `gpuAdded/gpuRemoved`, vectors/lists for GPUs and outputs.
- **Dependencies:** `core/outputbackend.h`, Qt containers/signals, DRM classes.
- **Integration role:** Public control surface consumed by compositor core and DRM subcomponents.
- **Risks/study notes:** Stores raw pointers for outputs/virtual outputs and non-owning render backend pointer; ownership boundaries must stay clear.

### FILE: `sources/desktop/kwin/src/backends/drm/drm_blob.cpp`
- **Purpose:** RAII wrapper for DRM property blobs.
- **Important symbols/config:** `DrmBlob::create()` via `drmModeCreatePropertyBlob`; destructor destroys blob if nonzero id.
- **Dependencies:** `DrmGpu` FD + libdrm blob APIs.
- **Integration role:** Shared payload mechanism for LUTs, matrices, mode blobs.
- **Risks/study notes:** Blob lifetime is FD/GPU-bound; misuse after GPU teardown would be dangerous if ownership contracts break.

### FILE: `sources/desktop/kwin/src/backends/drm/drm_blob.h`
- **Purpose:** Declaration of blob RAII object.
- **Important symbols/config:** `blobId()`, static `create`, immutable `m_blobId`.
- **Dependencies:** forward-declared `DrmGpu`, `<memory>`.
- **Integration role:** Passed through commit/property programming layers.
- **Risks/study notes:** Uses raw `DrmGpu*` internally; assumes GPU outlives blob.

### FILE: `sources/desktop/kwin/src/backends/drm/drm_buffer.cpp`
- **Purpose:** Framebuffer object/lifetime and readiness synchronization handling.
- **Important symbols/config:** `KWIN_DRM_DISABLE_BUFFER_READABILITY_CHECKS`; `DrmFramebufferData` closes/removes FB id; `DrmFramebuffer` tracks `GraphicsBufferRef`, sync file export via `DMA_BUF_IOCTL_EXPORT_SYNC_FILE`, readability checks, optional `SYNC_IOC_SET_DEADLINE`.
- **Dependencies:** `GraphicsBuffer`, `DrmGpu`, dma-buf/sync_file ioctls, libdrm FB APIs.
- **Integration role:** Bridges rendered dmabufs and DRM pageflip safety.
- **Risks/study notes:** VM workaround may hide true readiness issues; ioctl feature availability differs by kernel/driver.

### FILE: `sources/desktop/kwin/src/backends/drm/drm_buffer.h`
- **Purpose:** Buffer/framebuffer classes used by commits and planes.
- **Important symbols/config:** `DrmFramebufferData` RAII for FB id; `DrmFramebuffer` exposes `isReadable`, `syncFd`, deadline API, and releasable buffer ref.
- **Dependencies:** `core/graphicsbuffer.h`, `utils/filedescriptor.h`.
- **Integration role:** Core memory/sync unit in atomic and legacy commit paths.
- **Risks/study notes:** `buffer()` may be `nullptr`; callers must tolerate released buffers.

### FILE: `sources/desktop/kwin/src/backends/drm/drm_colorop.cpp`
- **Purpose:** Implements color-pipeline matching and hardware programming for DRM color ops.
- **Important symbols/config:** Recursive `findColorPipelineAssignments`; scaling backpropagation; caching (`m_cachedPipeline`, fail cache); env `KWIN_DRM_DISABLE_AMD_GAMMA_WORKAROUND`; concrete ops (1D LUT16/32, 3x4/legacy matrix, 3D LUT, multiplier, named 1D curve, unknown op); `DrmColorOp` property discovery/build of linked op chain.
- **Dependencies:** `core/colorpipeline`, `DrmAtomicCommit`, `DrmBlob`, `DrmProperty`, DRM colorop object properties.
- **Integration role:** Converts abstract color transforms into atomic DRM property blobs/values.
- **Risks/study notes:** High algorithmic complexity and many heuristics (priority, scaling insertion, color-space constraints); correctness/perf bugs likely surface as subtle color artifacts or failed commits.

### FILE: `sources/desktop/kwin/src/backends/drm/drm_colorop.h`
- **Purpose:** Declares color-op abstraction, concrete hardware op types, and DRM color-op object wrapper.
- **Important symbols/config:** `Feature` flags (`Bypass`, `MultipleOps`), `Priority`, `Scaling` contract, op subclasses, enum mappings (`Named1DLutType`, interpolation enums), `DrmColorOp::Type`.
- **Dependencies:** `core/colorpipeline.h`, `drm_object.h`, Qt/DRM types.
- **Integration role:** Type system for color matching/programming implemented in `.cpp`.
- **Risks/study notes:** Optional bypass semantics require strict invariants (non-bypass ops must never be bypassed at runtime).

### FILE: `sources/desktop/kwin/src/backends/drm/drm_commit.cpp`
- **Purpose:** Implements atomic and legacy commit objects, submission packing, and pageflip completion handling.
- **Important symbols/config:** `DrmAtomicCommit::addProperty/addBlob/addBuffer`; test vs commit flags; atomic ioctl packing (`DRM_IOCTL_MODE_ATOMIC`); merge semantics; readiness/deadline/VRR helpers; `DrmLegacyCommit` modeset/pageflip path.
- **Dependencies:** DRM objects/properties/planes/connectors/CRTC, `OutputFrame`, Qt main-thread assumptions.
- **Integration role:** Low-level commit representation used by pipelines and commit thread.
- **Risks/study notes:** Merge ordering affects correctness; some `IN_FENCE_FD` paths intentionally disabled for specific drivers/tearing modes.

### FILE: `sources/desktop/kwin/src/backends/drm/drm_commit.h`
- **Purpose:** Declares commit hierarchy (`DrmCommit`, `DrmAtomicCommit`, `DrmLegacyCommit`).
- **Important symbols/config:** commit/test APIs, merge/readiness APIs, per-plane buffer/frame maps, property map structure.
- **Dependencies:** render loop types, DRM property wrappers, STL/Qt containers.
- **Integration role:** Shared commit contract consumed by `DrmCommitThread`, pipelines, and event handling.
- **Risks/study notes:** Copyable `DrmAtomicCommit` plus shared_ptr payloads are convenient but can complicate lifetime/debugging.

### FILE: `sources/desktop/kwin/src/backends/drm/drm_commit_thread.cpp`
- **Purpose:** Dedicated scheduling thread for atomic commit timing, batching, reordering, and timeout detection.
- **Important symbols/config:** Real-time thread, condition-variable loop, pageflip timeout probe (`handlePing`), commit optimization/merge/reorder logic, dynamic safety-margin adaptation, env `KWIN_DRM_OVERRIDE_SAFETY_MARGIN`.
- **Dependencies:** `DrmAtomicCommit`, `DrmGpu` event dispatch, realtime helper, Qt thread primitives.
- **Integration role:** Timing-critical mediator between commit production and kernel submission.
- **Risks/study notes:** Concurrency-heavy and heuristic; subtle races/order changes can cause visual glitches, starvation, or hard-to-reproduce failures.

### FILE: `sources/desktop/kwin/src/backends/drm/drm_commit_thread.h`
- **Purpose:** Declares commit thread API/state.
- **Important symbols/config:** `addCommit`, `setPendingCommit`, `setModeInfo`, `pageFlipped`, `safetyMargin`; mutex/CV-protected queues and timing fields.
- **Dependencies:** Qt `QObject/QThread`, STL sync primitives.
- **Integration role:** Public scheduler interface for GPU/pipeline code.
- **Risks/study notes:** Mixed ownership (`unique_ptr<DrmCommit>` plus vectors) and cross-thread signaling require strict lock discipline.

### FILE: `sources/desktop/kwin/src/backends/drm/drm_connector.cpp`
- **Purpose:** Connector object/property management, EDID/mode handling, and generated mode support.
- **Important symbols/config:** Refresh-rate calculation; connector property updates (`CRTC_ID`, `EDID`, VRR, scaling, colorspace, HDR metadata, ABM, etc.); EDID parsing; MST path normalization; common mode generation via `libxcvt`; enum conversions (content type, orientation, RGB range).
- **Dependencies:** libdrm connector APIs, `libxcvt`, `Edid`, `DrmBlob`, `DrmAtomicCommit`.
- **Integration role:** Source of display capabilities/settings for output and pipeline configuration.
- **Risks/study notes:** Property availability differs by driver; generated-mode bandwidth checks are heuristic; malformed path/EDID handling can affect persistence/identification.

### FILE: `sources/desktop/kwin/src/backends/drm/drm_connector.h`
- **Purpose:** Declares `DrmConnector` and `DrmConnectorMode` with connector property model and helper conversions.
- **Important symbols/config:** Rich enum sets for underscan/broadcast/link/content/orientation/scaling/colorspace/ABM; mode blob caching; public DRM property members.
- **Dependencies:** backend output types, DRM object wrappers, EDID utils.
- **Integration role:** Typed connector capability/config interface used by higher DRM backend layers.
- **Risks/study notes:** Exposes many mutable property wrappers publicly; callers must respect driver constraints and atomic/legacy differences.


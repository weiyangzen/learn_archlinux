# Research: sources/desktop/kwin/src/core/gbmgraphicsbufferallocator.cpp

Source group: `group-011247-e8b7b1909eb2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/desktop/kwin/src/core/backendoutput.cpp`
- **Purpose:** Implements `BackendOutput` state access/update behavior and `AutoBrightnessCurve` sampling/adjustment logic.
- **Key symbols/config:** `AutoBrightnessCurve::sample/adjust`, `BackendOutput::applyChanges`, `BackendOutput::setState`, static `s_brokenDdcCi` quirk table.
- **Dependencies/integration:** Uses `OutputConfiguration` change sets, `IccProfile::load`, Qt signals for fine-grained property change propagation, EDID matching for DDC/CI quirks.
- **Risks/study notes:** `setState()` emits `scaleSettingChanged()` twice (duplicate signal). `unsetBrightnessDevice()` constructs a fresh `State` then `setState(next)`, which appears to drop existing state and may violate `Q_ASSERT(!state.modes.isEmpty())`. Several virtual hooks are stubs (`presentAsync`, auto-rotate/brightness availability setters).

## FILE: `sources/desktop/kwin/src/core/backendoutput.h`
- **Purpose:** Declares core physical-output abstraction (`BackendOutput`) and automatic brightness curve type.
- **Key symbols/config:** Large enum surface (`Capability`, `RgbRange`, `EdrPolicy`, etc.), `Information` vs `State` split, extensive Qt signals for per-field changes.
- **Dependencies/integration:** Sits between backend-specific outputs and higher-level compositor logic (`LogicalOutput`, configuration application, rendering layers).
- **Risks/study notes:** Manual `ref()/unref()` lifetime management plus mutable wide `State` object increases coupling and state-consistency burden.

## FILE: `sources/desktop/kwin/src/core/brightnessdevice.h`
- **Purpose:** Interface for hardware/software brightness control devices.
- **Key symbols/config:** `setBrightness`, `observedBrightness`, `usesDdcCi`, `brightnessSteps`, EDID prefix matcher.
- **Dependencies/integration:** Referenced by `BackendOutput::State` and output configuration paths.
- **Risks/study notes:** Pure interface leaves policy (smoothing, limits, sync) to implementers.

## FILE: `sources/desktop/kwin/src/core/colorlut3d.cpp`
- **Purpose:** Implements a 3D LUT wrapper over a `ColorTransformation`.
- **Key symbols/config:** LUT dimensions (`m_xSize/m_ySize/m_zSize`), `sample(rgb)` and normalized-grid `sample(x,y,z)`.
- **Dependencies/integration:** Delegates all math to `ColorTransformation`; used by `ColorPipeline` as 3D stage variant.
- **Risks/study notes:** No bounds checks in index-based sampling; dimension values of 1 would cause divide-by-zero.

## FILE: `sources/desktop/kwin/src/core/colorlut3d.h`
- **Purpose:** Declares lightweight LUT object for color pipeline stages.
- **Key symbols/config:** Owns `std::unique_ptr<ColorTransformation>`, immutable sizes.
- **Dependencies/integration:** Included by `colorpipeline`.
- **Risks/study notes:** API implies mutating sample but transformation ownership is const after construction.

## FILE: `sources/desktop/kwin/src/core/colorpipeline.cpp`
- **Purpose:** Implements composable color-processing pipeline creation, optimization, and evaluation.
- **Key symbols/config:** `ColorPipeline::create`, `add*` methods (matrix/multiplier/TF/clamp/tonemap/LUT), `ColorOp::applyOperation`, env flag `KWIN_DISABLE_TONEMAPPING`.
- **Dependencies/integration:** Uses `ColorDescription`, `TransferFunction`, `Colorimetry`, optional `ColorTransformation`/`ColorLUT3D` ops; central for HDR/SDR conversion flow.
- **Risks/study notes:** Heavy optimization/folding logic can subtly alter numeric behavior; range tracking is heuristic; tone-mapping gated by intent and epsilon (`eta`).

## FILE: `sources/desktop/kwin/src/core/colorpipeline.h`
- **Purpose:** Declares color operation types and pipeline container.
- **Key symbols/config:** `ColorspaceType`, `ValueRange`, operation wrappers (`ColorMatrix`, `ColorTonemapper`, etc.), `ColorOp::Operation` variant, `s_maxResolution`.
- **Dependencies/integration:** Core type contract shared across ICC parsing, render setup, and output layer color paths.
- **Risks/study notes:** Public mutable `ops` and range fields ease composition but reduce invariants.

## FILE: `sources/desktop/kwin/src/core/colorpipelinestage.cpp`
- **Purpose:** RAII wrapper for LCMS `cmsStage`.
- **Key symbols/config:** destructor frees stage; `dup()` clones via `cmsStageDup`.
- **Dependencies/integration:** Used by `ColorTransformation` and ICC parsing.
- **Risks/study notes:** Duplicate failures only logged; caller must handle null.

## FILE: `sources/desktop/kwin/src/core/colorpipelinestage.h`
- **Purpose:** Declares ownership wrapper for LCMS pipeline stages.
- **Key symbols/config:** `cmsStage *const m_stage`, `dup()`, `stage()`.
- **Dependencies/integration:** LCMS interop boundary.
- **Risks/study notes:** Raw pointer semantics, but destructor centralizes cleanup.

## FILE: `sources/desktop/kwin/src/core/colorspace.cpp`
- **Purpose:** Implements colorimetry math, transfer functions, and `ColorDescription` conversions.
- **Key symbols/config:** `xy/xyY/XYZ` conversions, Bradford adaptation, canonical gamuts (`BT709`, `BT2020`, etc.), YUV conversion matrices, transfer functions (sRGB/PQ/BT1886/linear).
- **Dependencies/integration:** Feeds `ColorPipeline::create`, ICC profile interpretation, output color description state.
- **Risks/study notes:** Many floating-point paths and assumptions; intentionally “nonsense but safe” fallbacks for zero-sum XYZ/xy conversions.

## FILE: `sources/desktop/kwin/src/core/colorspace.h`
- **Purpose:** Declares core color-science data model for KWin.
- **Key symbols/config:** `RenderingIntent`, `Colorimetry`, `TransferFunction`, `ColorDescription`, `EncodingRange`, YUV coefficients.
- **Dependencies/integration:** Foundational API used by rendering and output-color management subsystems.
- **Risks/study notes:** Rich API surface; correctness depends on callers choosing intent/range/matrix combinations correctly.

## FILE: `sources/desktop/kwin/src/core/colortransformation.cpp`
- **Purpose:** Implements LCMS pipeline-backed transformation object.
- **Key symbols/config:** `cmsPipelineAlloc/InsertStage/Eval`, `append()` (stage duplication), `createScalingTransform()`.
- **Dependencies/integration:** Used directly in ICC/VCGT and LUT operations in color pipeline.
- **Risks/study notes:** Validity tracked via `m_valid`; failures are logged and object may remain partially usable if callers ignore `valid()`.

## FILE: `sources/desktop/kwin/src/core/colortransformation.h`
- **Purpose:** Declares reusable color transform wrapper over LCMS pipeline.
- **Key symbols/config:** integer and float transform APIs; static scaling factory.
- **Dependencies/integration:** Backend for 1D LUT and ICC-derived transforms.
- **Risks/study notes:** Ownership/lifetime of LCMS internals is hidden but non-copyable; append mutates existing pipeline.

## FILE: `sources/desktop/kwin/src/core/drm_formats.cpp`
- **Purpose:** Implements DRM format/modifier containers and static format metadata database.
- **Key symbols/config:** `ModifierList`, `FormatModifierMap`, `FormatInfo::s_knownFormats`, `s_drmConversions`, `drmFormatName`.
- **Dependencies/integration:** Used by scanout/render path for format filtering and API interop (OpenGL/Vulkan/DRM).
- **Risks/study notes:** Mapping completeness is critical; many formats have `VK_FORMAT_UNDEFINED` and rely on non-Vulkan paths.

## FILE: `sources/desktop/kwin/src/core/drm_formats.h`
- **Purpose:** Declares DRM format metadata and modifier map helpers.
- **Key symbols/config:** `FormatInfo` (bits/color/pixel, GL/VK formats), YUV plane conversion descriptions.
- **Dependencies/integration:** Shared by allocator, output layers, and rendering capability checks.
- **Risks/study notes:** Container choices (`QList/QHash`) favor Qt integration over strict set semantics.

## FILE: `sources/desktop/kwin/src/core/drmdevice.cpp`
- **Purpose:** Encapsulates opened DRM device node plus GBM device and driver capability flags.
- **Key symbols/config:** `open/openWithAuthentication`, `supportsSyncObjTimelines`, vendor booleans (`isNvidia/isAmdgpu/...`).
- **Dependencies/integration:** Owns `GbmGraphicsBufferAllocator`; used by render-device and GPU management.
- **Risks/study notes:** Authentication failures only logged; device still may proceed. `drmGetDevice2` result not explicitly error-checked.

## FILE: `sources/desktop/kwin/src/core/drmdevice.h`
- **Purpose:** Public API for DRM device wrapper.
- **Key symbols/config:** device identity (`deviceId`, `equals`), node info (`path`, `driverName`, `busType`), allocator access.
- **Dependencies/integration:** Core primitive for render-device selection and compatibility mapping.
- **Risks/study notes:** Exposes raw `drmDevice*`; callers must treat lifetime as tied to `DrmDevice`.

## FILE: `sources/desktop/kwin/src/core/gbmgraphicsbufferallocator.cpp`
- **Purpose:** Allocates graphics buffers via GBM (dma-buf) or DRM dumb buffers, with mapping support.
- **Key symbols/config:** `allocateDmaBuf`, `allocateDumb`, `GbmGraphicsBuffer`, `DumbGraphicsBuffer`, dmabuf attribute extraction.
- **Dependencies/integration:** Uses GBM, libdrm ioctls, and `GraphicsBuffer` abstraction.
- **Risks/study notes:** Multi-plane handling depends on GBM feature macros; software path is fixed 32bpp dumb buffer; CPU mapping always PROT_READ|WRITE in dumb path.

## FILE: `sources/desktop/kwin/src/core/gbmgraphicsbufferallocator.h`
- **Purpose:** Declares GBM-backed `GraphicsBufferAllocator` implementation.
- **Key symbols/config:** stores `gbm_device*` + `dev_t`.
- **Dependencies/integration:** Constructed by `DrmDevice`.
- **Risks/study notes:** Thin wrapper; correctness mostly in `.cpp`.

## FILE: `sources/desktop/kwin/src/core/gpumanager.cpp`
- **Purpose:** Tracks render devices via udev and builds compatibility map between DRM nodes and render nodes; supports Linux `udmabuf` creation.
- **Key symbols/config:** singleton `s_self`, `scanForRenderDevices`, `updateCompatibilityMap`, `createUdmabuf`, udev socket notifier.
- **Dependencies/integration:** Integrates `Udev`, `RenderDevice`, `DrmDevice`, libdrm enumeration, Linux `udmabuf` ioctl.
- **Risks/study notes:** Signal `renderDeviceRemoved(device.get())` emits pointer whose owning `unique_ptr` is destroyed after scope; receivers must not retain it. No explicit threading synchronization shown.

## FILE: `sources/desktop/kwin/src/core/gpumanager.h`
- **Purpose:** Declares GPU/render-device manager and device change signals.
- **Key symbols/config:** compatibility lookup by `dev_t`, udev-driven auto-refresh, `createUdmabuf`.
- **Dependencies/integration:** Central hardware discovery service for compositor paths.
- **Risks/study notes:** Lifetime assumptions around singleton and signal consumers are important.

## FILE: `sources/desktop/kwin/src/core/graphicsbuffer.cpp`
- **Purpose:** Implements base graphics-buffer lifetime, reference tracking, and release-point handling.
- **Key symbols/config:** `ref/unref/drop`, signals `referenced/released`, static `alphaChannelFromDrmFormat`.
- **Dependencies/integration:** Base for GBM/dumb/shm/single-pixel buffer types; sync release points integrated.
- **Risks/study notes:** Destructor asserts `m_dropped`; misuse can crash in debug. Ref/unref enforce main-thread affinity via `QCoreApplication` thread checks.

## FILE: `sources/desktop/kwin/src/core/graphicsbuffer.h`
- **Purpose:** Declares generic graphics-buffer abstractions and metadata structures.
- **Key symbols/config:** `DmaBufAttributes`, `ShmAttributes`, `GraphicsBuffer::Map`, `GraphicsBufferRef` RAII holder.
- **Dependencies/integration:** Consumed across compositor scanout/render import/export flows.
- **Risks/study notes:** Refcount is not atomic; API implies single-thread ownership discipline.

## FILE: `sources/desktop/kwin/src/core/graphicsbufferallocator.cpp`
- **Purpose:** Minimal base allocator ctor/dtor implementation.
- **Key symbols/config:** none beyond virtual base lifecycle.
- **Dependencies/integration:** Parent for GBM allocator and any future allocators.
- **Risks/study notes:** No behavior here; extension point only.

## FILE: `sources/desktop/kwin/src/core/graphicsbufferallocator.h`
- **Purpose:** Declares abstract graphics-buffer allocation API and option struct.
- **Key symbols/config:** `GraphicsBufferOptions` (`size`, DRM `format`, `modifiers`, `software` flag).
- **Dependencies/integration:** Called by rendering/backend code to request compatible buffers.
- **Risks/study notes:** Caller must supply sane format/modifier combos; no validation at interface level.

## FILE: `sources/desktop/kwin/src/core/graphicsbufferview.cpp`
- **Purpose:** Maps a `GraphicsBuffer` into a `QImage` view for CPU-side access/debug/manipulation.
- **Key symbols/config:** DRM-to-`QImage::Format` mapping helper, constructor map logic by buffer type, RAII unmap in destructor.
- **Dependencies/integration:** Uses `GraphicsBuffer` map/unmap and `FormatInfo::drmFormatName` for diagnostics.
- **Risks/study notes:** Only supports single-plane dmabuf; unsupported formats become null images. `XRGB` handled as RGB32 with caller-responsibility note.

## FILE: `sources/desktop/kwin/src/core/graphicsbufferview.h`
- **Purpose:** Declares lightweight RAII buffer-to-image view.
- **Key symbols/config:** `isNull`, mutable/const `image()` accessors.
- **Dependencies/integration:** Helper utility for code needing `QImage` semantics.
- **Risks/study notes:** Lifetime tied to underlying buffer map contract.

## FILE: `sources/desktop/kwin/src/core/iccprofile.cpp`
- **Purpose:** Loads/parses ICC display profiles into KWin-native structures and pipeline pieces.
- **Key symbols/config:** `IccProfile::load`, BToA parsing (`parseBToATag`), MHC2 parser, inverse TRC reconstruction (`inverseToneCurve`), connection space constant.
- **Dependencies/integration:** Heavy LCMS usage; emits `ColorPipeline`, `ColorTransformation`, `ColorLUT3D`, luminance metadata for output color management.
- **Risks/study notes:** Complex binary parsing with many offset/size validations; broad profile variance handled via fallbacks; non-standard MHC2 behavior materially changes profile semantics.

## FILE: `sources/desktop/kwin/src/core/iccprofile.h`
- **Purpose:** Declares ICC profile object model exposed to compositor color stack.
- **Key symbols/config:** BToA tag access by rendering intent, inverse EOTF, VCGT, MHC2 matrix, luminance/black-point metadata.
- **Dependencies/integration:** Consumed by output state/configuration and pipeline generation.
- **Risks/study notes:** `inverseTransferFunction()` explicitly approximate; callers should not assume exact round-trip.

## FILE: `sources/desktop/kwin/src/core/inputbackend.cpp`
- **Purpose:** Implements minimal input-backend base config plumbing.
- **Key symbols/config:** `config()/setConfig()`.
- **Dependencies/integration:** Base class for backend-specific input stacks.
- **Risks/study notes:** No lifecycle logic here; all behavior delegated.

## FILE: `sources/desktop/kwin/src/core/inputbackend.h`
- **Purpose:** Declares abstract input-backend interface and device add/remove signaling.
- **Key symbols/config:** virtual `initialize()` and `updateScreens()` default no-ops.
- **Dependencies/integration:** Connector between platform backends and input system.
- **Risks/study notes:** Derived classes must emit `deviceAdded/Removed` consistently.

## FILE: `sources/desktop/kwin/src/core/inputdevice.cpp`
- **Purpose:** Default stub implementations for `InputDevice` and tablet-tool base ctor.
- **Key symbols/config:** default returns (`0`, empty strings/lists, `false`).
- **Dependencies/integration:** Baseline fallback when subclass does not override optional queries.
- **Risks/study notes:** Silent defaults can mask incomplete subclass implementations.

## FILE: `sources/desktop/kwin/src/core/inputdevice.h`
- **Purpose:** Declares rich input-device abstraction and event signal surface.
- **Key symbols/config:** enums for pointer/keyboard/switch states; tablet tool capabilities; large Qt signal set for all input event types.
- **Dependencies/integration:** Core contract for input event routing to compositor/wayland.
- **Risks/study notes:** API is broad; ABI/event compatibility and correct timestamp/device wiring are critical.

## FILE: `sources/desktop/kwin/src/core/output.cpp`
- **Purpose:** Implements output modeline/transform math and `LogicalOutput` wrapper over `BackendOutput`.
- **Key symbols/config:** `OutputTransform::map/combine/toMatrix`, `OutputModeline::custom` via `libxcvt`, `LogicalOutput::setData`.
- **Dependencies/integration:** Bridges physical backend outputs to logical workspace coordinates and QML-facing properties.
- **Risks/study notes:** `combine()` relies on enum bit layout; changing enum values would break math. Manual `ref/unref` lifecycle used again.

## FILE: `sources/desktop/kwin/src/core/output.h`
- **Purpose:** Declares output-facing primitives (`OutputTransform`, `OutputMode`, `LogicalOutput`).
- **Key symbols/config:** transform kinds, modeline flags, custom mode definitions, logical geometry/scale/metadata APIs.
- **Dependencies/integration:** Core types used across compositor, effects, and configuration subsystems.
- **Risks/study notes:** Multiple coordinate spaces (logical/device/transformed) require careful caller discipline.

## FILE: `sources/desktop/kwin/src/core/outputbackend.cpp`
- **Purpose:** Implements default base behavior for output backends.
- **Key symbols/config:** default null backend factories, `applyOutputChanges` ordering (enable first, disable second), support-info string.
- **Dependencies/integration:** Parent class for DRM/virtual/etc. backend implementations.
- **Risks/study notes:** `removeVirtualOutput()` asserts null pointer in base (guard against accidental use). Base `applyOutputChanges()` only handles generic subset.

## FILE: `sources/desktop/kwin/src/core/outputbackend.h`
- **Purpose:** Declares output-backend interface for initialization, compositor backend creation, output enumeration, and change application.
- **Key symbols/config:** `supportedCompositors`, `outputs`, virtual output create/remove, EGL global share context handling, output add/remove signals.
- **Dependencies/integration:** Top-level platform abstraction joining session/input/render/output layers.
- **Risks/study notes:** Derived backend must provide coherent behavior across multiple factory and lifecycle methods.

## FILE: `sources/desktop/kwin/src/core/outputconfiguration.cpp`
- **Purpose:** Implements storage/access of per-output pending change sets.
- **Key symbols/config:** `changeSet()` allocates lazily; `constChangeSet()` retrieves existing pointer.
- **Dependencies/integration:** Used by `BackendOutput::applyChanges` and `OutputBackend::applyOutputChanges`.
- **Risks/study notes:** `constChangeSet()` returns null shared_ptr when unset; callers must guard (most do).

## FILE: `sources/desktop/kwin/src/core/outputconfiguration.h`
- **Purpose:** Declares mutable output configuration payload (`OutputChangeSet`) and container (`OutputConfiguration`).
- **Key symbols/config:** extensive `std::optional<>` fields for output properties, `Source` enum (`User` vs `System`).
- **Dependencies/integration:** Central change-transport object between policy/config code and backend outputs.
- **Risks/study notes:** Nested optionals (e.g., optional optional brightness overrides) are expressive but easy to misuse.

## FILE: `sources/desktop/kwin/src/core/outputlayer.cpp`
- **Purpose:** Implements base output-layer behavior for repaint scheduling, scanout prep, color pipeline attachment, and format ranking.
- **Key symbols/config:** repaint tracking (`m_repaints`, `scheduleRepaint`), `beginFrame/endFrame` delegation, `setColor`, `filterAndSortFormats`.
- **Dependencies/integration:** Interacts with `RenderLoop`, `BackendOutput`, scene items, format metadata, and color pipeline.
- **Risks/study notes:** Many virtual defaults return conservative fallbacks (`false`/empty), so backend layers must override for performance/features; format sort heuristics encode policy tradeoffs (accuracy vs efficiency).


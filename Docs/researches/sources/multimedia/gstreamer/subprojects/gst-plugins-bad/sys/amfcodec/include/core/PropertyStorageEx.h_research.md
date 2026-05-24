# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/core/PropertyStorageEx.h

Source group: `group-024523-d1ac9c8b8948`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/core/AudioBuffer.h`
- **Purpose:** Defines AMF audio sample container interface (`AMFAudioBuffer`) and audio-specific metadata.
- **Important symbols/config:** `AMF_AUDIO_FORMAT` (packed + planar types), `AMF_AUDIO_CHANNEL_LAYOUT` bitmask, `GetDefaultChannelLayout(int)`, `AMFAudioBufferObserver`.
- **Dependencies:** Builds on `AMFData` (`Data.h`) and AMF interface/pointer machinery.
- **Integration role:** Used where AMF components need typed audio payloads with sample count/rate/layout and native handle access.
- **Risks:** Default channel-layout helper only covers 1/2/4/6/8 channels explicitly; fallback is stereo. Observer lifetime/thread-safety expectations are implicit.
- **Study notes:** C and C++ APIs are parallel; C API disambiguates observer methods with `AddObserver_AudioBuffer`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/core/Buffer.h`
- **Purpose:** Generic raw buffer abstraction (`AMFBuffer`) over AMF memory backends.
- **Important symbols/config:** `AMF_BUFFER_USAGE_BITS` maps usage flags to D3D11/D3D12/Vulkan concepts; `SetSize/GetSize/GetNative`; `AMFBufferObserver`.
- **Dependencies:** Extends `AMFData`.
- **Integration role:** Core primitive for compute and component IO where payload is not a structured image/audio surface.
- **Risks:** Usage-flag semantics are backend-dependent; comments indicate approximate mapping, not strict equivalence across APIs.
- **Study notes:** Separate observer namespace (`AddObserver_Buffer`) in C vtable avoids name collision with `AMFPropertyStorage` observer hooks.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/core/Compute.h`
- **Purpose:** Declares compute execution model (kernels, queues, sync points, buffer/plane copy/fill/convert operations).
- **Important symbols/config:** `AMFComputeKernel`, `AMFComputeSyncPoint`, `AMFCompute`, `AMFPrograms`; `AMF_ARGUMENT_ACCESS_TYPE`; `AMF_CHANNEL_ORDER/TYPE`; `AMF_STRUCTURED_BUFFER_FORMAT`.
- **Dependencies:** `Buffer.h`, `Surface.h`, `AMFInterface` hierarchy.
- **Integration role:** Bridge between AMF media resources and GPU compute pipelines (OpenCL/interop-style workflows).
- **Risks:** C-side `AMFComputeKernelVtbl` is notably minimal (only base interface methods shown), so C consumers may rely on C++ or other headers/runtime wrappers.
- **Study notes:** `RegisterKernelSource/Binary` API suggests global program registry keyed by `AMF_KERNEL_ID`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/core/ComputeFactory.h`
- **Purpose:** Enumerates compute-capable devices and creates `AMFCompute` instances.
- **Important symbols/config:** `AMFComputeDevice`, `AMFComputeFactory`; device property keys like `AMF_DEVICE_NAME`, `AMF_DRIVER_VERSION_NAME`, audio convolution capability keys.
- **Dependencies:** `Compute.h`; `AMFPropertyStorage` for device capabilities.
- **Integration role:** Advanced device selection path (especially OpenCL/multi-device scenarios) before initializing context/compute.
- **Risks:** Capability properties are string-keyed and weakly typed at call site; caller must validate expected variant types.
- **Study notes:** `CreateComputeEx` accepts external command queue handle for tighter integration with host pipeline.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/core/Context.h`
- **Purpose:** Central AMF resource/context manager across graphics/compute backends.
- **Important symbols/config:** `AMFContext`, `AMFContext1`, `AMFContext2`; init/lock/unlock for DX9/11/12, OpenCL, OpenGL, XV, Gralloc, Vulkan; alloc/wrap APIs for buffer/surface/audio.
- **Dependencies:** Pulls in nearly all core resource headers (`Buffer`, `Surface`, `AudioBuffer`, `Compute`, `ComputeFactory`).
- **Integration role:** Main object created by factory; owns memory interop setup and resource creation used by AMF components.
- **Risks:** Very large API surface with backend-specific preconditions; misuse of lock/unlock pairing can deadlock or leak synchronization state.
- **Study notes:** RAII locker helper classes are embedded for C++ safety. C API section appears to reuse `AMFContext1` IID for `AMFContext2` declaration, which is a compatibility risk for pure-C interface querying.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/core/CurrentTime.h`
- **Purpose:** Defines pluggable time source interface (`AMFCurrentTime`) for synchronized component timing.
- **Important symbols/config:** `Get()` (relative PTS), `Reset()`.
- **Dependencies:** `Platform.h`, `Interface.h`.
- **Integration role:** Can be attached as a property/provider to components needing shared clock behavior.
- **Risks:** Contract is behavioral (first `Get()==0`) but implementation is external; callers should not assume monotonicity beyond interface contract.
- **Study notes:** Uses `amf_pts` (100ns unit) from platform types.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/core/D3D12AMF.h`
- **Purpose:** D3D12-specific interop metadata keys/GUIDs for resource state and synchronization.
- **Important symbols/config:** `AMFDX12_NUMBER_OF_DESCRYPTOR_HEAPS`, GUIDs for resource state/fence/value/decode marker.
- **Dependencies:** `Platform.h`; only active on `_WIN32` or `__linux && AMF_WSL`.
- **Integration role:** Used via `SetPrivateData()` on native D3D12 objects for AMF interop state tracking.
- **Risks:** Relies on out-of-band private-data conventions; if not set/maintained correctly, synchronization/state restoration can break.
- **Study notes:** Header includes deprecated fence-sharing GUIDs for older D3D11 interop paths.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/core/Data.h`
- **Purpose:** Base media-data abstraction for all AMF payload objects.
- **Important symbols/config:** `AMF_DATA_TYPE`, `AMF_MEMORY_TYPE`, `AMF_DX_VERSION`, `AMF_MEMORY_CPU_ACCESS_BITS`; `AMFData` interface (`Duplicate/Convert/Interop`, PTS/duration).
- **Dependencies:** `PropertyStorage.h`.
- **Integration role:** Unifies memory-type handling and timestamp semantics across buffers/surfaces/audio.
- **Risks:** `Convert` may perform costly host-memory copies; `Interop` may fail when direct backend interop is unavailable.
- **Study notes:** Includes deprecated compute memory aliases (`AMF_MEMORY_COMPUTE_FOR_DX9/DX11` mapped conceptually to OpenCL).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/core/Debug.h`
- **Purpose:** Runtime debug-control singleton interface.
- **Important symbols/config:** `EnablePerformanceMonitor`, `AssertsEnable`, and corresponding query methods.
- **Dependencies:** `Platform.h`, `Result.h`.
- **Integration role:** Obtained from factory to toggle framework-level diagnostics/assert behavior.
- **Risks:** Global toggles can affect all components in-process; should be configured early and consistently.
- **Study notes:** Non-`AMFInterface` singleton-style API (no acquire/release declared here).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/core/Dump.h`
- **Purpose:** Controls file dumping of input/output streams for diagnostics.
- **Important symbols/config:** `AMFDump` (`SetDumpBasePath`, enable input/output dump, per-session folder mode, query full dump file names).
- **Dependencies:** `Platform.h`, `Result.h`, `Interface.h`.
- **Integration role:** Optional debug artifact generation during encode/decode/process pipelines.
- **Risks:** Can generate large disk output; path/session settings need hygiene in long-running services.
- **Study notes:** Interface-level control is explicit and split for input vs output streams.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/core/Factory.h`
- **Purpose:** Main AMF runtime entrypoint definitions (factory interface + dynamic entrypoint names + library names).
- **Important symbols/config:** `AMFFactory` methods (`CreateContext`, `CreateComponent`, `GetDebug`, `GetTrace`, `GetPrograms`), `AMFInit`/`AMFQueryVersion`, platform DLL/SO names.
- **Dependencies:** Core runtime headers (`Context`, `Trace`, `Debug`, `Compute`) plus component base interface.
- **Integration role:** First API touched by host app/plugin to bootstrap AMF and create components.
- **Risks:** Dynamic loading depends on correct library name per platform/arch; mismatch leads to startup failure.
- **Study notes:** Distinguishes full runtime and “lite” runtime names (`amfrtlt*`).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/core/Interface.h`
- **Purpose:** COM-like interface foundation and C++ smart-pointer template.
- **Important symbols/config:** `AMF_DECLARE_IID`, `AMFInterface` (`Acquire/Release/QueryInterface`), `AMFInterfacePtr_T`.
- **Dependencies:** `Result.h` (and transitively `Platform.h`).
- **Integration role:** ABI contract and lifetime management layer for all AMF interfaces.
- **Risks:** `operator&` on smart pointer releases prior reference intentionally; misuse can drop objects unexpectedly.
- **Study notes:** Cross-interface pointer conversions use `QueryInterface` with interface IID, mirroring COM patterns.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/core/Plane.h`
- **Purpose:** Describes one image plane within a surface.
- **Important symbols/config:** `AMF_PLANE_TYPE`; `AMFPlane` geometry/pitch/pixel-size/native accessors.
- **Dependencies:** `Interface.h`.
- **Integration role:** Used by `AMFSurface` and compute copy/fill/convert routines.
- **Risks:** Plane pointers are interface objects; callers must respect owning surface lifetime and tiling/pitch constraints.
- **Study notes:** Distinguishes logical plane roles (`Y`, `UV`, `U`, `V`, packed).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/core/Platform.h`
- **Purpose:** Core portability layer: calling conventions, visibility, primitive types, utility structs/macros, allocators, GUID struct.
- **Important symbols/config:** `AMF_CORE_LINK`, `AMF_STD_CALL`, `amf_*` typedefs, time units (`AMF_SECOND`), geometry structs (`AMFRect/Size/Point`), `AMFGuid`, `amf_variant_alloc/free`.
- **Dependencies:** Standard C headers and platform APIs (`combaseapi.h` on Windows).
- **Integration role:** Lowest-level foundation consumed by nearly every AMF header.
- **Risks:** ABI-sensitive definitions (packing, calling convention, weak symbols) must remain consistent across compilation units.
- **Study notes:** Provides cross-platform path separator macros and C/C++ behavioral differences (`amf_bool`, operators).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/core/PropertyStorage.h`
- **Purpose:** Generic property bag interface with observers and typed helpers.
- **Important symbols/config:** `AMFPropertyStorage`, `AMFPropertyStorageObserver`, `Set/Get/Has/Clear/AddTo/CopyTo`, C helper macros, C++ template wrappers.
- **Dependencies:** `Variant.h` and interface base chain.
- **Integration role:** Shared configuration channel across contexts, data objects, devices, and components.
- **Risks:** Runtime type mismatch is possible due to variant-based API; observers can introduce re-entrancy concerns.
- **Study notes:** C++ overloads simplify typed access; C macros provide similar convenience patterns.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/core/PropertyStorageEx.h`
- **Purpose:** Adds property metadata/introspection/validation on top of `AMFPropertyStorage`.
- **Important symbols/config:** `AMFPropertyInfo`, `AMF_PROPERTY_ACCESS_TYPE`, `AMF_PROPERTY_CONTENT_ENUM`, `ValidateProperty`, property info enumeration.
- **Dependencies:** `PropertyStorage.h`.
- **Integration role:** Enables UI/tooling/runtime validation for configurable components.
- **Risks:** Metadata-driven constraints are advisory unless callers consistently validate before setting.
- **Study notes:** `AMF_PROPERTY_ACCESS_NON_PERSISTANT*` flags indicate transient config fields.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/core/Result.h`
- **Purpose:** Defines AMF-wide result/error codes.
- **Important symbols/config:** `AMF_RESULT` enum covering generic, device backend, and component workflow statuses (`AMF_INPUT_FULL`, `AMF_NEED_MORE_INPUT`, etc.).
- **Dependencies:** `Platform.h`.
- **Integration role:** Common status contract across all interfaces, logging, and error handling.
- **Risks:** Enum is sequential (not fixed numeric blocks), so external code should rely on symbols, not hardcoded integers.
- **Study notes:** Includes both terminal errors and non-error flow-control states.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/core/Surface.h`
- **Purpose:** Video/image surface abstraction with format, plane access, frame metadata, and copy/crop operations.
- **Important symbols/config:** `AMF_SURFACE_FORMAT`, `AMF_SURFACE_USAGE_BITS`, `AMF_FRAME_TYPE`, `AMF_SURFACE_ROTATION`, `AMFSurfaceObserver`, `AMFSurface`.
- **Dependencies:** `Data.h`, `Plane.h`; optional Windows `AMFFormatGUID`.
- **Integration role:** Primary media frame container for decode/encode/process pipelines and interop with GPU APIs.
- **Risks:** Format/usage flags vary by backend; plane lifetime note explicitly warns not to store planes independently.
- **Study notes:** Supports modern high bit-depth and packed formats (P010/P016/Y416/etc.) and decode-oriented usage flags.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/amfcodec/include/core/Trace.h`
- **Purpose:** Framework logging/tracing subsystem interfaces and constants.
- **Important symbols/config:** Trace levels (`ERROR..TRACE/TEST`), writer IDs (`Console`, `DebugOutput`, `File`), `AMFTraceWriter`, `AMFTrace` control/query APIs, name↔enum helpers for result/surface/memory/audio formats.
- **Dependencies:** `Platform.h`, `Result.h`, `Surface.h`, `AudioBuffer.h`.
- **Integration role:** Central diagnostics path accessible from factory; supports async flushing, per-writer/per-scope levels, custom writers.
- **Risks:** Variadic trace APIs require careful format/argument correctness; async tracing needs explicit flush in shutdown paths.
- **Study notes:** Also acts as runtime enum-to-string utility hub, useful for tooling and human-readable logs.


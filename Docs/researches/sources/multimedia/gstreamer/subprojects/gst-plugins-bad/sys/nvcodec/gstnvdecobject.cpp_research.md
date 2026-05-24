# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/nvcodec/gstnvdecobject.cpp

Source group: `group-024583-fbaa5caaa0cd`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/nvcodec/gstnvdec.c`
- **Purpose:** Legacy/abstract NVDEC `GstVideoDecoder` base implementation (C) that owns CUVID parser/decoder lifecycle, frame handling callbacks, caps negotiation, and memory-path selection (system/CUDA/GL).
- **Important symbols/config:**
  - Properties: `max-display-delay` (RW, default `-1`), `cuda-device-id` (RO).
  - Core vfuncs: `open/start/stop/close/set_format/handle_frame/negotiate/decide_allocation/flush/drain/finish`.
  - CUVID callbacks: `parser_sequence_callback`, `parser_decode_callback`, `parser_display_callback`.
  - Memory modes: `GST_NVDEC_MEM_TYPE_SYSTEM/GL/CUDA`; optional `HAVE_CUDA_GST_GL`.
- **Dependencies:** GStreamer video decoder base, Gst CUDA (`gstcuda`), NVDEC/CUVID API (`nvcuvid.h` via loader), codec parsers (`gsth264parser`, `gsth265parser`), optional GstGL interop.
- **Integration role:** Base class for codec/device-specific NVDEC elements; dynamically subclasses and registers decoder elements per codec/device via `gst_nvdec_subclass_register()` and `gst_nvdec_plugin_init()`.
- **Risks/edge cases:**
  - Complex context push/pop paths; failures can leave decode state degraded.
  - Frame-to-picture matching uses `frame->user_data` with picture index; mismatch paths synthesize output buffers and can hide ordering issues.
  - GL interop may fail for incompatible GL device/context, forcing runtime fallback to system memory.
  - Codec-data reconstruction for H.264/H.265 relies on NAL parsing heuristics; malformed streams can still negotiate but decode poorly.
- **Study notes:** Trace call chain `set_format -> CuvidCreateVideoParser -> handle_frame(CuvidParseVideoData) -> decode/display callbacks -> finish_frame`. Also compare with newer `gstnvdecoder.cpp` path for modern stateless integration.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/nvcodec/gstnvdec.h`
- **Purpose:** Public/internal type definitions for the C NVDEC base class.
- **Important symbols/config:**
  - `GstNvDec` state: CUDA/GL contexts, parser/decoder handles, negotiated `GstVideoInfo`, codec-data caches (`vps/sps/pps`), parser instances, mem type/state.
  - Enums: `GstNvDecState`, `GstNvDecMemType`.
  - Class fields: `codec_type`, `cuda_device_id`.
- **Dependencies:** GstVideoDecoder, Gst CUDA, NVCUVID, H.264/H.265 parser headers, optional GstGL.
- **Integration role:** Shared ABI contract for subclasses created in `gstnvdec.c`.
- **Risks/edge cases:** Macro `GST_IS_NVDEC_CLASS(obj)` appears to reference `klass` instead of `obj` (likely typo; potential compile/use hazard if invoked).
- **Study notes:** Keep this alongside `gstnvdec.c` to map lifecycle fields (`need_codec_data`, `last_ret`, `state`) to callback behavior.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/nvcodec/gstnvdecobject.cpp`
- **Purpose:** C++ decoder-object abstraction managing CUVID decoder handle plus reusable surface pool, mapping/unmapping, and zero-copy CUDA-memory export.
- **Important symbols/config:**
  - `GstNvDecObjectPrivate`: `surface_queue`, `output_map`, `free_output_map`, mutex/condvar.
  - `GstNvDecSurface` miniobject lifecycle with sequence-number safety across reconfigure.
  - APIs: `acquire_surface`, `decode`, `map_surface`, `export_surface`, `reconfigure`, `set_flushing`.
- **Dependencies:** Gst CUDA internals/private APIs, CUVID decoder APIs, C++ STL synchronization containers.
- **Integration role:** Backend engine consumed by `gstnvdecoder.cpp`; isolates synchronization and memory reuse from higher-level negotiation logic.
- **Risks/edge cases:**
  - Blocking waits depend on `flushing` notifications; caller must set flushing on teardown/reset.
  - Reconfigure sequence mismatch handling warns and discards stale surfaces; misuse can leak throughput.
  - Exported memory disposal hook performs CUVID unmap asynchronously relative to pipeline flow; ordering bugs here are high impact.
- **Study notes:** Focus on `export_surface` path and custom `dispose` behavior (`gst_nv_dec_output_release`) for true ownership semantics.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/nvcodec/gstnvdecobject.h`
- **Purpose:** Header API for `GstNvDecObject` and `GstNvDecSurface`.
- **Important symbols/config:** Declares construction/reconfigure/decode/map/export APIs and surface ref/unref helpers; surface carries `index`, `decode_frame_index`, `devptr`, `pitch`, `seq_num`.
- **Dependencies:** Gst core/video/cuda, CUVID loader.
- **Integration role:** Contract between codec parser/frontend (`gstnvdecoder`) and decoder surface manager.
- **Risks/edge cases:** API exposes low-level sequencing and mapping primitives; misuse (map without unmap, stale surface after reconfigure) can deadlock resource pool.
- **Study notes:** Read with `.cpp` to understand which calls are blocking and which require external context push/pop discipline.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/nvcodec/gstnvdecoder.cpp`
- **Purpose:** Modern NVDEC controller object (C++) handling configure/reconfigure, caps detection, context negotiation, output memory-type selection, and per-frame output copy/export.
- **Important symbols/config:**
  - Output types bitmask: `SYSTEM/GL/CUDA/D3D11/D3D12`.
  - `gst_nv_decoder_check_device_caps()` builds sink/src templates from `CuvidGetDecoderCaps`.
  - `gst_nv_decoder_configure()` prepares `CUVIDDECODECREATEINFO` and reconfigure strategy.
  - `gst_nv_decoder_output_picture()` does map/copy/export and finishes frame.
- **Dependencies:** Gst CUDA, GstVideoDecoder, `gstnvdecobject`, optional GstGL, Windows D3D11/D3D12 interop/converter paths.
- **Integration role:** Shared helper for codec-specific decoder elements; centralizes platform/output-memory policy and allocation negotiation.
- **Risks/edge cases:**
  - Runtime fallback (e.g., GL->system) can change output behavior mid-stream.
  - CUDA zero-copy export depends on output-surface pressure heuristics (`downstream_min_buffers`, `wait_on_pool_full`); wrong tuning affects latency/stalls.
  - Cross-API interop (GL/D3D11/D3D12) has strict device matching; mismatch silently downgrades.
- **Study notes:** Key flow is `configure -> negotiate -> decide_allocation -> new_picture/decode -> output_picture`; examine how `ulNumOutputSurfaces` is chosen for CUDA zero-copy.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/nvcodec/gstnvdecoder.h`
- **Purpose:** Public API for `GstNvDecoder` helper class.
- **Important symbols/config:** Class data (`codec_name`, caps templates, device identifiers, max dimensions) and operational APIs (`open/configure/decode/output/negotiate/decide_allocation`).
- **Dependencies:** Gst core/video/cuda, `gstcodecpicture`, `gstnvdecobject`.
- **Integration role:** Interface used by decoder element implementations to delegate NVDEC-specific mechanics.
- **Risks/edge cases:** Call-order sensitive API (`configure` before `negotiate`/decode; `new_picture` before `decode/output_picture`).
- **Study notes:** Use this header to map higher-level codec element code to helper responsibilities.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/nvcodec/gstnvenc.c`
- **Purpose:** Dynamic NVENC API loader and compatibility shim; exposes wrapper functions and runtime-derived struct/API version helpers.
- **Important symbols/config:**
  - Library names: `libnvidia-encode.so.1` / `nvEncodeAPI*.dll`.
  - Minimum supported API target: 10.0; tries descending version list.
  - Global runtime state: `gst_nvenc_api_version`, `gst_nvenc_supports_cuda_stream`, `nvenc_api` function table.
  - Helper getters return version constants used to initialize NVENC structs safely.
- **Dependencies:** GModule dynamic loading, NVENC SDK headers (`nvEncodeAPI.h`), optional GstGL include.
- **Integration role:** Foundation used by NVENC object/element code to remain ABI-compatible across driver/SDK combinations.
- **Risks/edge cases:**
  - Global mutable loader state assumes one-time init discipline.
  - Version-selection logic is delicate; wrong struct version causes hard NVENC failures.
  - `gst_nvenc_get_config_version()` uses a bitwise check on `gst_nvenc_api_version`; verify correctness when SDK versions change.
- **Study notes:** Start with `gst_nvenc_load_library()` and confirm all call sites use getter-based struct versions, not compile-time constants.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/nvcodec/gstnvenc.h`
- **Purpose:** Declares NVENC loader/version helper API used by encoder implementation.
- **Important symbols/config:** Getter functions for each NVENC struct version, capability query for CUDA stream support, and `gst_nvenc_load_library()`.
- **Dependencies:** Gst core/video/cuda and NVENC SDK header.
- **Integration role:** Stable boundary between plugin code and runtime-loaded NVENC function table.
- **Risks/edge cases:** If callers bypass these getters and use static SDK macros, cross-driver ABI mismatches can occur.
- **Study notes:** Treat this as required API surface for every NVENC struct initialization.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/nvcodec/gstnvencobject.cpp`
- **Purpose:** Core C++ NVENC session object managing tasks, input buffers/resources, encode submission, bitstream retrieval, and resource lifecycle.
- **Important symbols/config:**
  - Miniobjects: `GstNvEncBuffer`, `GstNvEncResource`, `GstNvEncTask`.
  - Queues/locks: `empty_task_queue`, `task_queue`, `pending_task_queue`, `buffer_queue`, plus `resource_queue` and `active_resource_queue`.
  - Session APIs: `InitSession`, `Encode`, `Drain`, `GetOutput`, `AcquireBuffer`, `AcquireResource*`, `AcquireTask`.
  - Token-based resource caching on memory objects (`gst_*_memory_set_token_data`).
- **Dependencies:** `gstnvenc.c` wrapper API, Gst CUDA memory APIs, optional D3D11 path, C++ threading/containers.
- **Integration role:** High-performance NVENC execution backend with pooling/reuse and async/sync output handling.
- **Risks/edge cases:**
  - Concurrency-heavy; correctness depends on queue/lock discipline and flush signaling.
  - Resource GC threshold is fixed (`64`), which may affect long-running workloads with varied memory churn.
  - Linux sync-mode workaround for lookahead (`pending_task_queue`) is subtle and latency-sensitive.
  - Custom map flag (`GST_MAP_NVENC`) may collide if another component reuses same extension bit.
- **Study notes:** Follow object lifecycle: `CreateInstance -> InitSession -> AcquireTask/Buffer|Resource -> Encode -> GetOutput -> lock/unlock bitstream -> task/buffer/resource dispose`.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/sys/nvcodec/gstnvencobject.h`
- **Purpose:** Declarations for NVENC miniobjects and `GstNvEncObject` C++ class API.
- **Important symbols/config:** Ref/unref helpers, task-resource-buffer helper APIs, `GstNvEncObject` methods for encode pipeline and resource management, internal state fields (queues, locks, tokens, stream/context/device, codec/format).
- **Dependencies:** Gst core/video/cuda, optional D3D11, NVENC headers, C++ STL.
- **Integration role:** Contract consumed by higher-level NVENC element code to drive frame ingestion and bitstream extraction.
- **Risks/edge cases:** Mixed ownership model (GstMiniObject refs + `shared_ptr`/`weak_ptr`) requires strict dispose behavior to avoid leaked or prematurely released NVENC resources.
- **Study notes:** Use header to identify thread-safe entry points versus internal methods; pair with `.cpp` for lifetime guarantees.


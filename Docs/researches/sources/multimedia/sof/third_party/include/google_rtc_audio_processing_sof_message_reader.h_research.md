# Research: sources/multimedia/sof/third_party/include/google_rtc_audio_processing_sof_message_reader.h

Source group: `group-026132-45d3f0c85f08`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/sof/third_party/include/DtsSofInterface.h`
- **Purpose**: Public C ABI for a DTS audio-processing module lifecycle in SOF: init, prepare buffers, process, configure, reset, free, and version query.
- **Important symbols/configuration**: `DtsSofInterfaceInst` (opaque handle), `DtsSofInterfaceBufferConfiguration`, buffer layout/format enums, `DtsSofInterfaceParameterId` (`..._SINGLE_CONFIGURATION`), custom allocator callbacks, export/noexcept macros (`DTS_SOF_INTERFACE_API`, `DTS_SOF_INTERFACE_NOEXCEPT`).
- **Dependencies**: Includes `DtsSofInterfaceResult.h`, `DtsSofInterfaceVersion.h`, `<stddef.h>`.
- **Integration role**: Adapter boundary between SOF module wrapper and vendor DTS implementation; caller provides memory hooks and receives input/output buffer pointers and sizes.
- **Risks**: Strict call ordering implied (`Init` → `Prepare` → `InitProcess`/`Process`); wrong format/layout/rate likely maps to specific error codes; allocator alignment handling is caller-sensitive; ABI/export behavior differs on Windows.
- **Study notes**: Map each function to expected state transitions and pair with result-code semantics from `DtsSofInterfaceResult.h`.

### `sources/multimedia/sof/third_party/include/DtsSofInterfaceResult.h`
- **Purpose**: Defines DTS interface return/status codes.
- **Important symbols/configuration**: `DtsSofInterfaceResult` enum with `SUCCESS` and negative error codes for memory, lifecycle, invalid params, invalid config/version, and internal module errors.
- **Dependencies**: None beyond C/C++ linkage guards.
- **Integration role**: Shared error contract for all DTS API functions.
- **Risks**: Numeric-domain collisions if mixed with unrelated error systems; some names imply very specific validation rules (layout/format/sample rate) that wrappers must preserve.
- **Study notes**: Build a translation table from these codes to SOF/logging error paths.

### `sources/multimedia/sof/third_party/include/DtsSofInterfaceVersion.h`
- **Purpose**: Version metadata contract for DTS interface/library.
- **Important symbols/configuration**: Product/version macros (`MAJOR=1`, `MINOR=1`, `PATCH=3`, `BUILD=0`, `EXTRA="RC2"`), `DtsSofInterfaceVersionInfo`.
- **Dependencies**: None beyond linkage guards.
- **Integration role**: Used by `dtsSofInterfaceGetVersion()` for compatibility checks and diagnostics.
- **Risks**: `EXTRA` is macro-only (not in struct), so callers relying only on `VersionInfo` may miss prerelease/build tags.
- **Study notes**: Verify runtime version checks compare both interface and SDK fields consistently.

### `sources/multimedia/sof/third_party/include/dax_inf.h`
- **Purpose**: Dolby DAX integration interface and state container (`sof_dax`) for SOF-side control + processing.
- **Important symbols/configuration**: Device/format/param enums (`DAX_PARAM_ID_*` values), media/buffer structs, large `sof_dax` context with SOF params, DAX state, control knobs (enable/profile/device/volume/ctc/cp), and buffer ownership fields.
- **Dependencies**: `<stddef.h>`, `<stdint.h>`, `<string.h>`.
- **Integration role**: Primary control/process API (`dax_init`, `dax_process`, `dax_set_param`, feature setters, memory queries, tuning blob search) for wrapping vendor DAX in SOF module flow.
- **Risks**: Lifetime hazards around `p_dax`, `blob_handler`, and buffer fields; process fallback-to-copy when disabled may hide misconfiguration; many params are integer IDs requiring exact payload shape/size; comments mark `update_flags` deprecated.
- **Study notes**: Trace which `DAX_PARAM_ID_*` are consumed by `dax_set_param` and by `dax_find_params`; validate buffer size/avail/free invariants during process loop.

### `sources/multimedia/sof/third_party/include/google_audio_post_processing.h`
- **Purpose**: Google post-processing library API for setup, processing, config transfer, and per-channel volume.
- **Important symbols/configuration**: Versioned constructor alias `GoogleAudioPostProcessingCreate -> ..._v1`, opaque state, circular buffer descriptor struct, setup/process/get-config/volume functions.
- **Dependencies**: `<stdint.h>`.
- **Integration role**: Vendor DSP stage callable from SOF wrapper, supporting embedded tuning and runtime configuration blobs.
- **Risks**: Circular-buffer pointer correctness (`base_addr/head_ptr/end_addr`) is caller-critical; config retrieval supports chunked reads via `msg_index`; data format assumptions (interleaved 32-bit int path noted) must match stream config.
- **Study notes**: Confirm expected frame size/channel constraints from implementation before wiring in multi-period pipelines.

### `sources/multimedia/sof/third_party/include/google_audio_post_processing_platform.h`
- **Purpose**: Platform hooks for Google post-processing allocation and logging.
- **Important symbols/configuration**: `GoogleAudioPostProcessingMalloc`, `...Free`, `...Log`.
- **Dependencies**: `<stddef.h>`.
- **Integration role**: Porting layer SOF/platform must provide for vendor library runtime services.
- **Risks**: Malloc/free pairing must match allocator domain; log callback signature is minimal (`line`, `code`), so context may be sparse.
- **Study notes**: Check where these hooks are linked/implemented to ensure deterministic memory behavior in DSP environment.

### `sources/multimedia/sof/third_party/include/google_ctc_audio_processing.h`
- **Purpose**: Google CTC processing API (create/free/process/reconfigure).
- **Important symbols/configuration**: Opaque state, default and config-based create, float-domain process (`src`/`dest`, frames/channels), runtime reconfigure.
- **Dependencies**: `<stdint.h>`.
- **Integration role**: Dedicated CTC stage likely used as optional enhancement block in playback/capture chains.
- **Risks**: `Process` returns `void` (no explicit status), so failure signaling may be indirect; caller must guarantee buffer sizes and channel/frame agreement.
- **Study notes**: Identify expected chunk size/sample-rate coupling when using `CreateWithConfig`.

### `sources/multimedia/sof/third_party/include/google_rtc_audio_processing.h`
- **Purpose**: Full Google RTC audio processing interface for capture/render/AEC-style workflows.
- **Important symbols/configuration**: Versioned constructor alias (`...Create_v1`), optional attached memory buffer APIs, create/create-with-config, stream format setters, setup params (`capture_headroom_linear`, `echo_path_delay_ms`), frame-size query, reconfigure, capture/render processing for float32 and int16.
- **Dependencies**: `<stdint.h>`.
- **Integration role**: Core bidirectional RTC processing block integrated with SOF for mic capture processing and render analysis.
- **Risks**: Complex format/state consistency requirements across capture/render sides; misuse of deinterleaved vs interleaved APIs can corrupt audio; attached external memory buffer lifetime is caller-owned and error-prone.
- **Study notes**: Document canonical call sequence and required periodicity using `GetFramesizeInMs()` before pipeline integration.

### `sources/multimedia/sof/third_party/include/google_rtc_audio_processing_platform.h`
- **Purpose**: Platform allocation hooks for Google RTC processing library.
- **Important symbols/configuration**: `GoogleRtcMalloc`, `GoogleRtcFree`.
- **Dependencies**: `<stddef.h>`.
- **Integration role**: Required portability boundary for allocator substitution in SOF runtime.
- **Risks**: Allocator mismatch/fragmentation risks in constrained DSP memory pools.
- **Study notes**: Verify all RTC library allocations route through these hooks when custom memory buffering is also used.

### `sources/multimedia/sof/third_party/include/google_rtc_audio_processing_sof_message_reader.h`
- **Purpose**: Parser API for SOF config messages targeting Google RTC processing.
- **Important symbols/configuration**: `GoogleRtcAudioProcessingParseSofConfigMessage(...)` outputs config blob pointer/size, channel overrides, delay/gain values, plus per-field “present” booleans.
- **Dependencies**: `<stdbool.h>`, `<stddef.h>`, `<stdint.h>`.
- **Integration role**: Bridge from generic SOF IPC/config payloads to typed RTC processing parameters.
- **Risks**: Parser overwrites all output fields regardless of message content; caller must respect `*_present` flags to avoid applying unset values; raw pointer outputs depend on message buffer lifetime.
- **Study notes**: Audit downstream code to ensure it gates updates on presence flags and copies config payload when needed.


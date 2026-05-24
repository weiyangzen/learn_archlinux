# Research: sources/multimedia/ffmpeg/libavutil/hdr_dynamic_vivid_metadata.c

Source group: `group-023584-6432644110e2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavutil/half2float.c`
- **Purpose:** Builds lookup tables used to convert IEEE-754 half-float (`uint16_t`) to float bit patterns when native fast `_Float16` path is unavailable.
- **Important symbols/config:** `HAVE_FAST_FLOAT16` gates table path; `convertmantissa()` normalizes subnormal mantissas; `ff_init_half2float_tables()` fills `mantissatable`, `exponenttable`, `offsettable`.
- **Dependencies:** `half2float.h` definitions and compile-time config.
- **Integration role:** One-time initializer for conversion tables consumed by inline `half2float()` in header.
- **Risks:** Assumes caller initializes tables before conversion; wrong init order would produce invalid conversion.
- **Study notes:** Magic constants encode exponent-bias transforms and sign/exponent layout of FP32.

### `sources/multimedia/ffmpeg/libavutil/half2float.h`
- **Purpose:** Public/internal API for half->float conversion abstraction.
- **Important symbols/config:** `Half2FloatTables`; `half2float()` inline; fast path uses `_Float16` + `av_float2int`, fallback uses table lookup.
- **Dependencies:** `intfloat.h` (`av_float2int`), `config.h`, stdint.
- **Integration role:** Shared utility for codecs/filters parsing half-float payloads.
- **Risks:** Fallback requires preinitialized tables; fast path depends on toolchain `_Float16` correctness.
- **Study notes:** Return type is FP32 bit-pattern (`uint32_t`), not `float`.

### `sources/multimedia/ffmpeg/libavutil/hash.c`
- **Purpose:** Generic hash API implementation wrapping multiple digest/checksum algorithms behind one context.
- **Important symbols/config:** `HASHES(ENTRY)` macro table, `AVHashContext`, `hashdesc[]`, `av_hash_alloc/init/update/final*`.
- **Dependencies:** MD5, Murmur3, RIPEMD, SHA/SHA512, CRC, Adler32 modules; `base64`, `avstring`, memory/error helpers.
- **Integration role:** Uniform runtime-selectable hashing used by tools/utilities and regression workflows.
- **Risks:** `av_hash_final_hex()` relies on caller-provided buffer size for full NUL-terminated output; repeated `final`/`update` after finalize is explicitly unsafe.
- **Study notes:** Compile-time static_assert protects `AV_HASH_MAX_SIZE` ABI macro from lagging new algorithms.

### `sources/multimedia/ffmpeg/libavutil/hash.h`
- **Purpose:** Public API contract and usage docs for generic hashing.
- **Important symbols/config:** `AV_HASH_MAX_SIZE`, algorithm enumeration via `av_hash_names()`, finalize variants (`bin/hex/b64`).
- **Dependencies:** stddef/stdint; implementation in `hash.c`.
- **Integration role:** Stable abstraction layer so callers avoid per-algorithm codepaths.
- **Risks:** Static buffers sized only by `AV_HASH_MAX_SIZE` can break with future larger digests unless recompiled.
- **Study notes:** Docs clarify truncation/padding semantics for `final_bin` and string truncation rules for `hex`/`b64`.

### `sources/multimedia/ffmpeg/libavutil/hdr_dynamic_metadata.c`
- **Purpose:** Parse/serialize dynamic HDR metadata for SMPTE 2094-40 (HDR10+) and SMPTE 2094-50 App 5 (T.35 payloads), plus side-data alloc helpers.
- **Important symbols/config:** `av_dynamic_hdr_plus_*`, `av_dynamic_hdr_smpte2094_app5_*`; fixed-point denominators; `GET_BITS_OR_FAIL` macro; strict bit-budget checks via `get_bits_left`.
- **Dependencies:** `get_bits`/`put_bits`, frame side-data APIs, `mem.h`, codec defs.
- **Integration role:** Converts wire-format metadata blobs to structured side data on `AVFrame`, and back for mux/bitstream insertion.
- **Risks:** Bit-level protocol code is fragile; one visible concern is `av_dynamic_hdr_plus_to_t35()` writes `color_saturation_mapping_flag` only inside `tone_mapping_flag` branch though parser expects it per-window unconditionally.
- **Study notes:** Defensive padding (`AV_INPUT_BUFFER_PADDING_SIZE`) prevents overread in bitreader.

### `sources/multimedia/ffmpeg/libavutil/hdr_dynamic_metadata.h`
- **Purpose:** Data model and API declarations for HDR10+ and SMPTE 2094-50 App5 metadata in FFmpeg side-data form.
- **Important symbols/config:** `AVDynamicHDRPlus`, `AVHDRPlusColorTransformParams`, `AVDynamicHDRSmpte2094App5`, `AV_HDR_PLUS_MAX_PAYLOAD_SIZE`.
- **Dependencies:** `frame.h`, `rational.h`.
- **Integration role:** Canonical in-memory schema shared by decoders, filters, encoders, and bitstream tools.
- **Risks:** Many fields are spec-ranged but plain integers/rationals; invalid values can be constructed unless validated by parser/serializer.
- **Study notes:** ABI note: struct size not part of public ABI; allocate via provided allocators.

### `sources/multimedia/ffmpeg/libavutil/hdr_dynamic_vivid_metadata.c`
- **Purpose:** Allocation and AVFrame side-data creation for HDR Vivid metadata struct.
- **Important symbols/config:** `av_dynamic_hdr_vivid_alloc`, `av_dynamic_hdr_vivid_create_side_data`.
- **Dependencies:** `mem.h`, frame side-data APIs.
- **Integration role:** Plumbing layer to attach structured HDR Vivid metadata to frames.
- **Risks:** No parsing/serialization here; correctness depends on external producers populating fields properly.
- **Study notes:** Mirrors allocation style of other metadata modules for consistency.

### `sources/multimedia/ffmpeg/libavutil/hdr_dynamic_vivid_metadata.h`
- **Purpose:** Defines CUVA 005.1:2021 HDR Vivid metadata structures and allocation APIs.
- **Important symbols/config:** `AVDynamicHDRVivid`, nested tone-mapping and 3-spline structs, extensive rational-scaled field semantics.
- **Dependencies:** `frame.h`, `rational.h`.
- **Integration role:** Schema container for HDR Vivid side data in processing pipeline.
- **Risks:** Large nested arrays and optional flags increase mismatch risk between producer/consumer interpretations.
- **Study notes:** Header is descriptive/spec-driven; no encode/decode functions in this unit.

### `sources/multimedia/ffmpeg/libavutil/hmac.c`
- **Purpose:** Generic HMAC implementation over MD5/SHA family backends.
- **Important symbols/config:** `AVHMAC` context with function pointers; per-algorithm init/update/final adapters; `MAX_HASHLEN`/`MAX_BLOCKLEN`.
- **Dependencies:** `md5`, `sha`, `sha512`, `mem`, error helpers.
- **Integration role:** Reusable keyed-digest utility for protocols/authentication features.
- **Risks:** Key material persists in context memory and is not explicitly wiped on free; potential sensitive-data residue.
- **Study notes:** Implements standard HMAC inner (`0x36`) and outer (`0x5c`) pad flow; `av_hmac_calc()` is one-shot convenience.

### `sources/multimedia/ffmpeg/libavutil/hmac.h`
- **Purpose:** Public HMAC API for allocation, incremental hashing, finalization, and one-shot calculation.
- **Important symbols/config:** `enum AVHMACType`, opaque `AVHMAC`.
- **Dependencies:** stdint.
- **Integration role:** Stable interface used by callers without depending on specific hash internals.
- **Risks:** Caller must size output buffer correctly (`av_hmac_final` returns error otherwise).
- **Study notes:** Explicitly supports SHA-384/512 and legacy MD5/SHA1.

### `sources/multimedia/ffmpeg/libavutil/hwcontext.c`
- **Purpose:** Core hardware context framework: device/frames context lifecycle, transfer, mapping, derivation, constraints.
- **Important symbols/config:** `hw_table[]` backend registry (compile-time `CONFIG_*`), `FFHWDeviceContext`, `FFHWFramesContext` interactions, `av_hwdevice_ctx_*`, `av_hwframe_*`.
- **Dependencies:** buffer/frame/pixfmt/image utilities; backend hooks from `hwcontext_internal.h`.
- **Integration role:** Central dispatcher connecting generic API to backend-specific implementations (CUDA, D3D, VAAPI, etc.).
- **Risks:** Complex ownership/refcount/map-unmap rules; misuse can cause leaks or invalid transfers. Derived context restrictions are enforced but easy for callers to misunderstand.
- **Study notes:** `av_hwframe_transfer_data()` supports HW↔SW and HW↔HW, trying source then destination backend for HW↔HW.

### `sources/multimedia/ffmpeg/libavutil/hwcontext.h`
- **Purpose:** Public API and types for hardware devices/frames abstraction.
- **Important symbols/config:** `AVHWDeviceContext`, `AVHWFramesContext`, device/frame creation/init/transfer/map APIs, mapping flags, constraints struct.
- **Dependencies:** frame/buffer/log/pixfmt.
- **Integration role:** Contract consumed by libavcodec/libavfilter/apps for hardware acceleration interop.
- **Risks:** Many fields must be set pre-init and then treated immutable; mis-sequencing init/use causes runtime errors.
- **Study notes:** Strong documentation on transfer format compatibility and map/unmap semantics.

### `sources/multimedia/ffmpeg/libavutil/hwcontext_amf.c`
- **Purpose:** AMD AMF backend for FFmpeg hardware context API, including surface pool, transfers, device creation/derivation, and HDR metadata helpers.
- **Important symbols/config:** format maps (`av_av_to_amf_format`), `AVAMFDeviceContext` lifecycle, AMF trace writer bridge, `ff_hwcontext_type_amf`.
- **Dependencies:** AMF SDK headers, FFmpeg frame metadata helpers, optional D3D11/D3D12/DXVA2 backends, dynamic loading (`dlopen/dlsym`).
- **Integration role:** Enables AMF-accelerated pipelines and conversion between FFmpeg frame metadata and AMF HDR structures.
- **Risks:** Runtime-driver/API variability; dynamic load failures; platform-conditional init paths. Notable possible bug: `av_amf_attach_hdr_metadata()` sets `min_luminance` from `maxMasteringLuminance`.
- **Study notes:** Uses dummy pool buffers plus attached `AMFSurface` handles to satisfy FFmpeg hwframe requirements.

### `sources/multimedia/ffmpeg/libavutil/hwcontext_amf.h`
- **Purpose:** Public AMF-specific device context structure and helper APIs.
- **Important symbols/config:** `AVAMFDeviceContext` fields (factory/context/locking), format conversion helpers, HDR metadata conversion helpers.
- **Dependencies:** AMF SDK types, FFmpeg pixel format and mastering metadata headers.
- **Integration role:** API boundary for callers/backends needing AMF runtime objects and metadata bridges.
- **Risks:** Caller-provided lock callbacks must be correct for multi-threaded AMF usage.
- **Study notes:** `memory_type` field exists but core logic mainly initializes through AMF context methods.

### `sources/multimedia/ffmpeg/libavutil/hwcontext_amf_internal.h`
- **Purpose:** Internal AMF convenience macros/constants.
- **Important symbols/config:** `AMF_RETURN_IF_FALSE`, `AMF_GOTO_FAIL_IF_FALSE`, `AMF_TIME_BASE_Q`, `AMF_IFACE_CALL`.
- **Dependencies:** AMF headers and FFmpeg logging.
- **Integration role:** Reduces repetitive COM-like call boilerplate and error logging in AMF backend.
- **Risks:** Macro-heavy control flow can obscure return paths during maintenance.
- **Study notes:** Pure internal utility header, not public ABI.

### `sources/multimedia/ffmpeg/libavutil/hwcontext_cuda.c`
- **Purpose:** CUDA backend for hardware device/frame allocation, pool management, data transfer, and derivation.
- **Important symbols/config:** `CUDADeviceContext`, `CUDAFramesContext`, supported sw formats, CUDA context flags (`AV_CUDA_USE_PRIMARY_CONTEXT`, `AV_CUDA_USE_CURRENT_CONTEXT`), `ff_hwcontext_type_cuda`.
- **Dependencies:** CUDA dynlink loader, CUDA driver API, optional Vulkan interop for device derivation.
- **Integration role:** Provides AV_PIX_FMT_CUDA surfaces and SW/HW transfer path for CUDA-accelerated codecs/filters.
- **Risks:** Context push/pop correctness and stream sync are critical. `cuda_transfer_data()` currently returns `0` even after internal CUDA errors (ret value dropped at function end), which can mask failures.
- **Study notes:** Special-case handling for `YUV420P` aligns layout for NVENC expectations.

### `sources/multimedia/ffmpeg/libavutil/hwcontext_cuda.h`
- **Purpose:** Public CUDA hardware-context API definitions.
- **Important symbols/config:** `AVCUDADeviceContext` (`CUcontext`, `CUstream`, internal ptr), creation flags macros.
- **Dependencies:** CUDA headers, FFmpeg pixfmt.
- **Integration role:** User-visible configuration surface for CUDA device creation behavior.
- **Risks:** Flag misuse (`primary_ctx` vs `current_ctx`) can conflict; implementation rejects both simultaneously.
- **Study notes:** `AVHWFramesContext.hwctx` is intentionally unused for CUDA frames.

### `sources/multimedia/ffmpeg/libavutil/hwcontext_cuda_internal.h`
- **Purpose:** Internal CUDA backend private state declaration.
- **Important symbols/config:** `AVCUDADeviceContextInternal` (dynlinked function table, allocation flags, selected device).
- **Dependencies:** CUDA dynlink loader, public CUDA hwcontext header.
- **Integration role:** Encapsulates runtime-loaded CUDA driver interface and device bookkeeping.
- **Risks:** Internal state must remain synchronized with device lifecycle to avoid stale pointers.
- **Study notes:** Clear separation between public context and internal loader/runtime state.

### `sources/multimedia/ffmpeg/libavutil/hwcontext_d3d11va.c`
- **Purpose:** D3D11VA backend implementing device creation, frame pool management (array or per-texture), and staging-based transfers.
- **Important symbols/config:** `D3D11VAFramesContext`, format map `DXGI_FORMAT <-> AVPixelFormat`, debug adapter/device loading, `ff_hwcontext_type_d3d11va`.
- **Dependencies:** Windows D3D11/DXGI APIs, FFmpeg hwcontext core, optional DXGI debug.
- **Integration role:** Hardware surface provider for D3D11 decode/filter/interop workflows.
- **Risks:** Opaque 420 format cannot be transferred to CPU; static pool array-size cap handling; COM resource lifetime/locking correctness is essential.
- **Study notes:** Supports device selection by adapter index or `vendor_id` option.

### `sources/multimedia/ffmpeg/libavutil/hwcontext_d3d11va.h`
- **Purpose:** Public D3D11VA device/frame context structures and allocation contract.
- **Important symbols/config:** `AVD3D11VADeviceContext`, `AVD3D11FrameDescriptor`, `AVD3D11VAFramesContext`; notes on `BindFlags`, `MiscFlags`, and array textures.
- **Dependencies:** D3D11 headers, stdint.
- **Integration role:** Exposes knobs needed by callers/decoders for decoder-compatible texture resources.
- **Risks:** Incorrect flag/texture setup can break decoder output-view creation or transfer compatibility.
- **Study notes:** `AV_PIX_FMT_YUV420P` maps to `DXGI_FORMAT_420_OPAQUE` with special limitations.

### `sources/multimedia/ffmpeg/libavutil/hwcontext_d3d12va.c`
- **Purpose:** D3D12VA backend for device/frame contexts, resource allocation (including texture-array mode), staging upload/download, and synchronization.
- **Important symbols/config:** `D3D12VAFramesContext`, `D3D12VADevicePriv`, fence/event sync helpers, command queue/list workflow, `ff_hwcontext_type_d3d12va`.
- **Dependencies:** D3D12/DXGI APIs, FFmpeg hwcontext core, dynamic loading of D3D12 entrypoints.
- **Integration role:** Supplies AV_PIX_FMT_D3D12 frames and transfer path for D3D12-based acceleration.
- **Risks:** Heavy synchronization/state-transition logic; failures often collapsed to generic `AVERROR(EINVAL)` reducing diagnosability.
- **Study notes:** Current supported sw formats are limited (`NV12`, `P010`), simplifying plane-copy assumptions.

### `sources/multimedia/ffmpeg/libavutil/hwcontext_d3d12va.h`
- **Purpose:** Public D3D12VA API structures for device config, frame descriptors, and frame allocation behavior flags.
- **Important symbols/config:** `AVD3D12VADeviceContext`, `AVD3D12VASyncContext`, `AVD3D12VAFrame`, `AVD3D12VAFramesContext`, `AV_D3D12VA_FRAME_FLAG_TEXTURE_ARRAY`.
- **Dependencies:** D3D12 headers.
- **Integration role:** Defines external contract for D3D12 frame pools and synchronization metadata.
- **Risks:** Caller must understand texture-array semantics and synchronization ownership to avoid misuse.
- **Study notes:** Resource/heap flags can be set globally on device and inherited by frame contexts.

### `sources/multimedia/ffmpeg/libavutil/hwcontext_d3d12va_internal.h`
- **Purpose:** Internal D3D12 utility macros.
- **Important symbols/config:** `DX_CHECK` (HRESULT-to-fail jump), `D3D12_OBJECT_RELEASE`.
- **Dependencies:** COM-style D3D12 interfaces.
- **Integration role:** Centralizes common error/release idioms in backend implementation.
- **Risks:** `goto fail` macro style requires consistent function structure; misuse can hide control-flow bugs.
- **Study notes:** Also enforces `COBJMACROS` for C-style COM calls.


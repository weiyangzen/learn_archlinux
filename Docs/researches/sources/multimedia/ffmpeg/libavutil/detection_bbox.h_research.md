# Research: sources/multimedia/ffmpeg/libavutil/detection_bbox.h

Source group: `group-023582-ed7269ee53f4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/ffmpeg/libavutil/cast5.c`
- **Purpose:** Full CAST-128 (RFC2144) implementation: key schedule, block encrypt/decrypt, ECB and CBC-style processing.
- **Important symbols/config:** `AVCAST5` (`Km`, `Kr`, `rounds`), round macros `F1/F2/F3`, key schedule macros `COMPUTE_X/Z`, `generate_round_keys()`, `av_cast5_init()` (40..128-bit keys; 12 rounds for `<=80` bits, else 16).
- **Dependencies/integration:** Uses `AV_RB32/AV_WB32` (`intreadwrite.h`), `AVERROR(EINVAL)` (`error.h`), allocators from `mem.h`; exposed via `cast5.h`.
- **Risks/study notes:** Table/macro-heavy, data-dependent operations (timing side-channel risk), no padding/authentication, `count` is 8-byte blocks only, `crypt2()` does CBC only when `iv != NULL` (manual mode handling required).

### `sources/multimedia/ffmpeg/libavutil/cast5.h`
- **Purpose:** Public CAST5 API for libavutil.
- **Important symbols/config:** Opaque `struct AVCAST5`, `av_cast5_size`, `av_cast5_alloc/init/crypt/crypt2`.
- **Dependencies/integration:** Consumer-facing header for code that needs CAST5 encryption/decryption; `crypt` is ECB, `crypt2` adds optional CBC via IV.
- **Risks/study notes:** Caller must manage block sizing (8-byte blocks), key size constraints (40..128 bits), and lifecycle (`av_free`).

### `sources/multimedia/ffmpeg/libavutil/channel_layout.c`
- **Purpose:** Runtime channel-layout parsing, normalization, conversion, validation, lookup, and description formatting.
- **Important symbols/config:** `channel_names[]`, `channel_layout_map[]`, parsers (`av_channel_layout_from_string`, `parse_channel_list`), converters (`av_channel_layout_retype`), ambisonic helpers (`av_channel_layout_ambisonic_order`, `try_describe_ambisonic`).
- **Dependencies/integration:** Core implementation behind `channel_layout.h`; uses `AVBPrint`, `AVOption` token parsing, allocation helpers, and `av_popcount64` from common utilities.
- **Risks/study notes:** Complex ownership for `AV_CHANNEL_ORDER_CUSTOM` maps, lossy vs lossless retype semantics, strict parsing rules, and ambisonic ordering constraints are easy places for regressions.

### `sources/multimedia/ffmpeg/libavutil/channel_layout.h`
- **Purpose:** Public ABI/API for channel identifiers, masks, layouts, and conversion/query functions.
- **Important symbols/config:** `enum AVChannel`, `enum AVChannelOrder`, `AVChannelCustom`, `AVChannelLayout`, `AV_CH_LAYOUT_*` and `AV_CHANNEL_LAYOUT_*` presets, retype flags.
- **Dependencies/integration:** Contract used across codec/filter/resampler paths to describe audio channel topology.
- **Risks/study notes:** Struct sizes are ABI-significant; direct struct assignment is forbidden for deep-copy semantics (`av_channel_layout_copy` required).

### `sources/multimedia/ffmpeg/libavutil/colorspace.h`
- **Purpose:** Fixed-point macro toolkit for YUV↔RGB conversions (CCIR/JPEG/BT.709 variants).
- **Important symbols/config:** `SCALEBITS`, `FIX()`, macro families `YUV_TO_RGB*`, `RGB_TO_Y/U/V_*`, range conversion helpers (`Y_CCIR_TO_JPEG`, etc.), `C_JPEG_TO_CCIR()` inline clamp.
- **Dependencies/integration:** Included by conversion code that provides local variables/macros (`cm`, `cb`, `cr`, etc.) expected by these macros.
- **Risks/study notes:** Macro side effects and required caller context are non-obvious; numeric behavior is fixed-point approximation and range-sensitive.

### `sources/multimedia/ffmpeg/libavutil/common.h`
- **Purpose:** Shared low-level utility macros/inlines for math, clipping, bit ops, UTF helpers, and compatibility aliases.
- **Important symbols/config:** Clip/saturate APIs (`av_clip*`, `av_sat_*`), popcount/parity, rounding helpers (`RSHIFT`, `AV_CEIL_RSHIFT`), UTF macros (`GET_UTF8/UTF16`, `PUT_UTF8/UTF16`).
- **Dependencies/integration:** Foundational header used broadly by libavutil and higher libraries.
- **Risks/study notes:** Many macros evaluate arguments multiple times; some operations have undefined-behavior caveats on extreme signed values.

### `sources/multimedia/ffmpeg/libavutil/container_fifo.c`
- **Purpose:** Generic FIFO of reusable “container” objects backed by `AVFifo` + `AVRefStructPool`, with AVFrame specialization.
- **Important symbols/config:** `AVContainerFifo`, callback set (`container_alloc/reset/free`, `fifo_transfer`), read/write/peek/drain APIs, `av_container_fifo_alloc_avframe()`.
- **Dependencies/integration:** Bridges pooled object reuse with queue semantics; depends on `fifo.h`, `refstruct.h`, and `frame.h`.
- **Risks/study notes:** Ownership/lifetime is callback-driven; `peek` pointers become invalid after FIFO mutation; no internal synchronization shown.

### `sources/multimedia/ffmpeg/libavutil/container_fifo.h`
- **Purpose:** Public API for pooled container FIFO abstraction.
- **Important symbols/config:** `AVContainerFifo`, flag semantics (`AV_CONTAINER_FIFO_FLAG_REF`, user flag range), alloc/read/write/peek/drain/can_read functions.
- **Dependencies/integration:** Used by subsystems that queue reusable structs (frames/packets/custom containers) efficiently.
- **Risks/study notes:** Caller must implement correct `fifo_transfer` semantics, especially for ref-vs-move behavior under custom flags.

### `sources/multimedia/ffmpeg/libavutil/cpu.c`
- **Purpose:** Runtime CPU feature detection, parsing/forcing feature flags, CPU count detection/override, max alignment query.
- **Important symbols/config:** atomic caches `cpu_flags`/`cpu_count`, arch dispatch (`ff_get_cpu_flags_*`, `ff_get_cpu_max_align_*`), `av_parse_cpu_caps()` option tables, `ff_getauxval()` fallback.
- **Dependencies/integration:** Central runtime capability gate for optimized code paths across architectures.
- **Risks/study notes:** Forced flags/count override global behavior; feature naming is arch-conditional; platform-specific detection paths can diverge by OS/build config.

### `sources/multimedia/ffmpeg/libavutil/cpu.h`
- **Purpose:** Public CPU capability flag definitions and query/control API.
- **Important symbols/config:** `AV_CPU_FLAG_*` sets per architecture, `av_get_cpu_flags`, `av_force_cpu_flags`, `av_parse_cpu_caps`, `av_cpu_count`, `av_cpu_max_align`.
- **Dependencies/integration:** Consumed by optimized modules to select SIMD/instruction-specific implementations.
- **Risks/study notes:** Flags are architecture-overloaded bitspaces; callers must not assume cross-arch semantic equivalence.

### `sources/multimedia/ffmpeg/libavutil/cpu_internal.h`
- **Purpose:** Internal helper macros and prototypes for CPU extension gating and arch backends.
- **Important symbols/config:** `CPUEXT*` macro family (`FAST/SLOW` variants), declarations for `ff_get_cpu_flags_*` and alignment helpers.
- **Dependencies/integration:** Used internally by optimized C/asm dispatch logic.
- **Risks/study notes:** Macro composition ties behavior to build-time `HAVE_*` defines and runtime flag masks; easy to mis-gate optimizations if inconsistent.

### `sources/multimedia/ffmpeg/libavutil/crc.c`
- **Purpose:** CRC table init and block CRC computation for multiple polynomial variants.
- **Important symbols/config:** hardcoded vs lazy table paths (`CONFIG_HARDCODED_TABLES`), `av_crc_init`, `av_crc_get_table`, `av_crc`, arch hooks (`ff_crc_*_x86/aarch64`), thread-once table init macros.
- **Dependencies/integration:** Shared checksum utility used by demuxers/codecs/protocol paths.
- **Risks/study notes:** Correct `ctx_size` and polynomial/bit params are validated; fast slicing tables depend on non-small builds; architecture shortcuts alter execution path.

### `sources/multimedia/ffmpeg/libavutil/crc.h`
- **Purpose:** Public CRC API and standard CRC identifier enum.
- **Important symbols/config:** `AVCRC`, `AVCRCId` variants, `av_crc_init/get_table/av_crc`.
- **Dependencies/integration:** Public entrypoint for callers needing CRC with FFmpeg’s standard tables.
- **Risks/study notes:** `le` bit-order semantics are subtle and easy to misuse without matching initialization and post-processing expectations.

### `sources/multimedia/ffmpeg/libavutil/crc_internal.h`
- **Purpose:** Internal polynomial helpers for CRC math (`reverse`, `xnmodp`).
- **Important symbols/config:** Bit-reversal via `ff_reverse` LUT, modular reduction helper `xnmodp`.
- **Dependencies/integration:** Internal support for CRC-related computations/derivations.
- **Risks/study notes:** Bit-degree arithmetic is delicate; intended for internal use only.

### `sources/multimedia/ffmpeg/libavutil/csp.c`
- **Purpose:** Color-science utilities: luma coefficients, primaries descriptors, TRC/OETF/EOTF functions, and inverse mappings.
- **Important symbols/config:** static descriptor tables (`luma_coefficients`, `color_primaries`), TRC/EOTF function sets (`trc_*`, `eotf_*`), lookup APIs (`av_csp_*`).
- **Dependencies/integration:** Implements functional core behind `csp.h`; relies on `pixfmt` enums and rational arithmetic.
- **Risks/study notes:** Numeric approximations and standard assumptions are explicit (e.g., BT.1886 model, DCI projector assumptions for ST428, HLG contrast constraints); out-of-range handling is function-specific.

### `sources/multimedia/ffmpeg/libavutil/csp.h`
- **Purpose:** Public color-space utility API (coefficients, primaries descriptors, TRC/EOTF function retrieval).
- **Important symbols/config:** `AVLumaCoefficients`, `AVColorPrimariesDesc`, function pointer types `av_csp_trc_function`/`av_csp_eotf_function`, lookup APIs.
- **Dependencies/integration:** Used by conversion/mapping logic needing standards-based color metadata behavior.
- **Risks/study notes:** Returned function pointers may be `NULL` for unsupported/undefined characteristics.

### `sources/multimedia/ffmpeg/libavutil/cuda_check.h`
- **Purpose:** Lightweight CUDA-call error wrapper with FFmpeg logging and unified error return.
- **Important symbols/config:** `ff_cuda_check`, typedefs for `cuGetError*` signatures, macros `FF_CUDA_CHECK` and `FF_CUDA_CHECK_DL`.
- **Dependencies/integration:** Shared helper for both direct-link and dynlink CUDA call sites.
- **Risks/study notes:** Assumes valid `cuGetErrorName/String` function pointers; maps all CUDA failures to `AVERROR_EXTERNAL`.

### `sources/multimedia/ffmpeg/libavutil/des.c`
- **Purpose:** DES and 3DES implementation with ECB/CBC encrypt/decrypt and CBC-MAC helper.
- **Important symbols/config:** permutation tables (`IP_shuffle`, `PC1/PC2`, S-boxes), `gen_roundkeys`, `des_encdec`, `av_des_init`, `av_des_crypt`, `av_des_mac`.
- **Dependencies/integration:** Exposed through `des.h`; uses `intreadwrite` and `mem`.
- **Risks/study notes:** DES/3DES are legacy cryptography, table-based implementation may leak timing information, block-only API has no padding/authentication layer.

### `sources/multimedia/ffmpeg/libavutil/des.h`
- **Purpose:** Public DES API and context definition.
- **Important symbols/config:** `AVDES` (`round_keys[3][16]`, `triple_des`), `av_des_alloc/init/crypt/mac`.
- **Dependencies/integration:** Consumer API for legacy protocols/containers requiring DES-compatible operations.
- **Risks/study notes:** `key_bits` must be `64` or `192`; caller controls CBC via IV and must manage block sizing/alignment expectations.

### `sources/multimedia/ffmpeg/libavutil/detection_bbox.c`
- **Purpose:** Allocation helpers for detection-bounding-box metadata buffers and AVFrame side-data attachment.
- **Important symbols/config:** `av_detection_bbox_alloc`, `av_detection_bbox_create_side_data`, contiguous header+array layout (`bboxes_offset`, `bbox_size`).
- **Dependencies/integration:** Integrates with `AVFrame` side data (`AV_FRAME_DATA_DETECTION_BBOXES`) and buffer refs.
- **Risks/study notes:** Overflow-safe size computation is present; side-data creation failures require cleanup path correctness.

### `sources/multimedia/ffmpeg/libavutil/detection_bbox.h`
- **Purpose:** Public struct/API for object-detection bounding-box metadata representation.
- **Important symbols/config:** `AVDetectionBBox`, `AVDetectionBBoxHeader`, inline accessor `av_get_detection_bbox`, alloc/create APIs.
- **Dependencies/integration:** Metadata contract for filters/encoders/consumers exchanging detection results via frame side data.
- **Risks/study notes:** Accessor uses `av_assert0` for bounds; `bbox_size`/offset fields enable versioned layouts but require consistent producer/consumer assumptions.

### `sources/multimedia/ffmpeg/libavutil/dict.c`
- **Purpose:** Dynamic dictionary implementation (`AVDictionary`) with set/get/iterate/copy/free and parsing/serialization helpers.
- **Important symbols/config:** linear storage (`count` + `elems`), key lookup (`av_dict_get`), mutation flags handling (`MULTIKEY`, `DEDUP`, `APPEND`, `DONT_OVERWRITE`, strdup flags), string parsing/export.
- **Dependencies/integration:** Widely used metadata/options container across FFmpeg.
- **Risks/study notes:** O(n) operations, iteration pointers can be invalidated by mutation, parsing rejects empty key/value pairs, and flag combinations materially change memory-ownership behavior.


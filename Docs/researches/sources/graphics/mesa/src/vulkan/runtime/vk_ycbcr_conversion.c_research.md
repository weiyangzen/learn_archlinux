# Research: sources/graphics/mesa/src/vulkan/runtime/vk_ycbcr_conversion.c

Source group: `group-021834-04e00ed50e33`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/src/vulkan/runtime/vk_video.c`
- **Purpose**
  - Core Vulkan video runtime implementation for Mesa: session/session-parameters lifecycle, codec parameter storage/update, profile validation, decode-side H.265 slice parsing, and encode-side bitstream emission for H.264/H.265/AV1 headers/slices.
- **Important symbols / configuration**
  - Session lifecycle: `vk_video_session_init`, `vk_video_session_finish`.
  - Session-parameters lifecycle: `vk_video_session_parameters_create`, `..._update`, `..._destroy`.
  - Deep-copy helpers for std parameter structs: `vk_video_deep_copy_h264_*`, `vk_video_deep_copy_h265_*`, `vk_video_deep_copy_av1_seq_hdr`.
  - Macro-generated find/add/update set logic: `FIND(...)` expands codec-specific SPS/PPS/VPS handlers.
  - Inline-vs-stored parameter selection: `vk_video_get_h264_parameters`, `vk_video_get_h265_parameters`, `vk_video_get_av1_parameters`.
  - Scaling list derivation: `vk_video_derive_h264_scaling_list`, `vk_video_derive_h265_scaling_list`, plus default tables.
  - H.265 decode parsing helpers: `vk_video_parse_h265_slice_header`, `h265_pred_weight_table`, `vk_fill_video_h265_reference_info`.
  - Encode emitters: `vk_video_encode_h264_*`, `vk_video_encode_h265_*`, `vk_video_encode_av1_seq_hdr`; NAL/OBU header emitters and level mappings.
  - Profile capability checks: `vk_video_is_profile_supported` and codec-specific `is_*_profile_supported`.
  - Common Vulkan entrypoints: `vk_common_Create/Update/DestroyVideoSessionParametersKHR`.
- **Dependencies**
  - Runtime/object infra: `vk_object_*`, `vk_alloc`, `vk_device`, `vk_common_entrypoints`.
  - pNext-chain helpers: `vk_find_struct_const`.
  - Bit parsing/encoding: `util/vl_rbsp.h`, `util/vl_bitstream.h`, plus `vl_vlc`.
  - Vulkan video std structs/enums and KHR/VALVE extension structs.
- **Integration role**
  - Shared runtime layer used by Vulkan drivers: centralizes video control-plane logic so drivers can consume normalized structs/bitstreams rather than reimplementing parameter management and syntax details.
- **Risks / sharp edges**
  - `vk_video_find_*` wrappers dereference results without null checks; bad/missing IDs can become crashes.
  - Capacity check in macro `update_*`: `if (count + existing >= max) return error;` appears to reject exact-capacity fill (possible off-by-one).
  - `init_add_h264_enc_session_parameters` uses `templ->h264_dec.h264_sps_count` in one loop while indexing `h264_enc` array; likely mismatch bug.
  - Multiple `assert(0)` / TODO branches in slice-header encode paths (ref list modification, weighted pred, tiles/extensions), so not all legal streams are supported in non-assert builds.
  - Heavy reliance on asserts for malformed bitstreams and assumptions in parse/emission paths; robustness depends on caller validation/build mode.
- **Study notes**
  - Read in this order: session init/create/update flows -> macro-generated set management -> parameter retrieval -> codec-specific parsing/encoding.
  - Track ownership: deep-copy helpers intentionally repoint nested pointers to in-struct storage to avoid dangling pNext/std pointer graphs.
  - For feature work, focus first on TODO/assert paths in encode slice generation and on null-safe parameter lookup behavior.

## `sources/graphics/mesa/src/vulkan/runtime/vk_video.h`
- **Purpose**
  - Public internal header defining video runtime data structures and APIs used across Mesa Vulkan runtime/drivers.
- **Important symbols / configuration**
  - Persistent deep-copy containers: `vk_video_h264_sps/pps`, `vk_video_h265_vps/sps/pps`, `vk_video_av1_seq_hdr`.
  - Core objects: `vk_video_session`, `vk_video_session_parameters` (decode/encode unions with per-codec arrays, maxima, counts, AV1 metadata).
  - H.265 decode parse output structs: `vk_video_h265_slice_params`, `vk_video_h265_reference`.
  - Alignment constants: `VK_VIDEO_H264_MACROBLOCK_*`, `VK_VIDEO_H265_CTU_MAX_*`, `VK_VIDEO_AV1_BLOCK_*`.
  - API surface for lifecycle, lookup, parse/derive, encode helpers, and profile checks.
- **Dependencies**
  - `vk_object.h` and Vulkan video std types/enums from included headers transitively.
- **Integration role**
  - Contract between `vk_video.c` and consumers: it encodes memory layout assumptions (hashable/comparable parameter storage, fixed array sizes, per-codec unions) and function signatures.
- **Risks / sharp edges**
  - Large fixed-size embedded arrays (e.g., H.265 short-term RPS arrays) increase object size; changes must maintain ABI expectations within Mesa runtime.
  - Caller responsibilities are strict for IDs/counts/lifetime; many APIs assume valid pointers/IDs rather than defensive error returns.
- **Study notes**
  - Use this file as the map for how deep-copied std structs are stored and later surfaced back via `vk_video_find_*`/`vk_video_get_*`.
  - Cross-check each struct field with corresponding deep-copy code to understand which nested pointers are expected non-null at use sites.

## `sources/graphics/mesa/src/vulkan/runtime/vk_ycbcr_conversion.c`
- **Purpose**
  - Implements Vulkan common entrypoints for `VkSamplerYcbcrConversion` creation/destruction and computes normalized conversion state.
- **Important symbols / configuration**
  - `vk_common_CreateSamplerYcbcrConversion`: allocates object, copies create info into `vk_ycbcr_conversion_state`, handles Android external format path (`VkExternalFormatANDROID`), determines `chroma_reconstruction`.
  - `vk_common_DestroySamplerYcbcrConversion`: frees object.
  - `chroma_reconstruction` logic depends on format plane chroma subsampling and cosited chroma offsets.
- **Dependencies**
  - Runtime/object infra: `vk_object_zalloc`, `vk_object_free`, `vk_device`.
  - Format metadata: `vk_format_get_ycbcr_info` / `vk_format_ycbcr_info`.
  - Vulkan Android external-format extension structs.
- **Integration role**
  - Shared sampler-conversion setup path used by drivers before descriptor/sampler programming.
- **Risks / sharp edges**
  - Assumes Android `externalFormat` is representable as `VkFormat` in this layer; portability relies on downstream agreement.
  - `components` mapping ignored for external format per spec comment; callers expecting remap there may be surprised.
- **Study notes**
  - The computed `state` is meant to be hash/mem-compare friendly (paired with header constraints), likely used in cache keys.

## `sources/graphics/mesa/src/vulkan/runtime/vk_ycbcr_conversion.h`
- **Purpose**
  - Declares YCbCr conversion object/state types and Vulkan handle casts.
- **Important symbols / configuration**
  - `struct vk_ycbcr_conversion_state`: compact, padding-controlled representation of conversion settings.
  - `PRAGMA_DIAGNOSTIC_ERROR(-Wpadded)` + explicit `_pad[3]`: enforces stable, mem-comparable layout.
  - `struct vk_ycbcr_conversion`: object base + state.
- **Dependencies**
  - `vk_object.h` for object base and handle cast macros.
- **Integration role**
  - Shared state object for sampler conversion creation and any hashing/caching/comparison logic in runtime/driver layers.
- **Risks / sharp edges**
  - Any field/order/type change can break hash/mem-compare semantics and cache compatibility.
- **Study notes**
  - Treat this struct as a binary key type: preserve deterministic layout and initialization discipline across all constructors.


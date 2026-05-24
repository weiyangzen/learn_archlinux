# Research: sources/graphics/vulkan-headers/include/vk_video/vulkan_video_codec_h264std_encode.h

Source group: `group-021886-89887da3c96e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/vulkan-headers/include/vk_video/vulkan_video_codec_av1std.h`
- **Purpose:** Core AV1 “StdVideo” data model for Vulkan video: constants, enums, and parameter structs shared by AV1 encode/decode layers.
- **Important symbols/config:** AV1 limits (`STD_VIDEO_AV1_*`), profile/level/frame/ref/filter enums, and major metadata/control structs (`StdVideoAV1SequenceHeader`, `ColorConfig`, `TileInfo`, `Quantization`, `LoopFilter`, `Segmentation`, `CDEF`, `LoopRestoration`, `GlobalMotion`, `FilmGrain`).
- **Dependencies:** Includes [`vulkan_video_codecs_common.h`](/home/sansha/Github/learn_archlinux/sources/graphics/vulkan-headers/include/vk_video/vulkan_video_codecs_common.h) for fixed-width integer types and version macro.
- **Integration role:** Foundational ABI contract consumed by AV1 decode/encode extension headers via pointers to these structs.
- **Risks:** Bitfield layout portability concerns; many pointer members require valid lifetimes and correct array lengths; strict adherence to spec-defined ranges is mandatory.
- **Study notes:** Track which fields are optional by flags; map each pointer field in `SequenceHeader`/`PictureInfo` call sites to allocation/lifetime ownership.

## `sources/graphics/vulkan-headers/include/vk_video/vulkan_video_codec_av1std_decode.h`
- **Purpose:** AV1 decode-specific StdVideo structures and extension identity/version macros.
- **Important symbols/config:** `VK_STD_VULKAN_VIDEO_CODEC_AV1_DECODE_*`; `StdVideoDecodeAV1PictureInfo` (frame decode controls + pointers to AV1 base structs); `StdVideoDecodeAV1ReferenceInfo`.
- **Dependencies:** Includes [`vulkan_video_codec_av1std.h`](/home/sansha/Github/learn_archlinux/sources/graphics/vulkan-headers/include/vk_video/vulkan_video_codec_av1std.h).
- **Integration role:** Per-picture/per-reference metadata payload for Vulkan AV1 decode API usage.
- **Risks:** Flag-field combinations can be invalid; reference arrays (`OrderHints`, `expectedFrameId`) must match decoded DPB state.
- **Study notes:** Compare decode flags with AV1 bitstream syntax to validate parser-to-struct mapping.

## `sources/graphics/vulkan-headers/include/vk_video/vulkan_video_codec_av1std_encode.h`
- **Purpose:** AV1 encode-side StdVideo types and extension version/name constants.
- **Important symbols/config:** `VK_STD_VULKAN_VIDEO_CODEC_AV1_ENCODE_*`; `StdVideoEncodeAV1PictureInfo`; operating point/decoder model structs; optional extension header and buffer removal time pointers.
- **Dependencies:** Includes [`vulkan_video_codec_av1std.h`](/home/sansha/Github/learn_archlinux/sources/graphics/vulkan-headers/include/vk_video/vulkan_video_codec_av1std.h).
- **Integration role:** Carries encoder decisions for sequence operating points, picture tools, references, timing/buffering.
- **Risks:** Temporal/spatial operating-point fields are easy to misconfigure; reference index arrays and `delta_frame_id_minus_1` must remain consistent with active refs.
- **Study notes:** Verify required fields by picture type (`KEY`/`INTER`/`SWITCH`) and whether `show_frame/showable_frame` transitions are legal.

## `sources/graphics/vulkan-headers/include/vk_video/vulkan_video_codec_h264std.h`
- **Purpose:** Core H.264 StdVideo declarations for SPS/PPS/VUI/HRD/scaling lists and related enums/constants.
- **Important symbols/config:** `STD_VIDEO_H264_*` limits; profile/level/picture/slice enums; `StdVideoH264SequenceParameterSet`, `PictureParameterSet`, `ScalingLists`, VUI/HRD structs.
- **Dependencies:** Includes [`vulkan_video_codecs_common.h`](/home/sansha/Github/learn_archlinux/sources/graphics/vulkan-headers/include/vk_video/vulkan_video_codecs_common.h).
- **Integration role:** Base contract reused by H.264 encode/decode headers for parameter-set and syntax-aligned structures.
- **Risks:** Pointer-linked nested structs (`pHrdParameters`, `pScalingLists`, `pSequenceParameterSetVui`) require careful lifetime handling; profile/level mismatch can cause capability rejection.
- **Study notes:** Build a field map from H.264 SPS/PPS syntax elements to struct members before implementing parser/serializer glue.

## `sources/graphics/vulkan-headers/include/vk_video/vulkan_video_codec_h264std_decode.h`
- **Purpose:** H.264 decode-specific picture/reference structs plus extension API version/name macros.
- **Important symbols/config:** `VK_STD_VULKAN_VIDEO_CODEC_H264_DECODE_*`; `StdVideoDecodeH264PictureInfo`, `StdVideoDecodeH264ReferenceInfo`, field-order constants.
- **Dependencies:** Includes [`vulkan_video_codec_h264std.h`](/home/sansha/Github/learn_archlinux/sources/graphics/vulkan-headers/include/vk_video/vulkan_video_codec_h264std.h).
- **Integration role:** Supplies per-frame decode context (POC, frame/field flags, SPS/PPS IDs) and DPB reference metadata.
- **Risks:** Field-picture handling (`field_pic_flag`, top/bottom flags) is error-prone; incorrect POC mapping leads to reference ordering bugs.
- **Study notes:** Validate frame-vs-field decode paths separately; keep explicit tests for complementary field pairs.

## `sources/graphics/vulkan-headers/include/vk_video/vulkan_video_codec_h264std_encode.h`
- **Purpose:** H.264 encode-specific syntax control structures (weights, slice headers, ref-list modification, marking ops).
- **Important symbols/config:** `VK_STD_VULKAN_VIDEO_CODEC_H264_ENCODE_*`; `StdVideoEncodeH264PictureInfo`, `SliceHeader`, `WeightTable`, `ReferenceListsInfo`.
- **Dependencies:** Includes [`vulkan_video_codec_h264std.h`](/home/sansha/Github/learn_archlinux/sources/graphics/vulkan-headers/include/vk_video/vulkan_video_codec_h264std.h).
- **Integration role:** Encapsulates encoder choices for reference list edits, MMCO operations, weighted prediction, and per-slice behavior.
- **Risks:** MMCO/list-mod op counts and pointer arrays must match actual element buffers; IDR/long-term flags combinations can break DPB management.
- **Study notes:** Add strict validation for op counts and reference indices before issuing encode commands.

## `sources/graphics/vulkan-headers/include/vk_video/vulkan_video_codec_h265std.h`
- **Purpose:** Core H.265/HEVC StdVideo schema including VPS/SPS/PPS, HRD, scaling lists, RPS, palette/SCC-related structures.
- **Important symbols/config:** Extensive `STD_VIDEO_H265_*` limits; profile/level/slice/picture enums; major structs (`VideoParameterSet`, `SequenceParameterSet`, `PictureParameterSet`, `ShortTermRefPicSet`, `LongTermRefPicsSps`, `HrdParameters`).
- **Dependencies:** Includes [`vulkan_video_codecs_common.h`](/home/sansha/Github/learn_archlinux/sources/graphics/vulkan-headers/include/vk_video/vulkan_video_codecs_common.h).
- **Integration role:** Shared HEVC type layer for both decode and encode extension-specific headers.
- **Risks:** Deeply nested pointer graph increases initialization and lifetime complexity; many bitfield feature flags have coupled constraints.
- **Study notes:** Document mandatory/optional relationships among VPS/SPS/PPS flags before integration to avoid illegal combinations.

## `sources/graphics/vulkan-headers/include/vk_video/vulkan_video_codec_h265std_decode.h`
- **Purpose:** HEVC decode-side picture/reference info and extension identification macros.
- **Important symbols/config:** `VK_STD_VULKAN_VIDEO_CODEC_H265_DECODE_*`; `StdVideoDecodeH265PictureInfo` (RPS lists, POC, set indices), `ReferenceInfo`.
- **Dependencies:** Includes [`vulkan_video_codec_h265std.h`](/home/sansha/Github/learn_archlinux/sources/graphics/vulkan-headers/include/vk_video/vulkan_video_codec_h265std.h).
- **Integration role:** Decoder-facing per-picture state and reference classification for HEVC DPB logic.
- **Risks:** Misclassification between short-term/long-term refs or incorrect RPS list indices causes decode instability.
- **Study notes:** Build checks that `RefPicSetStCurrBefore/After/LtCurr` align with active reference slots and signaled POC values.

## `sources/graphics/vulkan-headers/include/vk_video/vulkan_video_codec_h265std_encode.h`
- **Purpose:** HEVC encode-side control structs for weighted prediction, slice segment headers, ref lists, and long-term ref signaling.
- **Important symbols/config:** `VK_STD_VULKAN_VIDEO_CODEC_H265_ENCODE_*`; `StdVideoEncodeH265PictureInfo`, `SliceSegmentHeader`, `ReferenceListsInfo`, `LongTermRefPics`, `ReferenceInfo`.
- **Dependencies:** Includes [`vulkan_video_codec_h265std.h`](/home/sansha/Github/learn_archlinux/sources/graphics/vulkan-headers/include/vk_video/vulkan_video_codec_h265std.h).
- **Integration role:** Communicates per-picture/slice encoding decisions and reference management semantics to Vulkan encode paths.
- **Risks:** Temporal ID/reference semantics can drift if DPB bookkeeping is inconsistent; array bounds around `MAX_NUM_LIST_REF`, `MAX_DELTA_POC` must be enforced.
- **Study notes:** Treat `short_term_ref_pic_set_sps_flag` and custom RPS pointers as mutually sensitive configuration paths.

## `sources/graphics/vulkan-headers/include/vk_video/vulkan_video_codec_vp9std.h`
- **Purpose:** Core VP9 StdVideo constants, enums, and shared state structs (color, loop filter, segmentation).
- **Important symbols/config:** `STD_VIDEO_VP9_*` limits; profile/level/frame/ref/filter/colorspace enums; `StdVideoVP9ColorConfig`, `LoopFilter`, `Segmentation`.
- **Dependencies:** Includes [`vulkan_video_codecs_common.h`](/home/sansha/Github/learn_archlinux/sources/graphics/vulkan-headers/include/vk_video/vulkan_video_codecs_common.h).
- **Integration role:** Base VP9 syntax model for decode headers.
- **Risks:** Segmentation feature arrays and probability arrays are tightly sized; invalid combination of segmentation flags/data is easy.
- **Study notes:** Ensure parser emits exactly spec-sized arrays and correct signedness for delta fields.

## `sources/graphics/vulkan-headers/include/vk_video/vulkan_video_codec_vp9std_decode.h`
- **Purpose:** VP9 decode-specific picture info plus extension version/name macros.
- **Important symbols/config:** `VK_STD_VULKAN_VIDEO_CODEC_VP9_DECODE_*`; `StdVideoDecodeVP9PictureInfo` with pointers to color/filter/segmentation sub-structs.
- **Dependencies:** Includes [`vulkan_video_codec_vp9std.h`](/home/sansha/Github/learn_archlinux/sources/graphics/vulkan-headers/include/vk_video/vulkan_video_codec_vp9std.h).
- **Integration role:** Per-frame decode control/state payload for VP9 Vulkan decode operations.
- **Risks:** Context refresh flags and `frame_context_idx/reset_frame_context` must match decoder state machine; wrong sign-bias mask breaks motion ref interpretation.
- **Study notes:** Add stateful tests across frame boundaries (not just single-frame decode) due to context update behavior.

## `sources/graphics/vulkan-headers/include/vk_video/vulkan_video_codecs_common.h`
- **Purpose:** Shared minimal common header for Vulkan video std codec headers.
- **Important symbols/config:** `VK_MAKE_VIDEO_STD_VERSION(major,minor,patch)` packing macro; conditional `<stdint.h>` include guarded by `VK_NO_STDINT_H`.
- **Dependencies:** None beyond optional standard integer header.
- **Integration role:** Provides integer types and version encoding used by all codec-specific std headers.
- **Risks:** If `VK_NO_STDINT_H` is set incorrectly, downstream fixed-width type definitions may be missing.
- **Study notes:** Confirm build system consistently provides `uint*_t` when suppressing `<stdint.h>`.


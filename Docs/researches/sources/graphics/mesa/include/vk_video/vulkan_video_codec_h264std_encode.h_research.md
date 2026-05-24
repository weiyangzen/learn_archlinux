# Research: sources/graphics/mesa/include/vk_video/vulkan_video_codec_h264std_encode.h

Source group: `group-020668-b76102120b43`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/graphics/mesa/include/vk_video/vulkan_video_codec_av1std.h`
- **Purpose**: Core AV1 standard data model for Vulkan Video (shared by AV1 encode/decode headers): codec constants, enums, and parameter structs (sequence/frame tools, quantization, filters, restoration, film grain).
- **Important symbols/config**: `STD_VIDEO_AV1_*` limits (refs/tiles/segments/film-grain table sizes), enums like `StdVideoAV1Profile/Level/FrameType`, and large state structs (`StdVideoAV1SequenceHeader`, `StdVideoAV1TileInfo`, `StdVideoAV1FilmGrain`).
- **Dependencies**: Includes `vulkan_video_codecs_common.h` for fixed-width types and `VK_MAKE_VIDEO_STD_VERSION`.
- **Integration role**: Base ABI contract for AV1 metadata consumed by Vulkan driver/video frontends; decode/encode-specific headers point into these structs via pointers.
- **Risks**: Bitfield layout is compiler/ABI-sensitive; many pointer members require caller-managed lifetime/array sizing; reserved fields must be zeroed for forward compatibility.
- **Study notes**: Map each struct to AV1 syntax blocks (sequence header, uncompressed header, loop/cdef/lr/grain) to validate parser-to-API field mapping.

## `sources/graphics/mesa/include/vk_video/vulkan_video_codec_av1std_decode.h`
- **Purpose**: AV1 decode-side standard wrapper types and extension version macros.
- **Important symbols/config**: `VK_STD_VULKAN_VIDEO_CODEC_AV1_DECODE_*`, `StdVideoDecodeAV1PictureInfo{Flags}`, `StdVideoDecodeAV1ReferenceInfo`.
- **Dependencies**: Includes `vulkan_video_codec_av1std.h`.
- **Integration role**: Per-picture decode submission metadata (frame flags, ref hints, pointers to tile/quant/seg/filter/grain blocks).
- **Risks**: Flag combinations can be invalid vs bitstream semantics; array fields (`OrderHints`, `expectedFrameId`) must align with DPB ordering.
- **Study notes**: Compare decode flags against AV1 uncompressed header booleans; verify naming mismatches/casing (`UsesLr`, `usesChromaLr`) when generating bindings.

## `sources/graphics/mesa/include/vk_video/vulkan_video_codec_av1std_encode.h`
- **Purpose**: AV1 encode-side standard types and extension versioning.
- **Important symbols/config**: `StdVideoEncodeAV1PictureInfo{Flags}`, operating point/decoder model structs, optional extension header and buffer-removal timing pointers.
- **Dependencies**: Includes `vulkan_video_codec_av1std.h`.
- **Integration role**: Encoder control surface for per-frame syntax decisions and HRD/operating point signaling.
- **Risks**: Temporal/spatial layering fields and timing arrays are easy to mismatch with configured operating points; pointer ownership/lifetime critical.
- **Study notes**: Track differences vs decode flags (`show_frame`, `showable_frame`, ref idx arrays) to avoid reusing decode path assumptions.

## `sources/graphics/mesa/include/vk_video/vulkan_video_codec_h264std.h`
- **Purpose**: Core H.264 standard model: SPS/PPS/VUI/HRD/scaling and foundational enums/constants.
- **Important symbols/config**: `STD_VIDEO_H264_*` limits, enums for profile/level/slice/picture/reference management, structs like `StdVideoH264SequenceParameterSet` and `StdVideoH264PictureParameterSet`.
- **Dependencies**: Includes `vulkan_video_codecs_common.h`.
- **Integration role**: Shared ABI layer for H.264 encode/decode metadata in Vulkan Video paths.
- **Risks**: Complex pointer graph (`pScalingLists`, `pHrdParameters`, `pSequenceParameterSetVui`) and variable-length semantics (e.g., `pOffsetForRefFrame`) require strict bounds discipline.
- **Study notes**: Read SPS/PPS flags alongside ITU-T H.264 syntax to ensure each optional block is populated only when corresponding present flag is set.

## `sources/graphics/mesa/include/vk_video/vulkan_video_codec_h264std_decode.h`
- **Purpose**: H.264 decode-specific picture/reference metadata and extension version macros.
- **Important symbols/config**: `StdVideoDecodeH264PictureInfo{Flags}`, `StdVideoDecodeH264ReferenceInfo`, `STD_VIDEO_DECODE_H264_FIELD_ORDER_COUNT_LIST_SIZE`.
- **Dependencies**: Includes `vulkan_video_codec_h264std.h`.
- **Integration role**: Supplies per-picture decode state (field/frame mode, IDR/intra/reference identity, POC values).
- **Risks**: Field-coded content handling (`field_pic_flag`, top/bottom flags) is error-prone; incorrect POC ordering causes DPB/reorder faults.
- **Study notes**: Validate interaction between `IdrPicFlag`, `idr_pic_id`, and reference marking behavior upstream.

## `sources/graphics/mesa/include/vk_video/vulkan_video_codec_h264std_encode.h`
- **Purpose**: H.264 encode-side controls for picture, slice header, reference lists, weighting, and memory management ops.
- **Important symbols/config**: `StdVideoEncodeH264SliceHeader`, `StdVideoEncodeH264ReferenceListsInfo`, `StdVideoEncodeH264WeightTable`, ref-list modification/marking entry structs.
- **Dependencies**: Includes `vulkan_video_codec_h264std.h`.
- **Integration role**: Encapsulates encoder decisions translated into H.264 syntax elements for each output picture/slice.
- **Risks**: Reference list and MMCO structures can become internally inconsistent; weighting tables are large and easy to partially initialize incorrectly.
- **Study notes**: Cross-check how `primary_pic_type`, `frame_num`, `PicOrderCnt`, and `pRefLists` are derived from GOP/DPB policy.

## `sources/graphics/mesa/include/vk_video/vulkan_video_codec_h265std.h`
- **Purpose**: Core H.265/HEVC standard model, including VPS/SPS/PPS/VUI/HRD, scaling lists, short/long-term RPS, SCC/range extension flags.
- **Important symbols/config**: Extensive `STD_VIDEO_H265_*` capacity constants, enums for profiles/levels/slice types, and major structs (`StdVideoH265VideoParameterSet`, `StdVideoH265SequenceParameterSet`, `StdVideoH265PictureParameterSet`).
- **Dependencies**: Includes `vulkan_video_codecs_common.h`.
- **Integration role**: Canonical shared type system for HEVC encode/decode interface in Vulkan Video.
- **Risks**: Very dense flag space and many optional pointer substructures; misaligned counts (tiles, RPS sets, LT refs) can cause invalid metadata or out-of-bounds reads.
- **Study notes**: Build a flag-to-substructure checklist (e.g., VUI present -> `pSequenceParameterSetVui`) to harden serializer/parsers.

## `sources/graphics/mesa/include/vk_video/vulkan_video_codec_h265std_decode.h`
- **Purpose**: HEVC decode-specific picture/reference state and extension version macros.
- **Important symbols/config**: `StdVideoDecodeH265PictureInfo{Flags}`, ref-pic-set arrays (`RefPicSetStCurrBefore/After/LtCurr`), `StdVideoDecodeH265ReferenceInfo`.
- **Dependencies**: Includes `vulkan_video_codec_h265std.h`.
- **Integration role**: Carries slice/picture-level decode context needed for DPB/RPS interpretation.
- **Risks**: RPS index lists are fixed-size with sentinel usage patterns outside this header; wrong `PicOrderCntVal` handling breaks reference resolution.
- **Study notes**: Verify parser emits consistent `NumDeltaPocsOfRefRpsIdx` and short-term set source (`*_sps_flag`) semantics.

## `sources/graphics/mesa/include/vk_video/vulkan_video_codec_h265std_encode.h`
- **Purpose**: HEVC encode-side picture/slice/reference list/weighting metadata and extension versioning.
- **Important symbols/config**: `StdVideoEncodeH265PictureInfo{Flags}`, `StdVideoEncodeH265SliceSegmentHeader`, `StdVideoEncodeH265ReferenceListsInfo`, `StdVideoEncodeH265LongTermRefPics`.
- **Dependencies**: Includes `vulkan_video_codec_h265std.h`.
- **Integration role**: Defines per-picture encode control and RPS signaling input for Vulkan HEVC encoders.
- **Risks**: Temporal-id, long-term picture signaling, and short-term RPS pointers must match active SPS/PPS constraints; partial struct initialization is a common failure mode.
- **Study notes**: Align `pic_type`/IRAP flags with NAL unit type selection logic in higher-level encoder code.

## `sources/graphics/mesa/include/vk_video/vulkan_video_codec_vp9std.h`
- **Purpose**: Core VP9 standard model used by Vulkan Video VP9 decode path (and shared types).
- **Important symbols/config**: `STD_VIDEO_VP9_*` limits, enums for profile/level/frame/ref/filter/colorspace, and core structs (`StdVideoVP9ColorConfig`, `StdVideoVP9LoopFilter`, `StdVideoVP9Segmentation`).
- **Dependencies**: Includes `vulkan_video_codecs_common.h`.
- **Integration role**: Base schema for VP9 picture syntax state passed to decode interfaces.
- **Risks**: Segmentation feature/probability arrays have strict sizes; wrong flag-gated population can corrupt decode behavior.
- **Study notes**: Treat this as VP9 uncompressed-header/state snapshot; validate color config and segmentation data against frame header parser output.

## `sources/graphics/mesa/include/vk_video/vulkan_video_codec_vp9std_decode.h`
- **Purpose**: VP9 decode extension macros plus per-picture decode info.
- **Important symbols/config**: `StdVideoDecodeVP9PictureInfo{Flags}` and pointers to color/loop-filter/segmentation blocks.
- **Dependencies**: Includes `vulkan_video_codec_vp9std.h`.
- **Integration role**: Decode submission payload for VP9 frame-level controls (context refresh, mv precision, tiling, quant deltas).
- **Risks**: Frame-context flags (`refresh_frame_context`, `frame_parallel_decoding_mode`) are subtle and affect reference/context evolution; wrong `refresh_frame_flags` harms DPB state.
- **Study notes**: Verify mapping from bitstream parser to these fields for keyframe vs intra-only vs inter frames.

## `sources/graphics/mesa/include/vk_video/vulkan_video_codecs_common.h`
- **Purpose**: Shared minimal common header for Vulkan video std headers.
- **Important symbols/config**: `VK_MAKE_VIDEO_STD_VERSION(major, minor, patch)` bit-pack macro; optional `<stdint.h>` include guard via `VK_NO_STDINT_H`.
- **Dependencies**: Only standard integer types.
- **Integration role**: Foundation for version constants used in codec-specific decode/encode headers.
- **Risks**: Consumers redefining `VK_NO_STDINT_H` must provide compatible integer typedefs; version packing assumes 32-bit `uint32_t`.
- **Study notes**: Use this header as the root include when auditing ABI/versioning across all generated codec headers.


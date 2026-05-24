# Research: sources/multimedia/gstreamer/girs/GstCodecs-1.0.gir

This per-file research document was synthesized from completed oversized-file chunk reports.
Source path: `sources/multimedia/gstreamer/girs/GstCodecs-1.0.gir`
Chunk count: 2

## Chunk Map

| Order | Bytes | Chunk report |
| --- | --- | --- |
| 1 | 0-262144 | `Docs/researches/chunks/sources/multimedia/gstreamer/girs/GstCodecs-1.0.gir/chunk-eadb0b7edff8-00001-of-00002_research.md` |
| 2 | 262144-367929 | `Docs/researches/chunks/sources/multimedia/gstreamer/girs/GstCodecs-1.0.gir/chunk-eadb0b7edff8-00002-of-00002_research.md` |

## Merged Chunk Research

### Chunk 1: `chunk-eadb0b7edff8-00001-of-00002`

## `sources/multimedia/gstreamer/girs/GstCodecs-1.0.gir` (chunk `eadb0b7edff8` 1/2)

### Purpose
Auto-generated GObject Introspection (`.gir`) metadata for `gstreamer-codecs-1.0` (`libgstcodecs-1.0.so.0`). It defines the public ABI surface for codec base classes and picture/DPB helpers used by hardware/software decoder subclasses in GStreamer.

### Important symbols and configuration
- Namespace/package wiring:
  - Includes `Gst`, `GstCodecParsers`, `GstVideo`.
  - C headers for AV1/H264/H265/H266/MPEG2/VP8/VP9 codec APIs.
- Core abstraction:
  - `CodecPicture` (since 1.24): shared miniobject base with `system_frame_number`, discontinuity state, and user-data hooks (`set_user_data`, `get_user_data`).
- Decoder base classes (abstract `GstVideo.VideoDecoder` subclasses):
  - `AV1Decoder`, `H264Decoder`, `H265Decoder`, `H266Decoder`, `Mpeg2Decoder`.
  - Common virtual lifecycle: `new_sequence`, `new_picture`, `start_picture`, per-slice/tile decode (`decode_slice`/`decode_tile`), `end_picture`, `output_picture`, optional `get_preferred_output_delay`.
- DPB and picture types per codec:
  - `*Dpb` records expose add/bump/clear/free and codec-specific reference-management helpers.
  - `*Picture` records carry parsed state and output/reference flags.
- Config/enums/constants:
  - `H264DecoderCompliance` (`auto/strict/normal/flexible`) with explicit latency-vs-spec tradeoff semantics.
  - `H264DpbBumpMode`.
  - `H264_DPB_MAX_SIZE`, `H265_DPB_MAX_SIZE` (both 16).
  - Many `GST_*` cast/type-check macros are present but non-introspectable.

### Dependencies
- Heavy reliance on parser structs from `GstCodecParsers` (`H264SPS`, `H265SliceHdr`, `AV1SequenceHeaderOBU`, etc.).
- Tied to `GstVideoCodecFrame` ownership/lifecycle and `GstVideoCodecState`.
- Uses GLib/GObject conventions (`GType`, `GArray`, `GDestroyNotify`, transfer annotations).

### Integration role
This GIR is the contract layer between codec library C APIs and language bindings/plugins. Decoder implementers consume these vfunc contracts to integrate hardware backends while reusing shared DPB/reference/output orchestration from GStreamer codec base classes.

### Risks / gotchas
- This is generated metadata; editing it directly is ineffective.
- Ownership annotations vary (`full` vs `none`): wrong handling can cause leaks/UAF in bindings/plugins.
- Some constructors/functions are `introspectable="0"` (not binding-friendly).
- Compliance/latency knobs (notably H.264) can intentionally relax spec behavior and may reorder output.
- Chunk is partial; VP8/VP9 class/type definitions are not complete in this segment.

### Study notes
- Read per-codec decoder vfunc order first; the same lifecycle repeats across codecs.
- Then study each `*Dpb` API to understand reference picture eviction/bumping policy.
- Track API version tags (`1.18`, `1.20`, `1.22`, `1.26`, `1.28`) to map feature availability across GStreamer releases.

### Chunk 2: `chunk-eadb0b7edff8-00002-of-00002`

## CHUNK Notes — `sources/multimedia/gstreamer/girs/GstCodecs-1.0.gir` (bytes 262144–367929)

### Purpose
This chunk defines the GI-introspection surface for GStreamer codec support focused on VP8/VP9 decode and VP9 stateful parsing. It exposes constants, GObject class vfunc contracts, parser data structures, DPB helpers, and spec-aligned utility functions.

### Important Symbols / Configuration
- VP9 parser constants (`GST_VP9_*`): context sizes and enum-domain sizes (`INTER_MODE_CONTEXTS`, `PARTITION_CONTEXTS`, `TX_MODES`, `TX_SIZES`, `SEG_LVL_*`, etc.). These are compile-time protocol dimensions used for array sizing and decode logic alignment with the VP9 spec.
- `Vp8Decoder` (abstract, parent `GstVideo.VideoDecoder`):
  - vfunc pipeline: `new_sequence`, `new_picture`, `start_picture`, `decode_picture`, `end_picture`, `output_picture`, `get_preferred_output_delay`.
  - Internal refs include `last_picture`, `golden_ref_picture`, `alt_ref_picture`.
- `Vp9Decoder` (abstract, parent `GstVideo.VideoDecoder`):
  - Similar decode lifecycle plus VP9-specific `duplicate_picture` and `set_non_keyframe_format_change_support`.
  - `duplicate_picture` docs explicitly state frame drop behavior if unimplemented when `show_existing_frame` is used.
- `Vp9FrameHeader` (large state carrier):
  - Contains profile/bitdepth/colorspace, frame type/show flags, ref selection/sign bias, loop filter, quantization, segmentation, tile config, tx/reference modes, delta probabilities, and header lengths.
- VP9 syntax/state structs:
  - `Vp9LoopFilterParams`, `Vp9QuantizationParams`, `Vp9SegmentationParams`, `Vp9DeltaProbabilities`, `Vp9MvDeltaProbs`.
  - Docs note parser behavior that reuses previously parsed values when update flags are absent.
- `Vp9Dpb`:
  - 8-slot picture list and lifecycle ops: `new`, `add`, `clear`, `free`.
- `Vp9StatefulParser`:
  - Construction/destruction and two-phase parse APIs:
    - `parse_uncompressed_frame_header`
    - `parse_compressed_frame_header`
- Quantization/segmentation helpers:
  - `vp9_get_qindex`, `vp9_get_dc_quant`, `vp9_get_ac_quant`, `vp9_seg_feature_active`.
- Migration aliases:
  - Legacy free functions marked `moved-to` object constructors/methods (`vp9_dpb_new`, `vp9_stateful_parser_new`, plus AV1/H264/H265/H266/MPEG2 DPB constructors).

### Dependencies
- GStreamer core/video types: `GstVideo.VideoDecoder`, `GstVideo.VideoCodecFrame`, `GstVideo.VideoCodecState`, `Gst.FlowReturn`.
- Codec parser namespace: `GstCodecParsers.Vp8Parser`, `Vp8FrameHdr`, `Vp9ParserResult`.
- GLib/GObject introspection metadata and ownership annotations (`transfer-ownership`, abstract class/type structs).

### Integration Role
This GIR segment is the ABI/API contract layer used by bindings and plugin subclasses. It bridges low-level codec structs/functions from `gst-libs/gst/codecs/*` into language-introspectable interfaces, especially for implementing hardware/software VP8/VP9 decoder subclasses with correct lifecycle and frame ownership behavior.

### Risks / Gotchas
- Ownership semantics differ across callbacks (notably VP9 `output_picture` parameters are `transfer-ownership="full"`), so binding or subclass mistakes can cause leaks/UAF.
- Optional vfunc behavior is meaningful: missing `duplicate_picture` in VP9 can intentionally drop frames on `show_existing_frame`.
- Stateful parser fields persist across frames per spec flags; incorrect reset assumptions can corrupt decode state.
- Many structs use fixed-size spec arrays; any mismatch against constants/version changes is high-risk.
- Version gating (`1.18`, `1.20`, `1.26`) matters for compatibility across GStreamer releases.

### Study Notes
- Treat this chunk as interface definition, not algorithm source; pair with referenced headers/c files (`gstvp9decoder.h`, `gstvp9statefulparser.h/.c`, `gstvp9picture.h/.c`) for behavior details.
- Use the embedded spec references in docs (e.g., segmentation/loop-filter/dequantization sections) as the canonical mapping for semantic validation.
- When researching downstream users, prioritize subclasses implementing VP8/VP9 decoder vfuncs and handling DPB/parser state transitions.

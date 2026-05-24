### `sources/multimedia/gstreamer/girs/GstCodecParsers-1.0.gir` (chunk `3cb4a64dc38c-00005-of-00006`, partial)

**Purpose**
- This chunk is GI metadata exposing codecparser C APIs from `gst-plugins-bad` into introspectable types/functions.
- It mostly defines parser data structures, enums, constants, and bitstream writer/parser entry points for MPEG-2, VC-1, VP8, VP9, AV1, H.264, and H.265.

**Important symbols / configuration**
- MPEG-2:
  - `GstMpegVideo*` records: `SequenceHdr`, `SequenceExt`, `SequenceDisplayExt`, `QuantMatrixExt`, `SliceHdr`, scalable extension/mode enums.
  - Key semantics: zigzag quant matrices, profile/level, progressive/interlaced flags, derived PAR/FPS/bitrate fields.
- VC-1:
  - `GstVC1*` records for sequence/frame/slice/entrypoint parsing (`VC1SeqHdr`, `VC1FrameHdr`, `VC1PicAdvanced`, etc.).
  - Enums/constants: `VC1Profile`, `VC1Level`, `VC1StartCode`, `VC1ParserResult`, HRD limits and `BFRACTION` basis.
- VP8:
  - Stateful parser object `GstVp8Parser` + `init`, `parse_frame_header`.
  - Rich header/state structs: `Vp8FrameHdr`, segmentation, loop-filter adjustments, probability tables, range decoder APIs.
- VP9:
  - `GstVp9Parser` + `new/free`, `parse_frame_header`, `parse_superframe_info`.
  - Frame/loopfilter/quant/segmentation structs and enums for profile, bit depth, color space/range, frame/ref/interpolation types.
- AV1:
  - Bitwriter functions for sequence/frame/metadata/temporal-delimiter OBUs.
  - Utility builders: `gst_av1_build_obu_buffer`, decoder config record creation, LEB128 writer.
- Buffer metadata helpers:
  - `gst_buffer_add_mpeg_video_meta`, `gst_buffer_add_lcevc_meta`, and LCEVC getters.
- H.264/H.265:
  - Extensive parser + bitwriter API surface (identify NAL units, parse SPS/PPS/SEI/slice, write AUD/SPS/PPS/SEI/slice, convert raw RBSP to NAL formats).

**Dependencies**
- Core GLib/GObject scalar/container types: `guint*`, `gint*`, `gboolean`, `gsize`, `GArray`.
- GStreamer core memory/buffer abstractions: `GstBuffer`, `GstMemory`, metadata types.
- Backing headers in `gst-libs/gst/codecparsers/*.h` and implementations in corresponding `.c`.
- Version-gated API additions (`version="1.2"` through `1.30` in this chunk).

**Integration role**
- Serves as the ABI/API contract for language bindings and for C callers using typed parser outputs.
- Centralizes cross-codec parsing/writing primitives used by demuxers, parsers, muxers, and encoder/decoder glue in pipelines.
- Encodes format-mode switches (Annex B vs AVC/HEVC packetized, start-code insertion, OBU size-field policy) that affect downstream interoperability.

**Risks**
- Stateful parser misuse:
  - H.264 docs explicitly require parsing every NAL (or `parse_nal`) to keep internal state coherent.
- Ownership/lifetime pitfalls:
  - Many out params are `transfer-ownership="full"` and require caller-managed frees.
- Format-mode mismatch:
  - Wrong `nal_length_size`, `start_code`, or packetized/raw assumptions can corrupt stream output.
- Semantic traps:
  - Quant matrices in zigzag vs raster order; several helpers exist specifically to convert.
  - Conditional validity fields (e.g., color description flags) must gate field usage.
- Enum ambiguity:
  - Some VC-1 level values overlap aliases (`low`/`l0`, etc.), so consumer logic should not assume unique symbolic names.
- This is a partial chunk; some referenced types/functions are declared elsewhere and not visible here.

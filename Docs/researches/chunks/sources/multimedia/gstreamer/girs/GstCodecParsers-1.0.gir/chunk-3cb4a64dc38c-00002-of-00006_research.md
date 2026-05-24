## CHUNK Notes: `sources/multimedia/gstreamer/girs/GstCodecParsers-1.0.gir` (bytes 262144-524288)

### Purpose
This chunk is GObject-Introspection metadata for `GstCodecParsers`, mostly covering H.264 and H.265 parser data models and parser APIs. It defines ABI-facing structs/enums/constants/methods used by C and introspected language bindings.

### Important symbols and configuration
- H.264 model coverage:
  - Core structs: `GstH264SPS`, `GstH264PPS`, `GstH264SliceHdr`, `GstH264VUIParams`, `GstH264PicTiming`, `GstH264SEIMessage`.
  - Capability enums/constants: `GstH264Profile`, `GstH264SliceType`, `GstH264SEIPayloadType`, parser result enum, max counts (`GST_H264_MAX_*`).
  - Utility macros: `GST_H264_IS_*_SLICE`, MVC/SVC NAL checks.
- H.265 model coverage (large portion):
  - Bitstream/header records: `GstH265NalUnit`, `GstH265SPS`, `GstH265PPS`, `GstH265SliceHdr`, `GstH265ProfileTierLevel`, `GstH265HRDParams`, `GstH265ScalingList`, short-term RPS structs.
  - SEI records/enums: buffering period, pic timing, mastering display, content light level, time code, registered/unregistered user data.
  - Decoder config record support: `GstH265DecoderConfigRecord` + `...NalUnitArray`.
  - Rich profile/level taxonomy: `GstH265Profile`, `GstH265ProfileIDC`, `GstH265Level`.
- Stateful parser object:
  - `GstH265Parser` stores internal VPS/SPS/PPS caches and exposes identify/parse/update/link methods.
  - Distinguishes byte-stream vs packetized HEVC paths (`identify_nalu` vs `identify_nalu_hevc`, SEI insertion variants).

### Dependencies
- Depends on GLib/GObject types (`guint8`, `gboolean`, `GArray*`) and GStreamer core memory/buffer types (`GstBuffer`, `GstMemory`).
- Declared source positions point to `gst-plugins-bad/gst-libs/gst/codecparsers/gsth264parser.*` and `gsth265parser.*` (this GIR mirrors those headers/impls).

### Integration role
- Acts as the binding contract between codec parser C APIs and introspected consumers.
- Encodes ownership/lifecycle expectations (`free`, `clear`, caller-allocated arrays/out params).
- Enables upstream elements/demuxers/parsers to parse NAL units, manage parameter-set state, parse SEI/VUI, and map profile/level for negotiation/metadata.

### Risks and pitfalls
- Memory ownership hazards:
  - Multiple pointer fields (`const guint8*`, heap-backed arrays, `GArray*`) require strict lifetime handling.
  - Some outputs are caller-freed (`GstH265DecoderConfigRecord`, SEI arrays, slice header free/copy APIs).
- Parser state consistency:
  - Docs explicitly require calling generic `parse_nal()` when skipping specific parse paths to keep internal parser state current.
- Format mismatch risk:
  - Byte-stream and packetized HEVC APIs are separate; wrong `nal_length_size` or wrong input framing can yield broken parsing.
- Large fixed-size arrays and many flags increase chance of bounds/semantic misuse in bindings.
- This is a partial chunk; some referenced types/methods are defined outside this byte range.

### Study notes
- Best reading path for H.265 flow:
  - `GstH265Parser` methods -> `GstH265NalUnit` -> SPS/PPS/Slice/SEI structs -> result enums.
- Pay special attention to:
  - Parser result handling (`BROKEN_LINK`, `NO_NAL_END` semantics).
  - Link/update APIs (`link_slice_hdr`, `update_sps/pps/vps`) for cross-NAL dependency correctness.
  - Version-gated additions (`Since: 1.18/1.22/1.24/1.28/1.30`) if targeting mixed GStreamer versions.

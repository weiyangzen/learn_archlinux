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


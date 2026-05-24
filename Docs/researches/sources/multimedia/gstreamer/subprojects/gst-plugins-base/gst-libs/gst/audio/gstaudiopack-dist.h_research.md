# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstaudiopack-dist.h

Source group: `group-024742-f250dfc4069a`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstaudioiec61937.c`

- **Purpose**: Implements IEC 61937 framing helpers for compressed audio bursts (AC3/EAC3/DTS/MPEG/AAC), including frame-size calculation and payload/header construction.
- **Important symbols/config**
  - `IEC61937_HEADER_SIZE` and fixed payload-size constants for AC3/EAC3/AAC.
  - `gst_audio_iec61937_frame_size(spec)`: validates caps and computes expected output burst size.
  - `gst_audio_iec61937_payload(...)`: writes Pa/Pb/Pc/Pd header fields, copies/swaps payload bytes, pads remainder with zeros.
  - Uses `spec->type`, `spec->caps` fields (`alignment`, `frame-size`, `block-size`, MPEG fields), and `spec->info.rate`.
- **Dependencies**
  - GStreamer audio core (`gst/audio/audio.h`, `GstAudioRingBufferSpec`).
  - GLib guards/utilities (`g_return_val_if_fail`, `g_str_equal`, `memcpy`, `memset`).
- **Integration role**
  - Used by audio sink/transport paths that need IEC61937 encapsulation for S/PDIF/HDMI passthrough-style compressed streams.
- **Risks**
  - Strong reliance on caps correctness; missing/incorrect caps fields silently cause `0` frame size or `FALSE`.
  - E-AC3 path intentionally rejects already-`iec61937` aligned input; mis-negotiation can fail payloading.
  - Byte-swapping and odd-byte handling are manual and sensitive to endianness assumptions.
  - Some format mappings are marked FIXME/HACK (notably MPEG extension handling, MPEG4 AAC disguised as MPEG2 AAC).
- **Study notes**
  - Header bitfield comments are authoritative for Pc/Pd interpretation.
  - `frame_size()` and `payload()` must stay consistent; caller must allocate `dst_n >= frame_size(spec)`.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstaudioiec61937.h`

- **Purpose**: Public API surface for IEC61937 helpers.
- **Important symbols**
  - `gst_audio_iec61937_frame_size(const GstAudioRingBufferSpec *spec)`.
  - `gst_audio_iec61937_payload(...)`.
  - `GST_AUDIO_API` export annotations.
- **Dependencies**
  - `gst/audio/gstaudioringbuffer.h`.
- **Integration role**
  - Shared contract for plugins/elements performing IEC61937 burst packing.
- **Risks**
  - API is low-level; caller must provide exact one-frame `src` and correct destination sizing/endianness.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstaudiometa.c`

- **Purpose**: Implements audio-related `GstMeta` types and lifecycle logic:
  - `GstAudioDownmixMeta`
  - `GstAudioClippingMeta`
  - `GstAudioMeta` (layout/plane offsets/samples, including serialize/deserialize)
  - `GstAudioLevelMeta` (RFC 6464 audio level + VAD flag)
- **Important symbols/config**
  - Meta init/free/transform handlers for each meta type.
  - `gst_buffer_add_audio_downmix_meta()`, `gst_buffer_get_audio_downmix_meta_for_channels()`.
  - `gst_buffer_add_audio_clipping_meta()`.
  - `gst_buffer_add_audio_meta()`: validates layout, channel-plane overlap, and buffer bounds in non-disabled checks.
  - `gst_audio_meta_serialize()` / `gst_audio_meta_deserialize()` with versioned binary format (version `0`).
  - `gst_buffer_add_audio_level_meta()` / `gst_buffer_get_audio_level_meta()`.
- **Dependencies**
  - GStreamer base/meta APIs (`gst_meta_register`, `gst_meta_info_new/register`, transform copy path).
  - `GstAudioInfo` and channel-position structures.
  - GLib allocation and one-time init primitives.
- **Integration role**
  - Core metadata plumbing for downstream audio processing (downmixing, clipping compensation, planar mapping, telemetry).
  - Serialization support enables metadata transport through generic meta serialization paths.
- **Risks**
  - `gst_buffer_add_audio_meta()` assumes caller pre-sized buffer memory; invalid offsets can trigger criticals and meta removal.
  - Serialization/deserialization must remain ABI-compatible; version mismatch returns `NULL`.
  - Channel positions >64 are intentionally dropped in serialized position list (`n_position=0`), which may reduce fidelity.
- **Study notes**
  - For non-interleaved audio, `offsets` are semantically critical and can encode zero-copy clipping/reordering.
  - Transform handlers only support copy semantics; non-copy transforms return `FALSE`.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstaudiometa.h`

- **Purpose**: Public definitions for audio metas and API getters/adders.
- **Important symbols**
  - API/info macros:
    - `GST_AUDIO_DOWNMIX_META_API_TYPE`, `GST_AUDIO_DOWNMIX_META_INFO`
    - `GST_AUDIO_CLIPPING_META_API_TYPE`, `GST_AUDIO_CLIPPING_META_INFO`
    - `GST_AUDIO_META_API_TYPE`, `GST_AUDIO_META_INFO`
    - `GST_AUDIO_LEVEL_META_API_TYPE`, `GST_AUDIO_LEVEL_META_INFO`
  - Struct layouts for `GstAudioDownmixMeta`, `GstAudioClippingMeta`, `GstAudioMeta`, `GstAudioLevelMeta`.
  - Buffer helper functions for add/get operations.
- **Dependencies**
  - `gst/audio/audio.h`, `GstMeta`, `GstAudioInfo`.
- **Integration role**
  - Stable API contract used by plugins and applications attaching/interpreting audio metadata.
- **Risks**
  - Consumers must respect documented invariants (non-overlapping planes, offset semantics, layout coupling).

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstaudiopack-dist.c`

- **Purpose**: Auto-generated ORC-backed implementation of sample packing/unpacking/conversion kernels.
- **Important symbols/config**
  - Generated from `gstaudiopack.orc`.
  - Dual execution modes:
    - `#ifdef DISABLE_ORC`: pure C fallback loops.
    - Otherwise: runtime ORC program init/compile and dispatch (`OrcExecutor`, static bytecode tables, backup functions).
  - Large kernel family:
    - `audio_orc_unpack_*` / `audio_orc_pack_*` across u8/s8/u16/s16/u24/s24/u32/s32/f32/f64 and `_swap`/`_trunc` variants.
    - Utility kernels: `audio_orc_splat_u16/u32/u64`, `audio_orc_int_bias`, `audio_orc_int_dither`, `audio_orc_update_rand`, `audio_orc_s32_to_double`, `audio_orc_double_to_s32`.
  - Common conversion pattern for unsigned PCM uses XOR with `0x80000000` bias.
- **Dependencies**
  - GLib integer types.
  - ORC runtime (`orc/orc.h`) unless `DISABLE_ORC`.
  - Math helpers/macros in generated preamble.
- **Integration role**
  - Performance-critical low-level primitives used by higher audio conversion/mixing/packing paths.
- **Risks**
  - Generated file is not ideal for manual edits; source-of-truth is `.orc`.
  - Behavior depends on ORC runtime availability and JIT correctness; fallback must remain equivalent.
  - Endianness and truncation semantics are encoded in many variants; mistakes propagate broadly.
- **Study notes**
  - For logic review, inspect `.orc` first; use `-dist.c` mainly for emitted behavior and fallback equivalence.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstaudiopack-dist.h`

- **Purpose**: Auto-generated declarations and shared typedef/macros for ORC audio pack kernels.
- **Important symbols**
  - Prototypes for all `audio_orc_*` functions in `-dist.c`.
  - ORC integer typedef guards and `ORC_RESTRICT`/`ORC_INTERNAL` portability macros.
- **Dependencies**
  - `glib.h`; C/C++ linkage guard.
- **Integration role**
  - Include point for callers needing these generated conversion kernels.
- **Risks**
  - Must stay in sync with generated C and `.orc`; manual divergence can break linkage.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst-libs/gst/audio/gstaudiopack.orc`

- **Purpose**: Human-editable ORC DSL source defining the audio pack/unpack/conversion kernels.
- **Important symbols/config**
  - Function definitions mirror generated C APIs (`audio_orc_unpack_*`, `audio_orc_pack_*`, etc.).
  - Declares typed inputs/outputs (`.dest`, `.source`, `.param`, `.temp`) and vector ops (`xorl`, `swapw/l/q`, `conv*`, `addssl`, `mulll`, `divd`, `muld`).
  - Encodes conversion constants (`0x80000000`, shift constants, `2147483648.0L`, LCG constants for random update).
- **Dependencies**
  - ORC toolchain for code generation (`gstaudiopack-dist.c/.h`).
- **Integration role**
  - Canonical maintainable spec for SIMD/JIT conversion kernels used by GStreamer audio internals.
- **Risks**
  - Semantic changes here regenerate many low-level paths; requires careful cross-platform validation.
  - Subtle numeric behavior (signed/unsigned mapping, saturation/rounding, endian swap) is easy to regress.
- **Study notes**
  - Best entry point for understanding/altering conversion behavior; regenerated outputs should not be hand-maintained.


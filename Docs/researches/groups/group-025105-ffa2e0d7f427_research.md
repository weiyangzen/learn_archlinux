## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/h265/0.h265`

- **Purpose**
  - Seed HEVC access unit for FLV multitrack tests; this file carries codec setup and first keyframe payload.
- **Important symbols/configuration**
  - Consumed via `H265_FILE` (`.../flv_test/h265/%d.h265`) and `H265_CAPS` in `tests/check/elements/flvmux.c`.
  - `H265_CAPS` is `video/x-h265, stream-format=hvc1, alignment=au, framerate=30/1, ...`.
  - Binary layout is length-prefixed (4-byte BE lengths), not Annex-B start codes.
  - Parsed units: `VPS(32)`, `SPS(33)`, `PPS(34)`, `PREFIX_SEI(39)`, `IDR_N_LP(20)`.
  - Contains embedded x265 encoder/options string inside SEI payload.
- **Dependencies**
  - Depends on mux/demux path accepting `hvc1` AU-aligned buffers (`eflvmux`/`flvdemux`).
  - Parameter-set bytes align with codec setup expected by `H265_CAPS` codec_data.
- **Integration role**
  - Used as first `multifilesrc` buffer for the H265 track (`mux.video_1`) in multitrack FLV tests.
  - Input/output buffers are compared byte-for-byte in pad probes after mux+demux.
- **Risks**
  - Any regeneration with different encoder/version/options changes bytes and breaks strict memcmp-based regression checks.
  - Format mismatch (`hvc1` vs byte-stream) would invalidate parsing in this test path.
- **Study notes**
  - Size: `6926` bytes; starts with `00 00 00 17` (first NAL length = 23).
  - Good reference sample for HEVC-in-FLV with in-band VPS/SPS/PPS + SEI + IDR.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/h265/1.h265`

- **Purpose**
  - Second HEVC sample AU for the same FLV H265 track sequence.
- **Important symbols/configuration**
  - One length-prefixed NAL unit (`len=3807`), NAL type `1` (`SLICE_TRAIL_R` per GStreamer H265 type enums).
  - Consumed under same `H265_FILE`/`H265_CAPS` configuration.
- **Dependencies**
  - Relies on prior setup from `0.h265` (parameter sets/keyframe already supplied in stream order).
- **Integration role**
  - Sequential `multifilesrc` frame used in `test_multiple_audio_and_video_tracks` and `test_multiple_video_tracks`.
  - Verified only as payload-preserving mux/demux data, not decoded video correctness.
- **Risks**
  - Reordering/removal can break realistic inter-frame sequence assumptions.
  - Standalone decode is unlikely without previous access units.
- **Study notes**
  - Size: `3811` bytes; first 4 bytes are NAL length (`0x00000edf`).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/h265/2.h265`

- **Purpose**
  - Third HEVC AU test vector in the same sequence.
- **Important symbols/configuration**
  - One length-prefixed NAL (`len=3713`), type `1` (`SLICE_TRAIL_R`).
  - Same `hvc1` + `alignment=au` contract as other files.
- **Dependencies**
  - Depends on stream context established by earlier files in numeric order.
- **Integration role**
  - Intermediate payload in H265 track for FLV mux/demux multitrack regression.
- **Risks**
  - Any byte change affects deterministic memcmp checks.
  - Using this asset in byte-stream tests would be incorrect without conversion.
- **Study notes**
  - Size: `3717` bytes; first 4 bytes are NAL length (`0x00000e81`).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/h265/3.h265`

- **Purpose**
  - Fourth HEVC AU sample for continued track flow.
- **Important symbols/configuration**
  - One length-prefixed NAL (`len=3507`), type `0` (`SLICE_TRAIL_N`).
- **Dependencies**
  - Same `H265_CAPS` path; assumes earlier frames exist.
- **Integration role**
  - Used as later `multifilesrc` buffer for H265 stream continuity through `eflvmux`/`flvdemux`.
- **Risks**
  - Sequence-sensitive sample; moving it can alter parser/mux behavior in subtle ways.
- **Study notes**
  - Size: `3511` bytes; first 4 bytes are NAL length (`0x00000db3`).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/files/flv_test/h265/4.h265`

- **Purpose**
  - Fifth/final HEVC AU in this FLV test vector set.
- **Important symbols/configuration**
  - One length-prefixed NAL (`len=3481`), type `0` (`SLICE_TRAIL_N`).
- **Dependencies**
  - Same caps/test harness path as `0..3.h265`; consumed by `%d` multifile sequence.
- **Integration role**
  - Terminal sample for H265 track in multitrack FLV regression pipelines.
- **Risks**
  - Deleting or renaming this file shortens stream and can change EOS timing/track validation outcomes.
- **Study notes**
  - Size: `3485` bytes; first 4 bytes are NAL length (`0x00000d99`).

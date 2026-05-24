# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mpegts/cm5000_hevc_1080i_colorbars.ts.media_info

Source group: `group-024127-791531244104`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mpegts/GH1_00094_1920x1280.MTS.media_info`

- **Purpose**: Golden `media_info` snapshot for an AVCHD-style MPEG-TS sample (`.MTS`) with detailed per-frame timing/checksum data enabled.
- **Important symbols/config**:
  - File-level: `frame-detection="1"`, `skip-parsers="0"`, `seekable="true"`, `duration="5512394259"`.
  - Container caps: `video/mpegts`, `packetsize=192` (not the more common 188-byte TS packet).
  - Video caps: H.264 AVC, `1920x1080`, `30000/1001`, `interlace-mode=mixed`, `coded-picture-structure=field`, `profile=high`, `level=4`.
  - Audio caps: AC-3, `48000 Hz`, `2 channels`, tagged `bitrate=192000`.
  - Extensive `<frame>` list with `checksum`, `pts`, `dts`, `running-time`, keyframe flags.
- **Dependencies**:
  - GStreamer MPEG-TS demux + H.264/AC-3 parser stack producing caps/tags/frame metadata.
  - Test harness that compares this serialized XML against current analyzer output.
- **Integration role**:
  - High-fidelity regression oracle for timestamping/reordering behavior (many video frames show `pts=18446744073709551615`, i.e. “unknown/invalid” sentinel) and keyframe cadence in interlaced H.264-in-TS.
  - Validates checksum stability for decoded frame identity at analyzer stage.
- **Risks**:
  - Very brittle to parser/timestamp policy changes; harmless internal changes can break snapshot diff.
  - Filename says `1920x1280` but caps report `1920x1080`; potential confusion in future triage.
  - Uses sentinel max-uint64 values for unknown times; consumers must not treat these as real timestamps.
- **Study notes**:
  - Keyframes appear at regular GOP intervals (e.g., IDs `0, 30, 60...`).
  - Audio frames are fixed `32,000,000 ns` duration (AC-3 frame cadence), useful for A/V sync sanity checks.

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mpegts/cm5000_hevc_1080i_colorbars.ts.media_info`

- **Purpose**: Golden metadata snapshot for HEVC + AAC in MPEG-TS, with quick scan mode (no per-frame enumeration).
- **Important symbols/config**:
  - File-level: `frame-detection="0"` (no `<frame>` entries), `duration="119994487185"`.
  - Container caps: `video/mpegts`, `packetsize=188`.
  - Video caps: H.265 (`video/x-h265`), `stream-format=hvc1`, `1920x1080`, `30000/1001`, `profile=main`, `tier=main`, `level=4`, `colorimetry=bt709`.
  - Audio caps: AAC ADTS (`audio/mpeg`, `mpegversion=2`, `profile=lc`, `48000 Hz`, stereo).
  - Tags include bitrate triplet (`bitrate`, `maximum-bitrate`, `minimum-bitrate`).
- **Dependencies**:
  - TS demux + H.265 parser + AAC parser metadata extraction.
- **Integration role**:
  - Coverage for HEVC-in-TS capability and tag propagation without expensive frame checks.
  - Confirms caps serialization for `hvc1` stream format and BT.709 colorimetry.
- **Risks**:
  - `frame-detection=0` means no timing/jitter/reorder verification.
  - Filename says `1080i`, but no explicit interlace field in caps here; test may not prove interlace handling.
  - Bitrate tag values may be interpreted differently by components (overall vs stream).
- **Study notes**:
  - This is a “fast metadata” fixture, complementary to detailed frame fixtures like the GH1 sample.

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mpegts/tron_en_ge_aac_h264.ts.media_info`

- **Purpose**: Golden metadata snapshot for H.264 video plus **two** AAC audio streams in MPEG-TS.
- **Important symbols/config**:
  - File-level: `frame-detection="0"`, `duration="45523848740"`.
  - Video caps: H.264 AVC, progressive, `688x320`, `25/1`, `profile=high`, `level=3`.
  - Two audio streams (`id=/00000042`, `/00000043`), both AAC-LC ADTS at `48000 Hz`, stereo.
  - Global tags summarize codecs but do not encode per-track language.
- **Dependencies**:
  - TS demux + H.264 parser + AAC parser; multi-elementary-stream program parsing.
- **Integration role**:
  - Regression coverage for multi-audio-track TS layouts (likely “en/ge” from filename) and stable stream discovery/order.
- **Risks**:
  - No frame-level data (`frame-detection=0`), so timing and keyframe behavior are untested here.
  - If tests assume language semantics from filename, that’s implicit and fragile since no language tag is present in this snapshot.
- **Study notes**:
  - Useful fixture for validating stream counting and caps equality when multiple AAC tracks share identical technical parameters.


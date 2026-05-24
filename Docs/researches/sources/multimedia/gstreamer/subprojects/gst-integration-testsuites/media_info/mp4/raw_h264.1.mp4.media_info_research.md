# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mp4/raw_h264.1.mp4.media_info

Source group: `group-024124-4fe60726f53f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mp4/raw_h264.0.mp4.media_info`

- **Purpose**
  - Golden media-info snapshot for a 10s MP4 with H.264 video + PCM audio, with `frame-detection="1"` enabled.
  - Serves as a detailed regression oracle (caps, segment timing, per-frame timing, checksums, tags).

- **Important symbols/config**
  - File-level: `duration="10000000000"`, `seekable="true"`, `skip-parsers="0"`.
  - Video caps: `video/x-h264`, `stream-format=avc`, `alignment=au`, `profile=high`, `level=2`, `320x240`, `30/1`, `codec_data=...`.
  - Video timeline: nontrivial PTS/DTS reordering (B-frame pattern), first segment starts at `66666666` ns (not zero), per-frame `checksum`.
  - Audio caps: `audio/x-raw`, `S16LE`, `44100`, `1ch`; frame durations alternate `23219954/23219955` ns, consistent with 44.1kHz chunking.
  - Sentinel values: frequent `18446744073709551615` for unknown/unset duration/offset fields.

- **Dependencies**
  - Depends on stable GStreamer caps/tag serialization, demux/parser behavior, and timestamp math in ns.
  - Implies frame extraction/checksum pipeline consistency for both video and audio streams.

- **Integration role**
  - High-fidelity baseline used to catch regressions in MP4 demuxing, H.264 AU ordering, timestamp handling, and raw-audio packetization.

- **Risks**
  - Very brittle: any parser/tag formatting change, timestamp rounding change, or checksum algo/output change can fail tests.
  - Large per-frame lists are costly to review/maintain.
  - Non-zero video segment start can be misread as bug if edit-list behavior is not understood.

- **Study notes**
  - Compare this with `raw_h264.1` to isolate effect of `frame-detection`.
  - PTS/DTS deltas are useful for studying H.264 reordering expectations in containerized AVC streams.

---

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mp4/raw_h264.1.mp4.media_info`

- **Purpose**
  - Companion snapshot of similar MP4 content but with `frame-detection="0"`; intentionally metadata-only (no per-frame dump).

- **Important symbols/config**
  - Same core stream caps as `.0` (H.264 AVC video + PCM audio).
  - `segments` blocks are empty for both streams; no `<frame>` entries.
  - Tags still include stream/container codec and bitrate metadata.
  - Video bitrate tag differs from `.0` (`1474665` vs much lower in `.0`), showing this file is not just a truncated textual variant.

- **Dependencies**
  - Depends mainly on container/stream discovery path, not frame-walk path.
  - Sensitive to tag extraction and caps negotiation output stability.

- **Integration role**
  - Lightweight baseline for discovery-only mode; verifies that disabling frame detection still yields correct caps/tags.

- **Risks**
  - Lower coverage: cannot catch frame timing/order/checksum regressions.
  - Easy to overinterpret as equivalent to `.0`; it validates a different pipeline depth.

- **Study notes**
  - Use `.0` and `.1` as an A/B pair for testing frame-detection code paths and runtime/perf tradeoffs.

---

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mp4/raw_video.mov.media_info`

- **Purpose**
  - Golden snapshot for a 3.333s QuickTime/MOV file carrying uncompressed packed YUV video (no audio).

- **Important symbols/config**
  - File-level: `duration="3333000000"`, `frame-detection="1"`.
  - Video caps: `video/x-raw`, `format=UYVY`, `320x240`, `30/1`, `colorimetry=bt601`.
  - Frame table: 100 frames, all `is-keyframe="true"`, mostly 33.333ms durations with expected 30fps rounding pattern; final frame `33000000` ns.
  - Stream/container tags report high bitrate (`36867725`) and codec `"Uncompressed packed YUV 4:2:2"`.

- **Dependencies**
  - Depends on raw-video caps correctness (`UYVY`, colorimetry) and deterministic frame checksum generation.
  - Relies on MOV container parsing and timestamp normalization.

- **Integration role**
  - Baseline for uncompressed video path (non-H.264), ensuring raw pixel-format handling and timing are stable.

- **Risks**
  - Raw checksum baselines can break with any pixel-format/colorimetry interpretation change.
  - Sentinel DTS/offset values (`184467...`) require callers/tests to treat as unknown, not literal timestamps/positions.

- **Study notes**
  - Useful contrast to H.264 fixtures: no reorder complexity, all keyframes, straightforward frame cadence.
  - Good file to validate raw path before debugging compressed-stream timing issues.


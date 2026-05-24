# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mp4/fragmented_nonseekable_sink.mp4.media_info

Source group: `group-024122-31e87f2f6576`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mp4/aac.media_info.skipped`
- **Purpose**: Golden media-info snapshot for an MP4 containing only AAC-LC audio (`mpegversion=4`, `stream-format=raw`) with per-frame checksums/timing.
- **Important symbols/config**: `duration=626666666`, `frame-detection=1`, `skip-parsers=0`, `seekable=true`; single audio stream; segment uses `format=3` (time), `stop=626666666`; many `offset/offset-end` fields are `18446744073709551615` (unknown/sentinel); tags include codec, bitrate `112649`, description, container format `ISO MP4/M4A`.
- **Dependencies**: MP4 demuxing (`video/quicktime, variant=iso`), AAC caps parsing, frame-detection/checksum generation in the integration test toolchain.
- **Integration role**: Regression baseline for AAC metadata/caps, timestamp progression, and checksum stability.
- **Risks**: Absolute `uri=file:///var/home/...` is host-specific; embedded `datetime=2025-08-26...` can create churn if regenerated; sentinel offsets can be misread as real positions.
- **Study notes**: The `.skipped` suffix likely marks this artifact as excluded/conditional in some test flows; verify harness behavior before using it as an active assertion source.

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mp4/fragmented_nonseekable_sink.mp4.media_info`
- **Purpose**: Golden snapshot for fragmented MP4 (`container-format="ISO fMP4"`) with H.264 video only, validating decode-order/presentation-order behavior.
- **Important symbols/config**: `duration=2000000000`, `frame-detection=1`; stream caps show H.264 High@L2, 320x240, 30fps; segment has open-ended `stop/duration=184467...`; frame `id=0` is keyframe, rest non-key, with many `pts != dts` (B-frame reordering); offsets increase through file.
- **Dependencies**: fMP4 parser, H.264 parser (`alignment=au`, `stream-format=avc`), timestamp/reorder handling, checksum engine.
- **Integration role**: Protects against regressions in fragmented MP4 timeline handling and H.264 PTS/DTS mapping.
- **Risks**: Very long frame list is brittle/noisy in diffs; unknown `offset-end` sentinel everywhere; “nonseekable_sink” filename vs `seekable=true` metadata can confuse assumptions if test intent is inferred only from name.
- **Study notes**: Good reference when debugging timestamp-order bugs: check early frames where PTS jumps ahead of DTS.

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mp4/mp3_h264.0.mp4.media_info`
- **Purpose**: Full frame-detected baseline for MP4/Quicktime file containing both H.264 video and MP3 audio.
- **Important symbols/config**: `duration=10031000000`, `frame-detection=1`; video stream H.264 High@L2 (320x240@30), audio stream MP3 mono 44.1kHz; both streams include populated `<segments>` and extensive `<frame>` lists with checksums; file-level tags combine audio/video/container metadata.
- **Dependencies**: Quicktime/MP4 demuxing, H.264 parser, MP3 parser, per-stream frame detection and checksum generation.
- **Integration role**: Main regression fixture for dual-stream sync/caps correctness and frame-level determinism across audio+video.
- **Risks**: Extremely large golden output amplifies nondeterministic drift (timestamps/bitrate rounding/checksum changes); file-level `bitrate` field may appear to reflect video track ID, so consumers must not over-interpret aggregate semantics.
- **Study notes**: Compare with `mp3_h264.1` to understand how disabling frame detection changes artifact shape and apparent bitrate reporting.

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/media_info/mp4/mp3_h264.1.mp4.media_info`
- **Purpose**: Metadata-only variant of the same MP3+H.264 asset shape, with frame extraction disabled.
- **Important symbols/config**: `frame-detection=0`; both streams keep caps and tags but `<segments>` are empty and no `<frame>` entries exist; file-level tags still include codec/container/bitrate/date metadata.
- **Dependencies**: Discovery/caps/tag extraction path only (no frame checksum/timing walk).
- **Integration role**: Baseline for “lightweight” media-info mode; validates that caps/tags remain available when frame-level analysis is off.
- **Risks**: No frame/segment timing assertions means weaker protection for A/V sync or parser regressions; bitrate values differ sharply from `.0`, so comparisons must account for mode differences.
- **Study notes**: Treat `.0` and `.1` as paired fixtures testing two operating modes (`frame-detection` on vs off), not equivalent expected outputs.


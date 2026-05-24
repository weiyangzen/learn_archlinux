# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/scenarios/check_reverse_source/flow-expectations/log-videosrcbin-src-expected

Source group: `group-024108-75930bb749ad`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/scenarios/check_reverse_source/flow-expectations/log-audiosink-sink-expected`
- **Purpose**: Golden sink-side event/buffer trace for audio in `check_reverse_source`; validates what reaches the audio sink during reverse-source handling.
- **Key symbols/config**:
  - `stream-start` with `GST_STREAM_FLAG_NONE`.
  - Raw audio caps: `S32LE`, 2 channels, interleaved, `44100 Hz`.
  - Primary TIME segment: `start=0`, `stop=1.0s`, `flags=0x01`.
  - 100 audio buffers at `10 ms` each (`pts 0.000 .. 0.990`), then a 1 ns tail segment/buffer (`flags=gap`) and explicit `GstEventGap`.
- **Dependencies**: GStreamer event model (`stream-start/caps/segment/gap/eos`), timestamped buffer scheduling, sink-side gap handling.
- **Integration role**: Confirms downstream sink receives a continuous 1-second timeline plus explicit end-padding/gap semantics before EOS.
- **Risks**:
  - Nanosecond tail (`1 ns`) and `gap` timing (`timestamp=1000022675`) can be sensitive to clock/rounding differences.
  - Strict textual expectation can be brittle across plugin/runtime timing variations.
- **Study notes**: This file encodes **output cadence expectations** (10 ms packetization) more than payload content.

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/scenarios/check_reverse_source/flow-expectations/log-audiosrcbin-src-expected`
- **Purpose**: Golden source-bin-side control-flow trace for audio when reverse playback/seek is engaged.
- **Key symbols/config**:
  - Initial open segment (`stop=none`), then `flush-start`/`flush-stop(reset-time=true)`.
  - Reverse TIME segment with `rate=-1.0`, bounded to `0..1.0s`, `position=1.0s`, `flags=0x01`.
  - Stream tag includes `description="audiotest wave"`.
  - Ends with EOS; no buffers listed.
- **Dependencies**: Source-bin seek/flush behavior, reverse segment semantics, tag propagation.
- **Integration role**: Verifies reverse transition signaling at source boundary (control events), not decoded/rendered data flow.
- **Risks**:
  - Missing/extra tag events or different tag ordering can fail strict comparisons.
  - Reverse-seek event ordering is often implementation-sensitive.
- **Study notes**: Treat this as a **state-transition oracle** (forward-open -> flush -> reverse segment -> EOS).

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/scenarios/check_reverse_source/flow-expectations/log-videosink-sink-expected`
- **Purpose**: Golden sink-side video trace for the same reverse-source scenario.
- **Key symbols/config**:
  - Initial caps: `I420`, `1280x720`, `30/1`, `bt709`.
  - 30 frames over first second with `GstVideoMeta`; frame durations alternate `33,333,333/33,333,334 ns` (30 fps rounding).
  - Caps renegotiation at 1.0s to `bt601`, then 1 ns segment + 1 ns buffer, then EOS.
- **Dependencies**: Video caps negotiation, framerate timestamping, `GstVideoMeta` presence, sink segment handling.
- **Integration role**: Checks rendered-frame timeline continuity plus late-stage renegotiation and terminal micro-segment behavior.
- **Risks**:
  - Colorimetry change (`bt709 -> bt601`) may vary by converter path/platform.
  - Fractional frame-duration rounding can differ slightly and cause fragile diffs.
- **Study notes**: This is a **timing + renegotiation** expectation file, not a pixel-content oracle.

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/scenarios/check_reverse_source/flow-expectations/log-videosrcbin-src-expected`
- **Purpose**: Golden source-bin-side control-flow trace for video reverse-source behavior.
- **Key symbols/config**:
  - Source caps: `AYUV`, progressive, mono multiview, `1280x720`, `30/1`.
  - Initial open segment (`stop=none`), then `flush-start`/`flush-stop(reset-time=true)`.
  - Reverse segment: `rate=-1.0`, bounded `0..1.0s`, `position=1.0s`, `flags=0x01`.
  - EOS; no buffers listed.
- **Dependencies**: Video source-bin seek/reset semantics and event sequencing.
- **Integration role**: Source-side companion to sink logs; validates reverse seek control plane before downstream conversion/render.
- **Risks**:
  - Event-order strictness (especially around flush/segment) can make tests flaky across minor pipeline behavior changes.
- **Study notes**: Compare against sink logs to understand division of responsibility: **srcbin emits control events; sink logs expose actual timed media buffers**.


# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/rtp/h264/payloader_nego_profile/flow-expectations/log-pay-sink-expected

Source group: `group-024198-1756b519d4e4`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `log-pay-sink-expected` (payloader sink expected flow)
- **Purpose**: Defines expected upstream-facing event flow at the H.264 payloader sink in a validate test. It asserts pre-payload caps and stream lifecycle (`stream-start` → `caps` → `eos`).
- **Important symbols/configuration**:
  - `video/x-h264`
  - `profile=constrained-baseline`, `level=4`
  - `stream-format=avc`
  - `framerate=30/1`, `width=320`, `height=240`
  - `group-id=1` on `GstEventStreamStart`
- **Dependencies**: Relies on GStreamer event/caps semantics (`GstEventStreamStart`, caps event ordering) and H.264 caps fields expected from upstream encoder/parser.
- **Integration role**: Serves as an assertion fixture for negotiation input into RTP payloader profile handling; confirms the payloader receives constrained-baseline AVC input with stable timing/dimensions.
- **Risks / fragility**:
  - Strict string/value matching (e.g., `profile`, `level`, `stream-format`) may fail with benign upstream representation changes.
  - `group-id` and exact event ordering assumptions can break under pipeline/test harness changes.
- **Study notes**:
  - Compare this sink profile/level to src-side RTP mapping (`profile-level-id`) to verify negotiation transformation logic.
  - `avc` + constrained-baseline is key context for expected RTP fmtp output.

### `log-pay-src-expected` (payloader source expected flow)
- **Purpose**: Defines expected downstream RTP caps after H.264 payloader processing, validating payload-side negotiation results and stream termination.
- **Important symbols/configuration**:
  - `application/x-rtp`
  - `encoding-name=H264`, `media=video`, `clock-rate=90000`, `payload=96`
  - `packetization-mode=1`
  - `profile=constrained-baseline`
  - `profile-level-id=42c028`
  - `a-framerate=30`
- **Dependencies**: Depends on RTP payloader caps generation rules for H.264 (notably fmtp/profile mapping) and validate framework’s event comparison.
- **Integration role**: Confirms sink-side H.264 caps are translated into correct RTP signaling for downstream receivers/SDP interoperability.
- **Risks / fragility**:
  - Dynamic payload type assumptions (`96`) may vary in other contexts.
  - `profile-level-id` exact value is sensitive to profile/constraint/level derivation logic changes.
  - `a-framerate` as string formatting may differ across versions/elements.
- **Study notes**:
  - `42c028` appears consistent with constrained-baseline signaling plus level mapping from sink caps (`level=4`); useful checkpoint when auditing negotiation regressions.
  - Pairwise diff with sink expectations is the fastest way to localize failures (input caps issue vs payloader RTP caps synthesis).


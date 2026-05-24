# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/rtp/h264/payloader_fail_nego_force_profile.validatetest

Source group: `group-024197-12fc560f15f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/rtp/h264/payloader_fail_nego_force_profile.validatetest`

- **Purpose**
  - Negative negotiation test: verifies `rtph264pay` pipeline fails when upstream caps force `profile=baseline` but downstream RTP filter requires `profile=constrained-baseline`.
  - Confirms failure is surfaced as a validate-critical `runtime::not-negotiated` issue with profile-intersection detail.

- **Important symbols/configuration**
  - `args` pipeline:
    - `videotestsrc num-buffers=1 ! x264enc ! h264parse`
    - Forced caps before payloader: `video/x-h264,level=4,profile=baseline`
    - Payloader and sink filter: `rtph264pay name=pay ! application/x-rtp,profile=constrained-baseline ! fakesink`
  - `expected-issues`:
    - `level=critical`
    - `issue-id=runtime::not-negotiated`
    - `details` regex matching profile field intersection failure.

- **Dependencies**
  - GStreamer elements: `videotestsrc`, `x264enc`, `h264parse`, `rtph264pay`, `fakesink`.
  - Validate framework issue matcher (regex-based `details`).

- **Integration role**
  - Guards negotiation correctness in RTP/H.264 payloader path.
  - Complements positive negotiation coverage by asserting incompatible profile constraints are rejected, not silently coerced.

- **Risks**
  - Fragile to message wording changes in negotiated-error text (regex may need updates).
  - Profile semantics changes in encoder/parser/payloader caps behavior could flip expected outcome.
  - Relies on x264 behavior and availability.

- **Study notes**
  - This test encodes a strict caps-intersection contract: `baseline` and `constrained-baseline` are treated as non-intersecting in this path.
  - Useful reference when diagnosing `not-negotiated` failures involving H.264 `profile` fields.

---

### `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/rtp/h264/payloader_nego_profile.validatetest`

- **Purpose**
  - Positive negotiation/propagation test: ensures `rtph264pay` negotiates to `constrained-baseline` when downstream RTP caps request it, without forcing upstream profile in the test pipeline.
  - Captures sink/src pad caps via `validateflow` for regression checking.

- **Important symbols/configuration**
  - `args` pipeline:
    - `videotestsrc num-buffers=1 ! x264enc ! h264parse`
    - Upstream caps only constrain level: `video/x-h264,level=4`
    - Downstream filter requires `application/x-rtp,profile=constrained-baseline`
  - `configs`:
    - `validateflow` on `pay:sink` logging `caps={framerate,height,level,profile,stream-format,width}`
    - `validateflow` on `pay:src` logging `caps={a-framerate,clock-rate,encoding-name,media,packetization-mode,payload,profile,profile-level-id}`
    - `ignored-event-types={tag, segment}` to reduce non-essential variability.
  - Related expectation snapshots (`payloader_nego_profile/flow-expectations`):
    - Sink caps include `profile=constrained-baseline`, `stream-format=avc`.
    - Src RTP caps include `profile=constrained-baseline`, `profile-level-id=42c028`, `packetization-mode=1`, `payload=96`.

- **Dependencies**
  - Same core GStreamer chain as above plus validate flow logging/snapshot comparison.
  - Companion expectation files under `payloader_nego_profile/flow-expectations/`.

- **Integration role**
  - Golden-path counterpart to the failure test.
  - Verifies caps mapping from H.264 elementary stream to RTP signaling (`profile` and `profile-level-id`) at payloader boundaries.

- **Risks**
  - Snapshot brittleness: deterministic fields like payload type, derived `profile-level-id`, or stream-format behavior can vary with plugin changes.
  - Encoder/parser default shifts may alter expected sink caps and break flow expectations.

- **Study notes**
  - Together with the failure case, forms a tight pair: one test enforces rejection of incompatible explicit profile forcing; this one validates successful negotiation and accurate RTP caps export when only downstream profile is constrained.
  - The logged-field selections document which caps keys are considered contractually important for this integration point.


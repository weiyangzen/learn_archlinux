# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/mp4/prores_s8.mov.reverse_playback/flow-expectations/log-audio-fakesink-sink-expected

Source group: `group-024174-4f786a0b80f8`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/mp4/prores_s8.mov.reverse_playback/flow-expectations/log-audio-fakesink-sink-expected`

- **Purpose**
  - Golden sink-flow log for audio during reverse playback validation of `prores_s8.mov`.
  - Confirms event ordering and timestamp progression expected by `gst-validate`-style flow checks.

- **Important symbols/configuration in content**
  - Two `event segment` entries:
    - Initial forward segment (`rate` omitted/default positive).
    - Reverse segment (`rate=-1.000000`, flag set) that switches playback direction.
  - `buffer` fields used as assertions: `pts`, `dur`, `flags=discont`.
  - `event eos` marks required stream termination.
  - Reverse audio buffers step backward from `pts=9.6s` to `0.0s` in ~`0.533333s` intervals (coarse audio chunk cadence).

- **Dependencies**
  - Depends on deterministic sink logging format (`event ...`, `buffer ...` textual schema).
  - Depends on demux/decoder/seek behavior producing stable reverse-timestamped audio chunks.
  - Coupled to 10s segment boundaries (`stop=0:00:10.000000000`).

- **Integration role**
  - Acts as expected-output fixture for automated comparison against runtime fakesink logs in reverse-playback integration tests.

- **Risks**
  - Fragile to tiny timestamp rounding differences.
  - Reverse audio chunking strategy may vary across decoder changes, causing false failures.
  - `discont` handling changes can invalidate fixture without true user-visible regression.

- **Study notes**
  - The test intentionally includes an initial forward buffer before reverse segment switch; likely validating seek/resegment transition behavior.
  - Audio granularity is much coarser than video (fewer buffers), so A/V reverse synchronization assumptions should be reviewed in paired fixtures.

---

## FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/mp4/prores_s8.mov.reverse_playback/flow-expectations/log-video-fakesink-sink-expected`

- **Purpose**
  - Golden sink-flow log for video reverse playback of the same asset; verifies dense frame-level reverse ordering.

- **Important symbols/configuration in content**
  - Same segment pattern as audio:
    - Initial forward segment + first buffer at `0`.
    - Reverse segment with `rate=-1.0` and flag set.
  - Per-buffer assertions include both `dts` and `pts` (equal throughout), `dur≈0.033333s`, and frequent `flags=discont`.
  - Reverse frame sequence descends from `9.966666666s` to `0.0s` in ~`1/30s` steps (about 300 frames for 10s content).
  - Ends with `event eos`.

- **Dependencies**
  - Depends on stable reverse frame emission order and timestamp math at ~30fps cadence.
  - Depends on fakesink/logging infrastructure preserving exact textual timestamp precision.

- **Integration role**
  - Primary oracle for frame-accurate reverse video playback behavior in the integration testsuite.
  - Complements the audio fixture to validate full pipeline reverse-seek behavior.

- **Risks**
  - Extremely brittle fixture size and precision: minor scheduler/rounding/decoder changes can produce large diffs.
  - Persistent `discont` on many/all reverse buffers may be implementation-specific and could change with upstream seek/discont policy.
  - Any fps interpretation change (e.g., timebase rounding) will cascade across the entire expected log.

- **Study notes**
  - `dts==pts` suggests intra-coded or decode-order-equals-display-order behavior for this stream in this test path.
  - If this test flakes, first inspect segment transition and first few reverse frames; global mismatch often originates there.


# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/fakevideodec/simple/flow-expectations/log-dec-sink-expected

Source group: `group-024891-bb15c97769aa`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/fakevideodec/simple/flow-expectations/log-dec-sink-expected`

- **Purpose**: Golden expected event/buffer trace for the decoder *sink-side* validation log in the `fakevideodec/simple` flow test.
- **Important symbols/config**:
  - `event caps`: `video/x-raw`, `format=RGBA`, `320x240`, `framerate=30/1`, progressive, mono multiview, PAR `1/1`.
  - `event segment`: TIME segment starting at `0`, open-ended stop.
  - `buffer` sequence: `content-id=0..4`, monotonic PTS in ~33.333 ms steps, first buffer marked `flags=discont`.
  - Terminal `event eos`.
- **Dependencies**:
  - Depends on GStreamer validate flow-log matching behavior and stable serialization of caps/segment/buffer fields.
  - Coupled to fake decoder output cadence (5 frames at 30 fps timing).
- **Integration role**:
  - Acts as assertion data to verify downstream-observed stream continuity, timestamps, and EOS emission for the simple fake video decode path.
- **Risks**:
  - Fragile to harmless metadata/caps changes (field additions/order differences).
  - Timing precision edge (`0.033333333` vs `0.033333334`) can cause strict-text mismatch if generation changes.
- **Study notes**:
  - Sink expected caps are leaner than src expected caps (notably no `colorimetry`/`multiview-flags` here).
  - `discont` only on first frame indicates expected stream start discontinuity semantics.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/fakevideodec/simple/flow-expectations/log-dec-src-expected`

- **Purpose**: Golden expected event/buffer trace for the decoder *source-side* validation log in the same simple fakevideodec test.
- **Important symbols/config**:
  - `event caps`: same core raw video format/timing/geometry as sink file, plus `colorimetry=sRGB` and explicit `multiview-flags=(... )0:ffffffff:...`.
  - `event segment`: TIME, start/base/time all zero, no stop.
  - `buffer` sequence: identical 5-frame pattern (`content-id=0..4`, monotonic PTS, first `discont`).
  - Terminal `event eos`.
- **Dependencies**:
  - Depends on decoder src pad caps negotiation details and validate log string formatting for complex enum/flag fields.
  - Shared dependency on deterministic buffer timestamp generation in fakevideodec test path.
- **Integration role**:
  - Verifies source-pad advertised caps enrichment and frame timing before downstream elements potentially normalize/strip metadata.
- **Risks**:
  - High brittleness for caps flag string representation (`multiview-flags` textual form may vary across versions/build options).
  - Any decoder-side caps default change (e.g., colorimetry policy) will break expectation even if playback remains correct.
- **Study notes**:
  - Key comparison point vs sink expectation: src includes richer caps metadata; buffers/events otherwise align exactly.
  - Good file for detecting negotiation regressions, less ideal for tolerant behavior-based validation.


# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/scenarios/input_audio_channels_reorder/flow-expectations/log-audiosink-sink-expected

Source group: `group-024111-7c85d2e888f0`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/ges/scenarios/input_audio_channels_reorder/flow-expectations/log-audiosink-sink-expected`

- **Purpose:** Golden-output fixture for an integration scenario validating audio channel reordering behavior by comparing logged sink events and first-buffer checksums across multiple channel-order modes.
- **Important symbols/configuration:**  
  - `CHECKPOINT` labels: `default`, `SMPTE`, `CINE`, `AC3`, `AAC`, `MONO`, `ALTERNATE`.  
  - Repeated stream metadata per checkpoint: `audio/x-raw`, `channels=2`, `channel-mask=0x3`, `format=F32LE`, `layout=interleaved`, `rate=48000`.  
  - Segment is fixed: `TIME`, `start=0`, `stop=30s`, first buffer `dur=10ms`, `pts=0`.  
  - Validation key is `buffer: checksum=...` (per-order expected digest).
- **Dependencies:** Relies on GStreamer event/caps/segment semantics and a test harness that logs sink flow and matches against this expected text (including checksums).
- **Integration role:** Acts as a deterministic oracle in `gst-integration-testsuites/ges` for `input_audio_channels_reorder`; test passes when runtime log matches this fixture.
- **Risks:**  
  - Textual golden files are brittle to harmless logging/caps formatting changes.  
  - Checksum-based validation depends on exact sample generation; upstream DSP/formatting tweaks can cause fixture churn.  
  - Only a very short buffer window (`10ms`) is asserted, so some longer-duration reorder issues may escape.
- **Study notes:**  
  - `default` and `SMPTE` share checksum (`a846...`), implying identical output for this 2-channel case.  
  - `CINE/AC3/AAC/MONO/ALTERNATE` all differ, showing order mode materially changes produced sample ordering/content even with constant caps.


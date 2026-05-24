# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/baseparse/single_seek/flow-expectations/log-parser-src-expected

Source group: `group-024143-ea77e9e946e7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/baseparse/single_seek/flow-expectations/log-parser-src-expected`

**Purpose**
- Golden expectation log for a `gst-validate` integration test (`baseparse/single_seek`).
- Encodes the exact expected downstream flow at parser source: `SEGMENT` events and `BUFFER` metadata/timestamps after a single seek scenario.

**Important symbols / configuration in this fixture**
- `event segment` lines:
  - `format=TIME` indicates time-based segmenting.
  - First segment starts at `0:00:00.066000000` with `stop=none`.
  - Second segment has `flags=0x01` (segment update/reset behavior in this test path), `start=0:00:00.099333336`, `stop=0:00:02.566000000`, and `time/base/position` fields reflecting post-seek timeline mapping.
- `buffer` lines:
  - First two buffers repeat `pts=0:00:00.066000000`, `dur=33.333333 ms`, flags `discont marker header`, with `meta=GstVideoSEIUserDataUnregisteredMeta`.
  - Third buffer advances to `pts=0:00:00.166000000`, flags `marker delta-unit`.
- These fields are effectively the assertion surface: ordering, timestamps, durations, flags, and metadata presence.

**Dependencies**
- Consumed by GStreamer validate test tooling that parses flow-expectation files.
- Implicitly depends on deterministic behavior from:
  - `baseparse` seek/segment handling,
  - parser output flagging (`discont`, `delta-unit`, etc.),
  - metadata propagation (`GstVideoSEIUserDataUnregisteredMeta`).

**Integration role**
- Serves as a regression oracle for parser behavior around single-seek handling.
- Verifies both control-plane events (segments) and data-plane buffers (PTS/duration/flags/meta) at parser source.

**Risks / fragility**
- Highly brittle to intentional pipeline/parser behavior changes (timestamp rounding, segment math, flag semantics, metadata handling).
- Even minor codec/parser timing differences can cause false failures.
- Duplicate PTS buffer entries are intentional here; misreading them as an error can lead to incorrect test edits.

**Study notes**
- Read this as a strict sequence contract, not a human narrative log.
- Focus review on:
  - segment transition correctness after seek,
  - first-buffer discontinuity/header expectations,
  - metadata retention on initial access-unit(s),
  - monotonic timeline recovery after duplicated/discont output.


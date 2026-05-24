# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/playbin/check_active_stream.validatetest

Source group: `group-024194-d0932821cb88`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/playbin/check_active_stream.validatetest`

**Purpose**
- Defines a GstValidate scenario to verify `playbin` selects the expected active streams (`current-video=0`, `current-audio=0`) when both one video and one audio stream are present.

**Important symbols / configuration**
- `meta`:
  - `handles-states=true`: scenario controls state transitions.
  - `ignore-eos=true`: avoids EOS ending the scenario too early.
  - `args`: launches `playbin` as:
    - `uri=testbin://video,num-buffers=1+audio,num-buffers=1`
    - `video-sink=fakesink`, `audio-sink=fakesink`
    - `name=pb` (used by property checks).
- Actions:
  - `pause`
  - `check-property` on `pb.current-video == 0`
  - `check-property` on `pb.current-audio == 0`
  - `stop`

**Dependencies**
- GstValidate test runner/scenario engine.
- `playbin` element and its stream-selection properties.
- `testbin://` source support (synthetic media URI handling).
- `fakesink` elements to avoid real output devices.

**Integration role**
- Part of integration tests for `playbin` behavior.
- Provides a low-overhead, deterministic stream-selection check (single buffer, fake sinks) that can run in CI without hardware/media files.

**Risks / fragility**
- Relies on default stream indexing semantics (`0` as active); behavior changes in stream-selection logic could break expectations.
- Depends on availability/registration of `testbin://`; missing plugin/support causes setup failure.
- `ignore-eos=true` masks EOS-driven timing paths, so EOS-related regressions are not covered here.

**Study notes**
- This is a minimal “active-stream sanity” test, not a full playback correctness test.
- Good companion tests would vary stream count, dynamic stream switching, and non-default selected stream indices.


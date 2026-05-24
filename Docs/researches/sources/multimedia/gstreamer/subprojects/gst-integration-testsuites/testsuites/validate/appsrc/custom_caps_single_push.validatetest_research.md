# Research: sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/appsrc/custom_caps_single_push.validatetest

Source group: `group-024138-ccdf4b493994`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/appsrc/custom_caps_single_push.validatetest`

**Purpose**
- Defines a GstValidate scenario that pushes one MP4 file through `appsrc` into `fakesink`, but with intentionally custom/nonstandard caps (`video/foo`).
- Likely exercises how `appsrc` behaves when caller-provided caps do not match normal downstream media typing.

**Important symbols / configuration**
- `set-globals`: sets `media_dir` relative to `test_dir`.
- `meta`:
  - `seek=false`: test is non-seek workflow.
  - `handles-states=false`: framework manages pipeline states.
  - `args="appsrc ! fakesink async=false"`: minimal pipeline, no parser/demux/decoder.
  - `configs=[validateflow, pad=fakesink0:sink, record-buffers=true]`: records sink-pad flow/buffers for validation.
- `appsrc-push`:
  - `target-element-name=appsrc0`
  - `file-name=.../raw_h264.0.mp4`
  - `caps=(GstCaps)"video/foo, variant=\"test-custom\""`: explicit custom caps override.
- `appsrc-eos`: explicit EOS after push.

**Dependencies**
- GstValidate test runner and scenario action handlers (`set-globals`, `appsrc-push`, `appsrc-eos`, `validateflow`).
- GStreamer elements: `appsrc`, `fakesink`.
- Media fixture: `media/defaults/mp4/raw_h264.0.mp4`.

**Integration role**
- Serves as a negative/edge integration test around caps negotiation and buffer flow recording with `appsrc`.
- Complements normal `appsrc` push tests by isolating caps behavior in a stripped-down pipeline.

**Risks / caveats**
- Uses a real MP4 file while declaring unrelated caps; this can mask where incompatibility should fail (source vs sink expectations).
- Since downstream is only `fakesink`, many format issues won’t be decoded/validated semantically.
- Path-relative fixture dependency can break if test layout changes.

**Study notes**
- Compare outcome against `single_push.validatetest` to isolate the impact of custom caps.
- Check validateflow buffer records to confirm whether buffers still flow despite caps mismatch.

---

## `sources/multimedia/gstreamer/subprojects/gst-integration-testsuites/testsuites/validate/appsrc/single_push.validatetest`

**Purpose**
- Baseline GstValidate scenario for pushing one MP4 file via `appsrc` into a demuxing pipeline with separate video/audio branches.
- Validates simple appsrc-driven ingest and downstream type routing.

**Important symbols / configuration**
- `set-globals`: same `media_dir` setup.
- `meta`:
  - `seek=false`, `handles-states=false`.
  - `args` pipeline:  
    `appsrc ! qtdemux name=demux ! video/x-h264 ! fakesink async=false demux. ! audio/x-raw ! fakesink async=false`
  - `configs=[validateflow, pad=fakesink0:sink, record-buffers=true]`: captures flow at first sink pad.
- `appsrc-push`:
  - pushes `raw_h264.0.mp4` into `appsrc0`.
- No explicit `appsrc-eos` line in this file snippet.

**Dependencies**
- GStreamer elements: `appsrc`, `qtdemux`, two `fakesink`s.
- Caps filters: `video/x-h264`, `audio/x-raw`.
- GstValidate flow recorder and media fixture file.

**Integration role**
- Acts as a reference “normal path” appsrc integration test with container demux and branched outputs.
- Provides comparand for custom-caps or error-path scenarios.

**Risks / caveats**
- Validateflow records only `fakesink0:sink`; second branch (`audio`) may not be equally asserted here.
- Absence of explicit EOS action may rely on framework/file-end behavior, which can hide EOS handling regressions.
- Hardcoded caps filters assume fixture streams match expected demux output types.

**Study notes**
- Useful anchor test for checking whether failures in other appsrc tests are due to caps manipulation vs core push mechanics.
- If extending coverage, add assertions on second sink branch and explicit EOS behavior.


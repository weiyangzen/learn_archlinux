# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/fakevideodec/encoded.validatetest

Source group: `group-024889-6939fbd88406`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/fakevideodec/encoded.validatetest`

### Purpose
Validates `fakevideodec` in **encoded-video input** mode (H.264 caps via `appsrc`), checking that sink/src pad flow stays consistent through decode path.

### Important symbols/config
- `meta.handles-states=true`: test harness manages pipeline state transitions explicitly.
- Pipeline:
  - `appsrc name=src format=time ! fakevideodec name=dec ! videoconvert ! $(videosink)`
- `validateflow` applied on both `dec:sink` and `dec:src`:
  - `buffers-checksum=as-id`
  - `ignored-event-types={ tag, stream-start }`
- `foreach i=[0,20]` + `appsrc-push`:
  - pushes 21 buffers with `fill-mode=counter`
  - `pts="$(i)/20"`, `duration=1.0`, `size=8`
  - caps: `video/x-h264, framerate=20/1, width=640, height=480, parsed=true`
- Ends with `appsrc-eos` then `play`.

### Dependencies
- GStreamer validate test DSL/actions (`meta`, `foreach`, `appsrc-push`, `validateflow`).
- Elements: `appsrc`, `fakevideodec`, `videoconvert`, runtime-selected `videosink`.
- H.264 caps negotiation path to `fakevideodec`.

### Integration role
Acts as a regression/smoke test for encoded-mode behavior of `fakevideodec`, especially pad-level buffer flow integrity from synthetic encoded input through conversion to sink.

### Risks / limitations
- Ignores `tag` and `stream-start` events, so regressions in those event paths are not detected here.
- Very small payload (`size=8`) and synthetic counter data may not represent realistic encoded streams.
- Focuses on flow/checksum behavior, not visual correctness or full decode semantics.

### Study notes
- Compare with `simple.validatetest` to understand raw vs encoded entry conditions.
- If extending coverage, add malformed caps/bitstream cases, timestamp jitter, and event-order assertions.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/fakevideodec/simple.validatetest`

### Purpose
Validates `fakevideodec` in **raw-video input** mode using a small deterministic stream from `videotestsrc`.

### Important symbols/config
- Pipeline:
  - `videotestsrc num-buffers=5 ! video/x-raw,format=RGBA ! fakevideodec name=dec ! videoconvert ! $(videosink)`
- `validateflow` on both `dec:sink` and `dec:src` with:
  - `buffers-checksum=as-id`
  - `ignored-event-types={ tag, stream-start }`

### Dependencies
- GStreamer elements: `videotestsrc`, `fakevideodec`, `videoconvert`, `videosink`.
- Validate framework config (`validateflow`).

### Integration role
Provides a baseline/raw-path counterpart to encoded test, ensuring `fakevideodec` handles already-raw buffers and preserves expected flow across its pads.

### Risks / limitations
- Only 5 buffers; limited temporal coverage.
- Single raw format (`RGBA`) and no explicit state-handling directive here.
- Same event ignore list reduces visibility into stream-start/tag behavior.

### Study notes
- Useful as minimal fast check; pair with encoded test for mode parity.
- Future expansion candidates: multiple raw formats, caps renegotiation mid-stream, and longer runs for timing-related issues.


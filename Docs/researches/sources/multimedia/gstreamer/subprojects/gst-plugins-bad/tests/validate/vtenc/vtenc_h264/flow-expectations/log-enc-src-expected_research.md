# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/validate/vtenc/vtenc_h264/flow-expectations/log-enc-src-expected

Source group: `group-024692-e8dd4750906d`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/validate/vtenc/vtenc_h264/flow-expectations/log-enc-src-expected`

### Purpose
Golden expectation log for the `vtenc_h264` validate flow, describing exactly what should appear on the encoder source stream (events, negotiated caps, buffer timing/flags, EOS).

### Important symbols / configuration
- `event stream-start` with `group-id=1`.
- `event caps`: `video/x-h264` with:
  - `stream-format=avc`, `alignment=au`
  - `profile=main`, `level=1.3`
  - `width=320`, `height=240`, `framerate=25/1`
  - `codec_data` present (AVC decoder config, i.e., SPS/PPS payload)
  - `colorimetry=bt601`, `interlace-mode=progressive`, `pixel-aspect-ratio=1/1`
- `event segment`: `format=TIME`; timestamps anchored at `1000:00:00...` base timeline.
- Buffers:
  - 5 buffers, each `dur=0:00:00.040000000` (matches 25 fps).
  - First buffer: `discont` (non-`delta-unit`, likely keyframe boundary behavior).
  - Subsequent buffers: `delta-unit`.
  - `meta=GstCoreMediaMeta` and `tag-memory` on all buffers.
- Final `event eos`.

### Dependencies
- GStreamer validate expectation parser/runner.
- `vtenc_h264` path (VideoToolbox-backed encoder behavior).
- CoreMedia memory metadata (`GstCoreMediaMeta`) in output buffers.

### Integration role
Acts as a regression oracle for encoder output contract at the src side: caps negotiation details, timeline semantics, frame cadence, key/delta flag pattern, memory/meta type, and proper EOS termination.

### Risks
- Potentially brittle across platform/OS/VideoToolbox changes (especially `codec_data`, profile/level defaults, metadata presence).
- Timing/flag mismatches can fail tests even when visual output is acceptable.
- Hard-coded long segment start (`1000:00:00`) can confuse debugging if not recognized as test timeline setup.

### Study notes
- If this test fails, compare in order: `caps` (especially `codec_data`), first-buffer flags (`discont` vs `delta-unit`), per-frame duration (`40ms`), and presence of `GstCoreMediaMeta`.
- Treat this file as a strict behavioral spec for validate, not a general H.264 stream correctness reference.


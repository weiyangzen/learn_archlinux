# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/validate/vtenc/vtenc_h265/flow-expectations/log-enc-src-expected

Source group: `group-024694-90542cc7e64e`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/validate/vtenc/vtenc_h265/flow-expectations/log-enc-src-expected`

**Purpose**
- Golden expected-output trace for a GStreamer validate flow test.
- Defines the exact encoder source-pad event/buffer sequence the test should match (stream lifecycle, caps, timing, flags, EOS).

**Important symbols / configuration in this file**
- Event order: `stream-start` → `caps` → `segment` → 5 `buffer` entries → `eos`.
- `group-id=(uint)1`, `GST_STREAM_FLAG_NONE`.
- Caps advertise: `video/x-h264`, `stream-format=avc`, `alignment=au`, `profile=main`, `level=1.3`, `320x240`, `25/1`, `progressive`, `bt601`.
- `codec_data` present (AVC extradata/SPS-PPS blob).
- Segment uses `TIME` with large start/position epoch (`1000:00:00...`) common in deterministic validation logs.
- Buffer cadence: fixed `dur=40ms` (25 fps), monotonic DTS/PTS.
- First buffer flags include `discont`; subsequent buffers are `delta-unit`; all show `marker` and `tag-memory`, with `GstCoreMediaMeta`.
- Ends with `event eos`.

**Dependencies**
- Consumed by GStreamer validate test harness and comparison logic for flow expectations.
- Semantically tied to `vtenc` (VideoToolbox/CoreMedia-backed encoding path), inferred from `GstCoreMediaMeta`.

**Integration role**
- Acts as a regression oracle for encoded-src behavior: negotiated caps, timestamp progression, frame typing, and terminal EOS.
- Helps catch behavioral drift in encoder output formatting/timing/metadata.

**Risks / noteworthy anomalies**
- Path says `vtenc_h265`, but caps are `video/x-h264`; could be intentional fixture naming legacy or mis-filed expectation.
- Strict timing/flags make tests brittle across platform/encoder/runtime changes.
- Presence/format of metadata (`GstCoreMediaMeta`, `tag-memory`) may vary by backend/version and cause false negatives.

**Study notes**
- Compare against sibling expectation files to confirm whether `h265` directory intentionally validates H.264 output.
- Decode `codec_data` only if needed for profile/level/SPS verification.
- If failures occur, first check ordering/flags/timestamps before payload-level differences.


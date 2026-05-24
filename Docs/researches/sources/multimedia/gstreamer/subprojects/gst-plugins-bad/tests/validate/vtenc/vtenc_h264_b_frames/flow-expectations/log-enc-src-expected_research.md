# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/validate/vtenc/vtenc_h264_b_frames/flow-expectations/log-enc-src-expected

Source group: `group-024693-586bf1fd1d53`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/validate/vtenc/vtenc_h264_b_frames/flow-expectations/log-enc-src-expected](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/validate/vtenc/vtenc_h264_b_frames/flow-expectations/log-enc-src-expected)

- **Purpose**
  - Golden `gst-validate` flow expectation for the encoder source pad in the `vtenc_h264_b_frames` test.
  - Verifies exact event/buffer sequence and timing behavior when H.264 Main profile output includes B-frame reordering.

- **Important symbols / configuration captured**
  - `stream-start` with `group-id=1`.
  - H.264 caps: `video/x-h264`, `stream-format=avc`, `alignment=au`, `profile=main`, `level=1.3`, `320x240`, `25/1`, `codec_data` (AVCDecoderConfigurationRecord).
  - Segment starts at `1000:00:00.000000000` in `TIME` format (common validate pattern to make timeline math explicit and avoid zero-time ambiguity).
  - Buffers carry `GstCoreMediaMeta`, and flags show keyframe/discontinuity on first AU plus `delta-unit` on following AUs.
  - DTS/PTS mismatch pattern demonstrates B-frames (decode order differs from display order).

- **Dependencies**
  - GStreamer validate framework and flow-expectation comparator.
  - `gst-plugins-bad` VideoToolbox encoder path (`vtenc`) and Apple CoreMedia metadata.
  - H.264 parser/codec-data generation consistency expected by this test vector.

- **Integration role**
  - Acts as the oracle file for validate test pass/fail in the `vtenc_h264_b_frames` scenario.
  - Ensures encoder emits stable caps/events and expected reordered timestamps under B-frame settings.

- **Risks**
  - High brittleness across OS/SDK/encoder backend changes: `codec_data`, profile/level negotiation, and metadata presence can shift.
  - Exact timestamp/flag expectations can fail with subtle scheduling/latency changes even if encoded video is functionally valid.
  - Platform-specific dependency (`GstCoreMediaMeta`) limits portability of this expectation.

- **Study notes**
  - Read DTS vs PTS lines as the key signal: second output buffer has later PTS than a later DTS buffer, confirming frame reordering.
  - First buffer is non-`delta-unit` (IDR/keyframe), subsequent buffers marked `delta-unit`.
  - If this test fails, compare in order: caps diff, segment base/time values, then per-buffer DTS/PTS/flags before suspecting bitstream corruption.


# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/rate_0_5_with_decoder/flow-expectations/log-videorate-sink-expected

Source group: `group-024908-13c3950b4343`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/rate_0_5_with_decoder/flow-expectations/log-videorate-sink-expected`

- **Purpose:** Golden expected event/buffer trace at the `videorate` sink side (input stream) for the `rate_0_5_with_decoder` validation case.
- **Important symbols/config:** `stream-start` with `group-id=1`; raw video caps (`RGBA`, `320x240`, `30/1`, progressive, `sRGB`); TIME segment starting at `0`; 5 buffers (`content-id=0..4`) with ~33.333 ms duration; first buffer marked `discont`; terminal `eos`.
- **Dependencies:** GStreamer event model (`stream-start`, `caps`, `segment`, `eos`), raw video caps negotiation, decoder output ordering/timestamps, gst-validate flow comparison.
- **Integration role:** Baseline “pre-videorate” behavior. It confirms the decoder/input stream is continuous and frame-timed at 30 fps before rate transformation.
- **Risks:** Nanosecond rounding (`0.033333333` vs `0.033333334`) can create brittle comparisons; caps field changes in upstream components can invalidate expectations; `discont` handling differences may cause false failures.
- **Study notes:** This file shows no frame duplication and no `gap` buffers. It is the control side when compared with `log-videorate-src-expected`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/validate/videorate/rate_0_5_with_decoder/flow-expectations/log-videorate-src-expected`

- **Purpose:** Golden expected trace at the `videorate` source side (output stream), verifying behavior after applying rate `0.5` in this test scenario.
- **Important symbols/config:** Same initial events/caps/segment as sink side; output has 10 buffers over `pts=0.000` to `0.300`; `content-id` values are duplicated in pairs (`0,0`, `1,1`, ...); most second-in-pair buffers carry `flags=gap`; first buffer has `discont`; final duplicated frame (`content-id=4`) ends without `gap`.
- **Dependencies:** `videorate` duplication/gap-flag logic, timestamp synthesis, gst-validate expected-flow matcher, EOS propagation.
- **Integration role:** Primary assertion of rate-conversion semantics: output timeline is expanded and intermediate synthetic frames are marked as `gap` to preserve timing/identity expectations.
- **Risks:** Behavior is sensitive to videorate gap policy and EOS-edge handling; final non-gap duplicate is a subtle contract that may regress; timestamp quantization may differ across implementations/builds.
- **Study notes:** Key diff versus sink file is `5 -> 10` buffers and `gap` insertion. The duplicated `content-id` pattern is the strongest signal that videorate is emitting synthetic hold frames for slower playback.


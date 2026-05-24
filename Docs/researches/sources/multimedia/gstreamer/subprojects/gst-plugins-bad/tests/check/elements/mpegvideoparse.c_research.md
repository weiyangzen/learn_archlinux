# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/mpegvideoparse.c

Source group: `group-024628-cd1922e26a42`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/mpegtsdemux.c`
- **Purpose:** Unit tests for `tsparse` and `tsdemux` using fixed MPEG-TS AAC payloads.
- **Important symbols/config:** `PACKETSIZE=188`, `aac_ts`, `aac_data`, `padding_ts`, `aac_ts_packets`, `tsdemux_simple_pad_added`; `tsparse` `alignment` property and `tsdemux` `enable-stats`.
- **Dependencies:** `gst/check/gstharness.h`, `gstcheck` assertions, hardcoded TS packet bytes/caps (`video/mpegts` and `audio/mpeg` ADTS).
- **Integration role:** Verifies parsing alignment behavior, padding pass-through, dynamic pad creation/linking, AAC payload extraction, and PID stats accounting/reset.
- **Risks:** Brittle byte-for-byte fixtures and hardcoded pad name (`audio_0_0041`); one known broken behavior is explicitly skipped (`test_tsparse_align_auto`).
- **Study notes:** Good map of expected PAT/PMT/PES flow and how `tsdemux` stats are surfaced as `GstStructure`.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/mpegtsmux.c`
- **Purpose:** Validates `mpegtsmux` output structure, pad lifecycle, alignment, state transitions, and caps handling.
- **Important symbols/config:** `KEYFRAME_DISTANCE`, `setup_src_pad/teardown_src_pad`, `check_tsmux_pad_given_muxer`; checks PAT/PMT/PES with expected `pes_id`/`stream_type`.
- **Dependencies:** `gstcheck` global `buffers`, pad templates, random buffer sizes, optional caps-change pipeline test.
- **Integration role:** Covers request-pad reappearance while PLAYING/NULL, unused-pad handling, output packetization/alignment (`alignment=7`), keyframe flag propagation, and noop caps resend regression.
- **Risks:** Tight assumptions on transport-stream internals and buffer layout; reference-count-sensitive teardown logic can be fragile.
- **Study notes:** Central helper (`check_tsmux_pad_given_muxer`) is the core TS validation logic for many tests.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/mpegvideoparse.c`
- **Purpose:** Tests `mpegvideoparse` parsing, splitting/draining behavior, stream version detection, and caption metadata extraction.
- **Important symbols/config:** `SRC_CAPS_TMPL`/`SINK_CAPS_TMPL`, sample MPEG-1/2 seq+iframe arrays, `verify_buffer`, `GOP_SPLIT` property path.
- **Dependencies:** Shared parser test framework from `parser.h` (`ctx_*`, `gst_parser_test_*` helpers), `gst/video` caption meta APIs, external test file under `GST_TEST_FILES_PATH`.
- **Integration role:** Confirms negotiated caps (`mpegversion`, size, `codec_data`), GOP splitting behavior, and CEA-708 metadata presence/shape over multiple frames.
- **Risks:** Relies on global parser test context mutation (`ctx_factory`, `ctx_discard`) and external fixture availability.
- **Study notes:** `test_parse_cea708_captions` is the richest behavioral test (triplet checks + DTS monotonicity).

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/mplex.c`
- **Purpose:** Basic mux test for `mplex` with MP2 audio input and EOS/task completion handling.
- **Important symbols/config:** `mp2_data` fixture, `test_sink_event` EOS signal path, global `mplex_mutex/mplex_cond/arrived_eos`.
- **Dependencies:** Request pad setup on `audio_%u`, `gstcheck` buffer list, event-driven synchronization.
- **Integration role:** Verifies produced stream starts with PES pack start code (`0x000001BA`) and ends with MPEG program end code (`0x000001B9`).
- **Risks:** Concurrency wait can stall if EOS signaling path breaks; cleanup calls `gst_deinit()`, which may affect broader test process behavior.
- **Study notes:** Strong emphasis on pad reference-count expectations during setup/teardown.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/msdkh264enc.c`
- **Purpose:** Smoke test for `msdkh264enc` encode path and output caps/timing.
- **Important symbols/config:** Pad templates, `setup_element`, 10-frame NV12 push with fixed 25 fps timing.
- **Dependencies:** `gstcheck` pad harness style, element bus attachment, Intel MSDK encoder availability.
- **Integration role:** Ensures PLAYING works, EOS drains, output count matches input count, and output caps intersect expected `video/x-h264`.
- **Risks:** Hardware/driver dependent; validates caps/duration but not bitstream correctness.
- **Study notes:** Test is conditionally registered only if element factory exists.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/mssdemux.c`
- **Purpose:** Functional tests for Smooth Streaming demux (`mssdemux`) using mocked HTTP callbacks.
- **Important symbols/config:** `GstMssDemuxTestInputData`, `COPY_OUTPUT_TEST_DATA`, `gst_mssdemux_http_src_start/create`, seek helper `run_seek_position_test`.
- **Dependencies:** `adaptive_demux_common.h` test engine, fake HTTP source callback installation, inline MSS manifest XML fixtures.
- **Integration role:** Covers manifest parsing, segment retrieval, seek behavior (forward/reverse, snap flags, key-unit), URI/duration/seeking queries, and error handling on missing/broken fragment downloads.
- **Risks:** Magic thresholds (`threshold_for_seek = 4687 + 1`) and strict expected segment counts can be brittle.
- **Study notes:** Good reference for how adaptive demux tests inject network failures and assert partial-delivery behavior.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/mxfdemux.c`
- **Purpose:** Push/pull mode tests for `mxfdemux` against an embedded MXF sample.
- **Important symbols/config:** `_pad_added` expects `track_2`, `_sink_check_caps` enforces raw audio caps, `_sink_chain` validates payload/timestamps.
- **Dependencies:** `mxfdemux.h` fixture arrays, custom pull-mode source callbacks (`_src_getrange`, `_src_query`), GLib main loop.
- **Integration role:** Ensures dynamic pad creation/linking, demuxed essence integrity, and EOS delivery in both scheduling modes.
- **Risks:** Hardcoded pad name and exact timing expectations may fail with demux behavior changes.
- **Study notes:** Pull-mode path demonstrates minimal byte-range source emulation for demux testing.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/mxfdemux.h`
- **Purpose:** Static fixture data for MXF demux tests.
- **Important symbols/config:** `mxf_essence[]` (expected payload) and very large `mxf_file[]` (full sample container bytes).
- **Dependencies:** Consumed directly by `mxfdemux.c`.
- **Integration role:** Enables deterministic demux tests without filesystem/network I/O.
- **Risks:** Opaque binary blob is hard to maintain and review; accidental byte edits can cause non-obvious failures.
- **Study notes:** Comment notes source provenance (Ingex project) and “very simple MXF file containing BWF audio”.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/mxfmux.c`
- **Purpose:** End-to-end pipeline tests for `mxfmux` across multiple codec combinations.
- **Important symbols/config:** `run_test()` bus watcher, `get_mpeg2enc_element_name()` fallback (`mpeg2enc` vs `avenc_mpeg2video`), long-running buffer counts.
- **Dependencies:** Optional external encoder/parser plugins (`openjpegenc`, `alawenc`, `avenc_dnxhd`, `lamemp3enc`, `x264enc`, etc.).
- **Integration role:** Verifies muxer stability and EOS completion for raw/compressed video+audio and multi-stream scenarios.
- **Risks:** Environment/plugin availability and runtime cost; test treats warnings/errors as fatal (`g_assert_not_reached` on bus warning/error).
- **Study notes:** This suite checks orchestration robustness, not detailed MXF bitstream conformance.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/neonhttpsrc.c`
- **Purpose:** Network-facing tests for `neonhttpsrc`.
- **Important symbols/config:** `handoff_cb` captures first buffer; tests `automatic-redirect`, cookies, ICY stream access.
- **Dependencies:** Live internet endpoints (`gstreamer.freedesktop.org`, `smgradio.com`) and bus polling.
- **Integration role:** Confirms first received buffer has offset 0 and basic ICY shoutcast stream handling.
- **Risks:** Highly flaky/non-hermetic due external network and third-party hosts; failures can be connectivity-related rather than code regressions.
- **Study notes:** Legacy integration test style; comments explicitly acknowledge poor failure disambiguation.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/netsim.c`
- **Purpose:** Stress tests for `netsim` element under concurrent state changes and buffer pushing.
- **Important symbols/config:** `netsim_stress`, `netsim_stress_delayed`, `delay-probability=0.5`, harness stress threads.
- **Dependencies:** `gstharness` stress helpers and synthetic caps/buffer.
- **Integration role:** Exercises race-prone paths for 1 second, then clean shutdown.
- **Risks:** Nondeterministic by design; no deep output validation beyond “no crash/hang/assert”.
- **Study notes:** Useful as a concurrency smoke test baseline.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/nvdec.c`
- **Purpose:** Regression test for `nvh264dec` handling downstream caps/memory-type reconfiguration.
- **Important symbols/config:** Embedded H.264 keyframe (`h264_frame`), `MAX_PUSH_BUFFER`, pipeline `h264parse ! nvh264dec ! capsfilter`.
- **Dependencies:** NVIDIA decode stack availability; optional GLMemory path.
- **Integration role:** Decodes until output appears, then switches sink caps from system memory (`video/x-raw`) to `video/x-raw(memory:GLMemory)` and verifies continued output.
- **Risks:** Hardware/driver/GL capability dependent; fixed push limits can fail on slow start conditions.
- **Study notes:** `check_nvcodec_available()` gates tests by attempting PAUSED state on the decoder.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/tests/check/elements/nvenc.c`
- **Purpose:** Tests `nvh264enc` for normal encode, reuse after state changes, caps constraints, and runtime resolution changes.
- **Important symbols/config:** `setup_nvenc/cleanup_nvenc`, `test_caps_interlace_mode`, `resolution_change_common`, `MAX_PUSH_BUFFER`.
- **Dependencies:** NVIDIA encoder availability; mixes `gstcheck` pad tests and `gstharness` (`nvh264enc ! h264parse`) path.
- **Integration role:** Validates 10-frame encode timing/caps, repeated PLAYING→READY reuse, rejection of unsupported `interlace-mode=alternate`, and renegotiation to new width/height.
- **Risks:** Hardware-dependent and timing-sensitive; strict output-count assumptions may be sensitive to encoder behavior changes.
- **Study notes:** Strong example of renegotiation testing via upstream caps events and downstream caps inspection.


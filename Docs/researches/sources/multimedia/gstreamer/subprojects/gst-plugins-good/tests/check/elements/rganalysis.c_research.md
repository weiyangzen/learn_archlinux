# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/rganalysis.c

Source group: `group-025062-3d6074fa34ef`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `qtdemux.c` (gst-plugins-good tests/check/elements)

- **Purpose:** Large regression suite for `qtdemux` covering malformed MP4 handling, fragmented/DASH/MSS behavior, stream reconfiguration, gapless AAC timing/clipping, edit lists, and A/V sample interleaving.
- **Important symbols/configuration:** `load_file/load_files/unload_files`; fixture byte arrays (`init_mp4`, `seg_1_m4f`, `BBB_*`, `mss_fragment`); probe/callback structs (`CommonTestData`, `ReconfigTestData`, `MssModeTestData`, `GaplessTestInfo`); pad probes (`qtdemux_probe*`) for strict event/buffer assertions; hardcoded expected sample sizes/timing (`seg_1_sample_sizes`, timescale/duration).
- **Dependencies:** GLib/GIO, GStreamer check + harness APIs, `gst/app/app.h` (appsink), `gst/audio/audio.h`, test media files under `GST_TEST_FILES_PATH`.
- **Integration role:** Guards demux contract at pad/event level for upstream components like DASH demuxers and downstream decoders/sinks; verifies sticky events, stream-id formation, pad lifecycle, and timestamp semantics expected by playback stacks.
- **Risks/fragility:** Heavy dependence on exact test assets and byte offsets; strict event order assumptions may fail on legitimate internal refactors; asynchronous/pad-block timing can be race-prone; many fixed numeric expectations increase maintenance cost.
- **Study notes:** Start with `test_qtdemux_stream_change`, `test_qtdemux_gapless_*`, and `test_qtdemux_editlist` for the most behavior-dense logic; then map helper callbacks to each test to understand event-driven assertions.

## `qtmux.c` (gst-plugins-good tests/check/elements)

- **Purpose:** Verifies `qtmux/mp4mux` output structure, fragmentation/finalization behavior, DTS handling modes, encodebin muxer selection, bitrate tagging, and multi-stream mux/demux timestamp correctness.
- **Important symbols/configuration:** Pad setup helpers (`setup_src_pad`, `setup_qtmux`, teardown); downstream seekability simulation (`qtmux_sinkpad_query`); EOS synchronization (`wait_for_eos` + cond/mutex); core verifiers (`check_qtmux_pad*`); mux roundtrip harness (`TestInputData`, `run_muxing_test`, `check_output`); DTS modes exercised via `dts-method` values `0/1/2`.
- **Dependencies:** GStreamer check/harness, encoding-profile API (`gst/pbutils/encoding-profile.h`), temporary filesystem writes (`filesink`), dynamic plugin registration (`testmp3enc`) for encodebin path tests.
- **Integration role:** Ensures container writer behavior stays compatible with demuxers/players and encodebin autoplugging; validates mux output atom order and metadata needed by downstream consumers.
- **Risks/fragility:** Byte-level atom-position assertions are brittle to benign mux layout changes; timing tests use sleep/poll patterns (`g_usleep`) that can be flaky; global shared state (`buffers`, static pads, cond vars) can complicate parallel test execution.
- **Study notes:** Read `check_qtmux_pad_fragmented_finalise` carefully for fragment rewrite semantics; then `run_muxing_test` + `check_output` for end-to-end timestamp/segment normalization logic.

## `rganalysis.c` (gst-plugins-good tests/check/elements)

- **Purpose:** Exhaustive validation of ReplayGain analysis (`rganalysis`) for track/album gain+peak tags, forced-tag bypass behavior, reference-level handling, supported formats/rates, and edge conditions (no data, short/empty streams, album transitions).
- **Important symbols/configuration:** `supported_rates` lookup (`get_expected_gain`); strict caps template for `F32`/`S16` mono/stereo and allowed rates; tag polling/assert helpers (`poll_tags_*`, `fail_unless_*`); waveform generators (`test_buffer_const_*`, `test_buffer_square_*`); mass-generated rate tests via macros `MAKE_GAIN_TEST_*`.
- **Dependencies:** GStreamer check APIs, audio type macros, bus/message handling for TAG/EOS, global test pads and bus plumbing.
- **Integration role:** Defines expected ReplayGain semantics used by downstream tag consumers and complementary elements (`rgvolume`), including album lifecycle via `num-tracks` and tag precedence with `forced=false`.
- **Risks/fragility:** Many floating-point exactness checks (with tight tolerances) can be sensitive across platforms; behavior depends on 50ms analysis-window assumptions documented in file header; global state reuse across long test file increases coupling.
- **Study notes:** The header comment is critical design context; follow with `test_forced*`, `test_gain_album`, and `test_reference_level` to capture real behavioral policy.

## `rglimiter.c` (gst-plugins-good tests/check/elements)

- **Purpose:** Focused tests for soft-limiting behavior of `rglimiter` on `F32` audio, including disabled mode, mutable/immutable buffer handling, and GAP-buffer passthrough.
- **Important symbols/configuration:** Static input/output vectors (`test_input`, `test_output`) encoding expected nonlinear transfer curve; `setup_events` for raw-audio event priming; `verify_test_buffer` numeric tolerance checks.
- **Dependencies:** GStreamer check + audio headers; default gst-check buffer capture list.
- **Integration role:** Verifies limiter stage correctness for ReplayGain playback chains, especially that non-audio semantics (`GAP`) are preserved and passthrough behavior is safe.
- **Risks/fragility:** Hardcoded expected float outputs depend on exact algorithm math; only mono 44.1k scenario directly checked; limited coverage for multichannel/rate variance.
- **Study notes:** `test_limiting` is the core behavior contract; `test_gap` is important for pipeline correctness with sparse streams.

## `rgvolume.c` (gst-plugins-good tests/check/elements)

- **Purpose:** Tests ReplayGain gain-selection and application in `rgvolume`, including tag filtering, album/track mode fallback logic, headroom clipping limits, reference-level compensation, and LUFS-compatible negative reference behavior.
- **Important symbols/configuration:** Event capture list (`events`) to inspect outgoing TAG filtering; helpers `send_tag_event`, `fail_unless_target_gain`, `fail_unless_result_gain`; properties under test: `album-mode`, `headroom`, `pre-amp`, `fallback-gain`; gain verification via sample amplitude ratio (`20*log10`).
- **Dependencies:** GStreamer check/audio, math library (`log10`), manual event sequencing (stream-start/caps/segment/flush/eos).
- **Integration role:** Acts as policy gate between ReplayGain tags and actual sample scaling in playback; ensures metadata is sanitized downstream and applied gain is deterministic.
- **Risks/fragility:** Relies on precise dB math/tolerances and passthrough identity checks; behavior highly property-combination dependent, so gaps in scenario matrix can hide regressions.
- **Study notes:** Read `test_simple`, `test_headroom`, `test_reference_level`, `test_lufs_reference_level`, and `test_negative_gain_no_reference_level` together to understand precedence and modern tag-interpretation rules.


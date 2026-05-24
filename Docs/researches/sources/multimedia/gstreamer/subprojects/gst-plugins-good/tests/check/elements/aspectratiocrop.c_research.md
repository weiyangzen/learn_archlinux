# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/check/elements/aspectratiocrop.c

Source group: `group-025057-85b52a4c2382`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `aacparse.c`
- **Purpose:** Validates `aacparse` framing, stream-format detection (ADIF/ADTS/raw), caps negotiation, garbage handling, drain/split behavior, and element reuse across state changes.
- **Key symbols/config:** `SRC_CAPS_*`, `SINK_CAPS_*`, `adif_header`, `adts_frame_mpeg2/mpeg4`, `raw_frame_short`; tests like `test_parse_adts_detect_mpeg_version`, `test_parse_raw_short`, `test_parse_proxy_constraints`.
- **Dependencies:** `gst/check/*`, `parser.h` shared parser-test helpers, `GstHarness` for raw short-frame behavior.
- **Integration role:** Regression coverage for parser correctness plus caps propagation/proxying with downstream `capsfilter`.
- **Risks/study notes:** Heavy dependence on synthetic frames/caps strings; pull-mode not covered (explicit TODO); good reference for parser test harness patterns and event sequencing (`stream-start`, `caps`, `segment`, `eos`).

## `ac3parse.c`
- **Purpose:** Smoke/regression tests for `ac3parse` framing, garbage tolerance, split/drain behavior, and output caps detection.
- **Key symbols/config:** `ac3_frame` fixture, `garbage_frame`, `SRC_CAPS_TMPL`/`SINK_CAPS_TMPL`, `test_parse_detect_stream`.
- **Dependencies:** `gst/check/gstcheck.h`, shared `parser.h` helper API.
- **Integration role:** Confirms parser base-class behavior consistency for AC3 in the generic parser-test framework.
- **Risks/study notes:** Narrow fixture set (single frame pattern); no pull-mode/EOS pull-path coverage (TODO remains).

## `alpha.c`
- **Purpose:** Tests `alpha` element pixel processing: fixed alpha application and chroma-key transparency.
- **Key symbols/config:** AYUV sink template, multi-format src template, `create_caps_rgba32`, `create_buffer_rgba32`, tests `test_alpha` and `test_chromakeying`.
- **Dependencies:** `gst/check`, `gst/video`; global `buffers` capture from gst-check sink pad.
- **Integration role:** Validates per-pixel alpha channel output in AYUV after RGBA input transforms.
- **Risks/study notes:** Assertions sample alpha bytes only, not full color conversion; loops check subset positions, so coverage is functional but not exhaustive.

## `alphacolor.c`
- **Purpose:** Verifies `alphacolor` accepts RGBA->AYUV conversion and rejects unsupported RGB-only input.
- **Key symbols/config:** `test_rgb24` expects `GST_FLOW_NOT_NEGOTIATED`; `test_rgba32` checks exact alpha placement using `fail_unless_ayuv_pixel_has_alpha`.
- **Dependencies:** `gst/check`, `gst/video`.
- **Integration role:** Negotiation guard + alpha-plane correctness for format conversion path.
- **Risks/study notes:** YUV value checks intentionally skipped (runtime variance noted), so only alpha-plane correctness is enforced.

## `amrnbenc.c`
- **Purpose:** Basic encoder sanity test for `amrnbenc` under valid mono 8 kHz S16 input caps.
- **Key symbols/config:** `SRC_CAPS`, `SINK_CAPS`, `setup_amrnbenc`, `push_data(1000, GST_FLOW_OK)`.
- **Dependencies:** `gst/check`, `gst/audio`, explicit `GstBus` setup.
- **Integration role:** Minimal “can run and accept data” regression for AMR-NB encoder.
- **Risks/study notes:** No payload/content validation; no multi-buffer, timestamp, or error-path checks.

## `amrparse.c`
- **Purpose:** Tests `amrparse` for both NB and WB modes: framing, garbage handling, splitting, and stream detection from file headers.
- **Key symbols/config:** separate pad templates/caps for NB/WB; header fixtures `#!AMR\n` and `#!AMR-WB\n`; fixture setup via `setup_amrnb/setup_amrwb`.
- **Dependencies:** `parser.h` shared parser test context (`ctx_factory`, `ctx_input_caps`, templates).
- **Integration role:** Ensures parser auto-detect and header-drop behavior when input caps are absent.
- **Risks/study notes:** Synthetic data and fixed-size frames; TODO still flags missing pull-mode coverage.

## `apev2mux.c`
- **Purpose:** End-to-end tag mux/demux validation for `apev2mux` with randomized tag subsets and MP3 dummy payload preservation.
- **Key symbols/config:** `test_taglib_apev2mux_create_tags/check_tags`, `fill_mp3_buffer`, `got_buffer`, `test_taglib_apev2mux_with_tags`, fixed random seed.
- **Dependencies:** Core GStreamer pipeline (`fakesrc -> apev2mux -> apedemux -> fakesink`), tag APIs, bus message polling.
- **Integration role:** Confirms metadata round-trip and that audio frame bytes remain intact after muxing.
- **Risks/study notes:** Uses legacy APIs/macros (`GST_BUFFER_OFFSET` style); only a subset of tag fields implemented despite larger bitmask space.

## `aspectratiocrop.c`
- **Purpose:** Validates `aspectratiocrop` automatic/no-op cropping against requested display aspect ratios and pixel-aspect-ratio combinations.
- **Key symbols/config:** `check_aspectratiocrop(...)` helper with input/output caps strings, buffer sizes, and `aspect-ratio` property.
- **Dependencies:** `gst/check`, `gst/video`; manual pad construction/linking.
- **Integration role:** Caps/buffer-size regression around negotiated dimensions after crop.
- **Risks/study notes:** Confirms geometry/caps and byte size, not pixel-content correctness.

## `audioamplify.c`
- **Purpose:** Tests `audioamplify` gain behavior and clipping/wrapping modes for S16 mono.
- **Key symbols/config:** `amplification` and `clipping-method` properties; cases: passthrough, zero, 0.5x, 2.0x, clip/wrap variants.
- **Dependencies:** `gst/base` + `gst/check` + `gst/audio`.
- **Integration role:** Numeric regression tests for amplitude scaling semantics.
- **Risks/study notes:** Small sample vectors only; no multi-channel/format coverage.

## `audiochebband.c`
- **Purpose:** Broad matrix tests for `audiochebband` bandpass/bandreject behavior across Chebyshev type I/II and F32/F64.
- **Key symbols/config:** Properties `mode`, `poles`, `type`, `ripple`, `lower-frequency`, `upper-frequency`; RMS pass/fail thresholds.
- **Dependencies:** `math.h` for RMS, gst-check harness pads.
- **Integration role:** Functional frequency-selectivity regression at representative frequencies (0, center, Nyquist).
- **Risks/study notes:** Validates energy level only (RMS), not phase/response shape; single-channel synthetic patterns.

## `audiocheblimit.c`
- **Purpose:** Similar matrix for `audiocheblimit` lowpass/highpass behavior (type I/II, F32/F64).
- **Key symbols/config:** `mode`, `cutoff`, `type`, `poles`, `ripple`; RMS thresholds around DC vs Nyquist-like input.
- **Dependencies:** `math.h`, gst-check.
- **Integration role:** Confirms expected attenuation/preservation around cutoff.
- **Risks/study notes:** Short buffers and simplistic signals; no transition-band characterization.

## `audiodynamic.c`
- **Purpose:** Verifies `audiodynamic` compressor/expander behavior under hard/soft characteristics with threshold/ratio combinations.
- **Key symbols/config:** `mode` (compress/expand), `characteristics`, `ratio`, `threshold`; relational assertions on sample movement.
- **Dependencies:** `gst/audio`, `gst/base`, `gst/check`.
- **Integration role:** Behavioral regression for dynamic range processing rules.
- **Risks/study notes:** Checks are mostly inequality-based (directional), not exact transfer-curve validation.

## `audioecho.c`
- **Purpose:** Tests `audioecho` passthrough, delayed echo insertion, and feedback accumulation.
- **Key symbols/config:** Caps at stereo F64 with high sample rate; properties `delay`, `intensity`, `feedback`; expected sample arrays.
- **Dependencies:** gst-check pad harness.
- **Integration role:** Confirms sample-accurate echo timing and recursive feedback effect in a controlled buffer.
- **Risks/study notes:** Exact float equality may be brittle on implementation changes; narrow scenario coverage.

## `audiofirfilter.c`
- **Purpose:** Pipeline-level test for `audiofirfilter` including runtime kernel setup on `rate-changed` signal.
- **Key symbols/config:** Deprecated `GValueArray` kernel construction `[0,0,0,0,0,1]`; bus watch (`ERROR/WARNING/EOS`); first handoff data assertions.
- **Dependencies:** Full pipeline (`audiotestsrc`, `capsfilter`, `audiofirfilter`, `fakesink`), GLib main loop.
- **Integration role:** Ensures signal-driven reconfiguration works and filter introduces expected delay response.
- **Risks/study notes:** Uses deprecated GLib API (explicitly suppressed warnings); only first-buffer shape checked.

## `audioiirfilter.c`
- **Purpose:** Pipeline-level validation for `audioiirfilter` with coefficients assigned on `rate-changed`.
- **Key symbols/config:** Sets `b=[0,0,0,0,0,1]`, `a=[1]` via `GValueArray`; handoff checks delayed non-zero sample emergence.
- **Dependencies:** Pipeline + bus/main-loop pattern matching FIR test.
- **Integration role:** Confirms runtime coefficient plumbing and non-trivial filtered output.
- **Risks/study notes:** Deprecated `GValueArray`; one handoff check only, and size/type checks are coarse.

## `audioinvert.c`
- **Purpose:** Tests `audioinvert` inversion blending (`degree`) on S16 mono.
- **Key symbols/config:** Cases for degree `0.0` (pass), `0.5` (silence with symmetric blend), `1.0` (full inversion), `0.25`.
- **Dependencies:** `gst/audio`, `gst/base`, `gst/check`.
- **Integration role:** Regression for arithmetic transform correctness and clipping behavior.
- **Risks/study notes:** Fixed vectors only; no tolerance-based checks for broader formats.

## `audiopanorama.c`
- **Purpose:** Extensive unit tests for `audiopanorama` across methods (`psy`, `simple`), input layouts (mono/stereo), and sample formats (S16/F32).
- **Key symbols/config:** Multiple pad templates by format/channel, helper setup variants, `do_panorama` push/extract helper, wrong-caps and refcount tests.
- **Dependencies:** gst-check base-transform style harness and caps event setup.
- **Integration role:** Core behavioral regression for panning law differences between methods and channel topologies.
- **Risks/study notes:** Uses exact equality/`memcmp` even for floats; good for deterministic codepaths but sensitive to implementation math changes.


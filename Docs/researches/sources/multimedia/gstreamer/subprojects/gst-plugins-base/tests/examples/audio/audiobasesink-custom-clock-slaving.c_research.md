# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/audio/audiobasesink-custom-clock-slaving.c

Source group: `group-024848-cf4ebc240087`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/audio/audiobasesink-custom-clock-slaving.c`

**Purpose**
- GTK + GStreamer example showing how to plug a custom slaving algorithm into `GstAudioBaseSink` and observe/tune drift correction live.
- Simulates pipeline/audio clock drift via calibrated system clock PPM offset.

**Important symbols / configuration**
- Compile-time knobs:
  - `INITIAL_DRIFT_TOLERANCE`, `INITIAL_SKEW_STEP_SIZE`
  - `MIN_SIMULATED_DRIFT_PPM` / `MAX_SIMULATED_DRIFT_PPM`
  - `USE_RUNNING_AVERAGE` enables EWMA-like drift smoothing (`(31*avg + cur)/32`).
- Core state (mutex-protected): `current_drift`, `average_drift`, `drift_tolerance`, `skew_step_size`, `first_drift`.
- Key functions:
  - `get_audio_sink()`: recursively finds first `GstAudioBaseSink` in a bin.
  - `custom_clock_slaving_callback()`: computes drift, applies threshold/step policy, sets `*requested_skew`, handles discontinuities.
  - `discont_reason_to_string()`: maps sink discontinuity enums for logs.
  - `setup_gui()` + slider callbacks: runtime control of tolerance and skew step.
- Pipeline setup specifics:
  - Forces sink `slave-method=custom`, `provide-clock=false`.
  - Uses monotonic system clock with `gst_clock_set_calibration(..., 1000000 + ppm, 1000000)` to inject drift.

**Dependencies**
- GStreamer core + audio base sink API (`gst_audio_base_sink_set_custom_slaving_callback`).
- GTK for UI and GLib threading (`GMutex`).
- Requires parse support (`gst_parse_launchv` path disabled if `GST_DISABLE_PARSE`).

**Integration role**
- Test/example artifact under `tests/examples/audio`; demonstrates sink clock-slaving extension points and runtime behavior under synthetic drift.
- Useful for validating custom skew logic against real sink callback semantics and discontinuity handling.

**Risks / caveats**
- Potential NULL dereference risk if callback receives discontinuity but code path accidentally writes `*requested_skew` (current code avoids this by branching, but contract sensitivity is high).
- `get_audio_sink()` returns first matching sink only; multi-sink pipelines may not target intended sink.
- Aggressive skew steps can cause audible artifacts (clicks) by design.
- UI updates every 50ms; low but nonzero overhead.
- Typo/comment quality issues (e.g., “Call thts”) indicate example-grade polish, not production rigor.

**Study notes**
- Good reference for sign conventions: positive/negative drift to positive/negative skew.
- Demonstrates why discontinuities invalidate drift statistics and require average reset.
- Highlights that sink clock must not be pipeline master for slaving callback to become meaningful.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/audio/audiomix.c`

**Purpose**
- Minimal two-track audio mixer with a crossfade slider controlling relative channel volumes.

**Important symbols / configuration**
- Globals: `volumes[2]`, `num_vol`, `scale`.
- `make_mixer_channel()` builds one strip:
  - `filesrc ! decodebin ! volume ! audioconvert ! capsfilter ! adder`
  - caps forced to `audio/x-raw, format=S16LE, channels=2`.
- `value_changed_callback()` sets:
  - track1 volume = `1.0 - slider`
  - track2 volume = `slider`
- Dynamic decode linking via `decodebin` `pad-added` → `dynamic_link()`.

**Dependencies**
- GStreamer elements: `filesrc`, `decodebin`, `volume`, `audioconvert`, `capsfilter`, `adder`, `autoaudiosink`.
- GTK UI for slider and labels.

**Integration role**
- Example for dynamic pad linking and simple software mixing/crossfade control in gst-plugins-base test examples.

**Risks / caveats**
- No explicit link/error checks (`gst_element_link*`, `gst_pad_link` results ignored).
- Assumes exactly two channels and fixed sample format after conversion; may reject sources requiring other negotiated formats.
- Global `volumes` array hardcoded to 2; function not safe for extension without guards.
- Bus handling logs only warning/error/eos; no recovery strategy.

**Study notes**
- Clean demonstration of decodebin dynamic pad workflow.
- Crossfade logic is linear amplitude, not constant-power crossfade (perceptual loudness dip/peak possible).

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/audio/meson.build`

**Purpose**
- Meson definitions for building GTK-dependent audio example executables.

**Important symbols / configuration**
- Conditional build on `gtk_dep.found()`.
- Targets:
  - `audiomix` (`gst_dep`, `audio_dep`, `gtk_dep`)
  - `volume` (`gst_dep`, `libm`, `audio_dep`, `gtk_dep`)
  - `audiobasesink-custom-clock-slaving` (`gst_dep`, `libm`, `audio_dep`, `gtk_dep`)
- Shared flags/includes: `gst_plugins_base_args`, `[configinc, libsinc]`.
- `install: false` for all examples.

**Dependencies**
- Meson dependency objects supplied by parent build: `gst_dep`, `audio_dep`, `gtk_dep`, `libm`.

**Integration role**
- Wires example sources into test/example build graph only when GTK is available; avoids shipping/installing these binaries.

**Risks / caveats**
- If GTK missing, examples silently skip build (expected, but can hide regressions unless CI has GTK-enabled job).
- Comment hints historical `_GNU_SOURCE` discrepancy with autotools; potential portability nuance not resolved here.

**Study notes**
- Good location to check feature gating and per-example library linkage requirements.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-base/tests/examples/audio/volume.c`

**Purpose**
- GUI example that controls a `volume` element in an arbitrary user-provided parsed pipeline, with elapsed-time display.

**Important symbols / configuration**
- `value_changed_callback()` converts dB slider value to linear gain:
  - `level = exp(value / 20 * ln(10))` (fallback `M_LN10` define included).
- Expects pipeline created from CLI args via `gst_parse_launchv`, and specifically expects element named `volume0` (`gst_bin_get_by_name`).
- `progress_update()` polls position every 100ms and updates elapsed label.
- Bus callbacks print warning/error/eos details; EOS quits GTK loop.

**Dependencies**
- GStreamer parse API + core.
- GTK for controls and display.
- `libm` math functions (`exp`, `log`) reflected in Meson dependency.

**Integration role**
- Educational sample for property-driven runtime control (`g_object_set(volume,"volume",...)`) and basic pipeline introspection/query.

**Risks / caveats**
- Hard dependency on parser-generated/default name `volume0`; pipelines with renamed/multiple volume elements may fail.
- No guard for missing CLI pipeline args before parse call (relies on parse error handling).
- Position query polling is simple but not synchronized to bus state changes (acceptable for demo).
- Link/parse errors are printed and exited, no fallback construction path.

**Study notes**
- Useful practical mapping between dB UI and linear gain property expected by `volume`.
- Demonstrates standard GTK main-loop + GStreamer bus signal-watch integration pattern.


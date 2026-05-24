# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/audiofx/iirfilter-example.c

Source group: `group-025072-286180114f7f`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/audiofx/firfilter-example.c`

- **Purpose**: Demonstrates runtime construction of a **band-pass FIR kernel** from a synthetic frequency response, then applies it via `audiofirfilter` to `audiotestsrc` noise.
- **Important symbols/configuration**:
  - `on_rate_changed(...)`: core DSP logic; rebuilds kernel when sample rate changes.
  - `GstFFTF64Complex frequency_response[17]`: half-spectrum for 32-point real FFT.
  - Band-pass bins set for indices `5..11`, others zero.
  - `gst_fft_f64_inverse_fft(...)` + circular shift by `16` to center impulse response.
  - Hamming window: `0.54 - 0.46 * cos(2πi/32)`.
  - Filter properties set through deprecated `GValueArray`: `"kernel"` and `"latency" = 16`.
  - Pipeline: `audiotestsrc(wave=5) -> audiofirfilter -> audioconvert -> autoaudiosink`.
- **Dependencies**:
  - GStreamer core (`gst/gst.h`), FFT helper (`gst/fft/gstfftf64.h`), `libm`.
  - Uses GLib deprecated API (`GValueArray`) with `GLIB_DISABLE_DEPRECATION_WARNINGS`.
- **Integration role**:
  - Example/test utility under `tests/examples/audiofx`; validates plugin behavior and illustrates coefficient feeding through element properties/signals (`rate-changed`).
- **Risks/limitations**:
  - Hard-coded FFT/kernel length (`32`) and fixed passband bins; not parameterized by desired Hz band.
  - `g_error`/`g_warning` on bus messages can be abrupt for sample code.
  - Deprecated value container may break or require migration on newer GLib/GStreamer APIs.
  - Latency assumption (`kernel_len/2`) is specific to this kernel-generation method.
- **Study notes**:
  - Good reference for FIR design-by-frequency-domain and practical windowing.
  - Useful pattern: recompute coefficients on format/rate changes instead of static initialization.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/audiofx/iirfilter-example.c`

- **Purpose**: Demonstrates a simple **first-order low-pass IIR** applied to white noise using `audioiirfilter`.
- **Important symbols/configuration**:
  - `#define CUTOFF (4000.0)` Hz.
  - `on_rate_changed(...)` computes pole term:
    - `x = exp(-2π * (CUTOFF / rate))` when Nyquist (`rate/2`) exceeds cutoff, else `0`.
  - Sets filter coefficients via deprecated `GValueArray`:
    - `"a"` gets `[1 - x]`
    - `"b"` gets `[x]`
  - Pipeline: `audiotestsrc(wave=5) -> audioiirfilter -> audioconvert -> autoaudiosink`.
- **Dependencies**:
  - GStreamer core (`gst/gst.h`), `libm` (`exp`, `G_PI` usage through GLib macros).
  - Same deprecated API suppression macro for `GValueArray`.
- **Integration role**:
  - Companion example to FIR sample; shows runtime coefficient update model for IIR element based on actual negotiated sample rate.
- **Risks/limitations**:
  - Single-pole filter only; gentle roll-off and limited selectivity.
  - Coefficient mapping (`a`/`b`) relies on element-specific convention; misuse can destabilize or alter response.
  - No explicit caps/rate forcing, so behavior depends on negotiated downstream format.
  - Deprecated GLib container usage.
- **Study notes**:
  - Clear minimal template for dynamic IIR coefficient assignment.
  - Illustrates Nyquist guard (`rate/2 > cutoff`) to avoid invalid normalized cutoff.

---

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/audiofx/meson.build`

- **Purpose**: Builds two non-installed example executables for audio filter demos.
- **Important symbols/configuration**:
  - Targets: `firfilter-example` and `iirfilter-example`.
  - Common compile flags: `c_args : gst_plugins_good_args`, `include_directories : [configinc]`.
  - `install: false` marks them as test/examples, not shipped binaries.
- **Dependencies**:
  - `firfilter-example`: `gstfft_dep`, `gst_dep`, `libm`.
  - `iirfilter-example`: `gst_dep`, `libm` (no FFT dependency).
- **Integration role**:
  - Hooks example sources into the `gst-plugins-good` Meson build graph; dependency split reflects actual source requirements.
- **Risks/limitations**:
  - Buildability assumes these dependency objects are defined in parent Meson context.
  - No conditional guards here; platform/dependency gating is expected upstream.
- **Study notes**:
  - Good small reference for per-target dependency differences in Meson within one examples directory.


# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/spectrum/spectrum-example.c

Source group: `group-025096-82b88fec7d42`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/spectrum/demo-audiotest.c`
- **Purpose:** GTK visual spectrum demo driven by `audiotestsrc`; lets you change tone frequency and toggle “fast” FFT-friendly band sizing.
- **Key symbols/config:**
  - Globals: `spect_height`, `spect_bands`, `height_scale`, `fast`, `drawingarea`, `bands_used`, `sync_clock`.
  - `update_spectrum_bands()` optionally rounds band count via `gst_fft_next_fast_length()` and updates both UI label and `spectrum` element property.
  - `message_handler()` consumes `GST_MESSAGE_ELEMENT` with structure name `"spectrum"`, reads `magnitude` list, and schedules draw at stream time (`running-time + duration/2` or `endtime`) using pipeline clock.
- **Dependencies:** GStreamer core (`gst`), FFT helper (`gst/fft`), GTK/GDK/Cairo; default sink macro `DEFAULT_AUDIOSINK` (`autoaudiosink`).
- **Integration role:** Interactive reference app in `tests/examples/spectrum` showing timed UI rendering of analyzer messages and dynamic reconfiguration of `spectrum` bands.
- **Risks/limitations:**
  - Uses deprecated GTK drawing APIs (`gdk_cairo_create`, paint rect begin/end).
  - “Fast” mode intentionally over-computes bands but only draws first `spect_bands` (not full data).
  - Global mutable `spect_bands` + async clock callback can desync from message payload size; potential `NULL` from `gst_value_list_get_value()` is not checked before `g_value_get_float()`.
- **Study notes:** Good example of clock-aligned visualization (`gst_clock_id_wait_async`) rather than immediate bus-thread drawing.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/spectrum/demo-osssrc.c`
- **Purpose:** Live-input spectrum visualizer (default source `alsasrc`) with GTK bar display.
- **Key symbols/config:**
  - Globals: `spect_height`, `spect_bands`, `height_scale`, `drawingarea`, `sync_clock`.
  - `on_configure_event()` resizes display model and pushes new `bands` to `spectrum`.
  - `message_handler()` same timing pattern as audiotest demo, reading `"magnitude"` and scheduling deferred UI draw.
- **Dependencies:** GStreamer core + GTK/GDK/Cairo; default source macro `DEFAULT_AUDIOSRC` (`alsasrc`), sink is `fakesink`.
- **Integration role:** Minimal real-capture variant of the spectrum visualization path (no tone generator, no extra controls).
- **Risks/limitations:**
  - Same deprecated GTK drawing APIs.
  - Same unchecked list element access in spectrum parsing.
  - No conversion element (`audioconvert`) may reduce robustness with some source formats/devices.
  - Filename says `osssrc` but default is ALSA, which can confuse expectations.
- **Study notes:** Useful for understanding message-driven visualization with real audio capture and no playback path.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/spectrum/meson.build`
- **Purpose:** Builds three non-installed example binaries for spectrum plugin demos.
- **Important config:**
  - `demo-audiotest` depends on `gstfft_dep`, `gst_dep`, `gtk_dep`.
  - `demo-osssrc` and `spectrum-example` depend on `gst_dep`, `gtk_dep`.
  - Shared compile args `gst_plugins_good_args` and include dir `configinc`.
  - `install: false` for all targets (test/example only).
- **Dependencies/integration:** Declares exact link-time requirements and confirms FFT helper is only needed by `demo-audiotest`.
- **Risks:** Example binaries are build-only artifacts; if CI/test harness expects installed tools, they will not exist system-wide.
- **Study notes:** Fast way to map which sample needs which GStreamer submodule.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-good/tests/examples/spectrum/spectrum-example.c`
- **Purpose:** Console-only spectrum message example printing per-band magnitude and phase from a controlled test tone.
- **Key symbols/config:**
  - `spect_bands = 20`, `AUDIOFREQ = 32000`.
  - Pipeline: `audiotestsrc(wave=0,freq=6000)` → `audioconvert` → `spectrum` → `fakesink(sync=true)`.
  - `spectrum` properties: `bands`, `threshold=-80`, `post-messages=true`, `message-phase=true`.
  - Uses filtered link with caps `audio/x-raw, rate=32000`.
  - `message_handler()` prints `endtime`, then per-band magnitude/phase and computed representative frequency.
- **Dependencies:** GStreamer core + GLib main loop; no GTK UI.
- **Integration role:** Baseline functional sample for spectrum element message format (including phase data), suited to debugging/logging.
- **Risks/limitations:**
  - Runs indefinitely (`audiotestsrc` + `g_main_loop_run` with no quit condition).
  - Frequency computation is approximate display math, not documented as exact bin-center derivation.
  - High message volume can spam output/perf depending on spectrum interval defaults.
- **Study notes:** Clear reference for reading `GValue` lists (`"magnitude"`, `"phase"`) from `GST_MESSAGE_ELEMENT` structures.


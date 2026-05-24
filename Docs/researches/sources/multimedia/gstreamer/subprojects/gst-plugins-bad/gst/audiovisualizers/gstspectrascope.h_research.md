# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/audiovisualizers/gstspectrascope.h

Source group: `group-024435-e4a585daa9f9`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/audiovisualizers/README`
- **Purpose**: Design/roadmap note for the audiovisualizer subsystem and its baseclass behavior (audio-rate input to video-rate rendering), plus test pipelines.
- **Important symbols/configuration**:
  - Mentions helper API in `gstdrawhelpers.h` (`draw_point/draw_line`, possible future draw helpers).
  - Notes shader/mixing ideas (`can_mix`, extra buffer for alpha-capable effects).
  - Debug/testing env knobs: `GST_DEBUG="*:2,*scope*:4"`, `GST_PLUGIN_PATH=...`.
  - Sample pipelines for `wavescope`, `spacescope`, `spectrascope`, `synaescope` across old/new GStreamer CLI variants.
- **Dependencies**: Conceptual dependency on `GstAudioVisualizer` base behavior and downstream video effects (`vertigotv`, `edgetv`, mixers/alpha/videoconvert).
- **Integration role**: Historical intent and operational usage guide; explains why scope elements can be chained with geometric/effect elements.
- **Risks**:
  - Contains stale planning/TODO content and 0.10-era commands; can mislead if treated as current API contract.
  - Proposed APIs/features are not guaranteed implemented.
- **Study notes**: Use as context, not source of truth; verify behavior against current `.c/.h` and element docs.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/audiovisualizers/gstdrawhelpers.h`
- **Purpose**: Macro-based pixel/line drawing helpers for visualizer renderers.
- **Important symbols/configuration**:
  - `draw_dot`, `draw_dot_c` (OR-composite), `draw_dot_aa` (fractional additive blend, alpha ignored).
  - `draw_line`, `draw_line_aa` (interpolated plotting + 2x2 AA coverage).
  - FIXME explicitly notes missing alpha-respecting variants.
- **Dependencies**: GLib/GStreamer macro style (`G_STMT_START/END`, `MIN`, GLib integer types), callers provide raw `guint32*` framebuffer and stride.
- **Integration role**: Shared primitive layer used by scopes (`wavescope`, `spacescope`) for fast software rasterization.
- **Risks**:
  - No bounds checks inside macros; safety relies on caller clamping.
  - Macro arguments may evaluate multiple times; caller must avoid side-effect expressions.
  - AA math is simplistic and additive; visual artifacts/overbright possible.
- **Study notes**: Treat as performance-oriented low-level API; correctness depends on upstream coordinate clamping.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/audiovisualizers/gstspacescope.c`
- **Purpose**: `spacescope` element implementation; stereo phase-space plot (L→x, R→y).
- **Important symbols/configuration**:
  - Pads:
    - Sink: `audio/x-raw`, S16 native-endian, interleaved, 2ch, 8k–96k, mask `0x3`.
    - Src: video `xRGB`/`BGRx` by endianness.
  - Property `style` enum: `dots`, `lines`, `color-dots`, `color-lines`.
  - Runtime dispatch via `scope->process` set in `set_property`.
  - Filter constants/macros for color modes: `CUTOFF_1`, `CUTOFF_2`, `RESONANCE`, `filter(il,ir)`.
- **Dependencies**: `GstAudioVisualizer` class hooks (`render`), `gstdrawhelpers.h`, GLib type system/plugin registration.
- **Integration role**: Registered as `spacescope`; consumes mapped audio buffer and paints directly into output video frame plane.
- **Risks**:
  - `render_dots`/`render_lines` do not clamp coordinates before `draw_*`; potential OOB writes if mapped coords exceed frame bounds.
  - `gst_buffer_map` return value not checked before use.
  - Style-dependent function pointer requires property initialization path; default relies on construct-time property behavior.
- **Study notes**: Color modes persist filter state in instance fields across frames, giving temporal continuity.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/audiovisualizers/gstspacescope.h`
- **Purpose**: Type/interface declaration for `GstSpaceScope`.
- **Important symbols/configuration**:
  - Standard GObject/GStreamer type macros.
  - `GstSpaceScopeProcessFunc` signature used for style-specific render backends.
  - Instance state: `process`, `style`, and filter state scalars (`f1*`, `f2*` for L/R low-mid-high-like components).
- **Dependencies**: `gst/pbutils/gstaudiovisualizer.h`.
- **Integration role**: Shared contract between class init/property logic and render functions in `.c`.
- **Risks**: Filter/process fields are internal but in public struct layout; ABI sensitivity if altered.
- **Study notes**: Confirms color rendering state is per-element and frame-persistent.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/audiovisualizers/gstspectrascope.c`
- **Purpose**: `spectrascope` element; renders frequency spectrum as vertical bars/intensity trails.
- **Important symbols/configuration**:
  - `setup` computes FFT sizing from video width:
    - `num_freq = width + 1`
    - `req_spf = num_freq * 2 - 2`
    - allocates `GstFFTS16` + `freq_data`.
  - `render`:
    - maps audio, mixes channels to mono, applies Hamming window, FFT, magnitude-per-bin draw.
    - Uses `add_pixel` saturating per-channel addition for trail brightness.
- **Dependencies**: `gstfft` (`gst_fft_s16_*`), `GstAudioVisualizer`, `libm` (`sqrt`), raw frame access.
- **Integration role**: Registered `spectrascope`; `setup` ties audio sample requirement to negotiated video geometry.
- **Risks**:
  - Per-frame `g_memdup2` copy for mono buffer may be expensive.
  - `gst_buffer_map` unchecked for success.
  - FFT bin mapping is linear; comment hints better log mapping not implemented.
- **Study notes**: Bottom-line brightening is explicit to keep visibility with move/shader modes.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/audiovisualizers/gstspectrascope.h`
- **Purpose**: Type declaration for `GstSpectraScope`.
- **Important symbols/configuration**:
  - Instance fields: `GstFFTS16 *fft_ctx`, `GstFFTS16Complex *freq_data`.
  - Standard type macros + register declare.
- **Dependencies**: `gstaudiovisualizer` and `gstffts16`.
- **Integration role**: Holds persistent FFT resources managed by setup/finalize in `.c`.
- **Risks**: Resource lifetime correctness depends on setup/finalize discipline.
- **Study notes**: Minimal stateful design compared with wave/space/synae variants.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/audiovisualizers/gstsynaescope.c`
- **Purpose**: `synaescope` element; stereo FFT-based “star cloud” visualization using phase/out-of-phase characteristics.
- **Important symbols/configuration**:
  - `init` precomputes:
    - `colors[256]` palette via `PEAKIFY`.
    - `shade[256]` decay table (`i * 200 >> 8`).
  - `setup` sizes FFT from video height (`num_freq = height + 1`), sets `req_spf`, allocates per-channel FFT/output/sample buffers.
  - `render`:
    - deinterleaves stereo samples.
    - FFT per channel (windowing calls present but commented out).
    - per-frequency star placement/brightness (`clarity`, `br1/br2`), with center + cross-shaped shaded falloff.
- **Dependencies**: `gstfft`, `libm`, `GstAudioVisualizer`, raw pixel math via local `add_pixel`.
- **Integration role**: Registered as `synaescope`; more analysis-heavy visualizer compared with direct waveform plotting.
- **Risks**:
  - Potential divide-by-zero in `clarity` term: denominator `(ll + rr)` can be zero for silent bins.
  - `x = r * w / fc` risks invalid value if `fc == 0`.
  - `gst_buffer_map` unchecked.
  - Windowing disabled may increase spectral leakage/noise sensitivity.
- **Study notes**: Uses height as frequency axis driver, unlike spectrascope (width-driven).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/audiovisualizers/gstsynaescope.h`
- **Purpose**: Type declaration for `GstSynaeScope`.
- **Important symbols/configuration**:
  - Persistent DSP/render buffers:
    - `fft_ctx`, `freq_data_l/r`, `adata_l/r`.
    - `colors[256]`, `shade[256]`.
- **Dependencies**: `gstaudiovisualizer`, `gstffts16`.
- **Integration role**: Encapsulates state needed for per-frame FFT + procedural star rendering.
- **Risks**: Memory footprint grows with requested sample count; relies on setup/finalize balance.
- **Study notes**: Header reveals precomputed LUT-heavy rendering strategy.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/audiovisualizers/gstwavescope.c`
- **Purpose**: `wavescope` oscilloscope-style waveform visualizer with monochrome and filtered color variants.
- **Important symbols/configuration**:
  - Same sink/src caps pattern as other scopes.
  - Property `style` enum and `scope->process` dispatch.
  - `setup` allocates filter state array `flt` sized `6 * channels`.
  - Renderers:
    - `render_dots` / `render_lines`: waveform per channel.
    - `render_color_*`: 2-stage filter (`filter(in)` macro) to derive RGB traces.
- **Dependencies**: `GstAudioVisualizer`, shared `gstdrawhelpers.h`.
- **Integration role**: Registered `wavescope`; general-purpose time-domain display and common baseline visualizer.
- **Risks**:
  - `render_dots`/`render_lines` do not clamp y before `draw_*`; possible OOB writes on extrema.
  - In `render_color_lines`, sample index progression (`s += channels`) happens after drawing loop body; filter input may reuse same sample unexpectedly (worth verifying behavior carefully).
  - `gst_buffer_map` unchecked.
- **Study notes**: Color modes maintain per-channel filter memory (`flt += 6`) enabling smooth multi-band traces.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/audiovisualizers/gstwavescope.h`
- **Purpose**: Type declaration for `GstWaveScope`.
- **Important symbols/configuration**:
  - `GstWaveScopeProcessFunc` dispatch hook.
  - Instance fields: `process`, `style`, `gdouble *flt` filter state.
- **Dependencies**: `gstaudiovisualizer`.
- **Integration role**: Public struct backing style switching and channel-wise filter storage in `.c`.
- **Risks**: `flt` is dynamically allocated; must be kept consistent with negotiated channel count.
- **Study notes**: Design parallels `spacescope` but with dynamically sized filter state.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/audiovisualizers/meson.build`
- **Purpose**: Build/install definition for audiovisualizer plugin library.
- **Important symbols/configuration**:
  - `audiovis_sources` includes `plugin.c` + four element implementations.
  - Feature gate: `if get_option('audiovisualizers').disabled() subdir_done()`.
  - Builds shared plugin `gstaudiovisualizers`.
  - Dependencies: `gstbase_dep`, `gstpbutils_dep`, `gstaudio_dep`, `gstvideo_dep`, `gstfft_dep`, `libm`.
  - Adds source/header paths into `plugin_sources` map for docs/introspection plumbing.
- **Dependencies**: Meson options and global plugin install variables (`plugins_install_dir`, `gst_plugins_bad_args`).
- **Integration role**: Connects source set into gst-plugins-bad build graph and plugin installation.
- **Risks**: Missing/incorrect option enabling or dependency resolution disables entire scope plugin set.
- **Study notes**: Confirms FFT + math linkage required because `spectrascope/synaescope` use FFT/sqrt.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/audiovisualizers/plugin.c`
- **Purpose**: GStreamer plugin entry point registering all audiovisualizer elements.
- **Important symbols/configuration**:
  - `plugin_init()` calls `GST_ELEMENT_REGISTER(...)` for `spacescope`, `spectrascope`, `synaescope`, `wavescope`.
  - `GST_PLUGIN_DEFINE` metadata:
    - name `audiovisualizers`
    - description “Creates video visualizations of audio input”
    - license `LGPL`.
- **Dependencies**: Element headers and GStreamer plugin macros.
- **Integration role**: Single runtime registration hub; without it elements are not discoverable via registry.
- **Risks**:
  - Uses `ret |= ...` pattern from initial `FALSE`; this returns success if any registration succeeds, not necessarily all.
- **Study notes**: Good file to inspect first when debugging element discovery/loading issues.


# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/equalizer/GstIirEqualizer10Bands.prs

Source group: `group-024983-df926eb74984`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/equalizer/GstIirEqualizer10Bands.prs`
- **Purpose**: Preset bank for `GstIirEqualizer10Bands` (`GstPreset` data file).
- **Important config**: INI-style sections; `[_presets_]` declares `version=0.10`, `element-name=GstIirEqualizer10Bands`; each preset sets `band0..band9` gain values (dB-like control values).
- **Dependencies**: Consumed by GStreamer preset loading (`GST_PRESET_PATH`/installed preset dir).
- **Integration role**: Provides user-facing named EQ curves (e.g., `rock`, `techno`, `party`) without app-side manual band tuning.
- **Risks**: Values include > `+12` (e.g., `band9=18` in `more treble`) while property specs clamp to `[-24,+12]`; effective runtime values may be clipped vs preset intent.
- **Study notes**: Good reference for intended tonal profiles and expected band ordering for 10-band element.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/equalizer/GstIirEqualizer3Bands.prs`
- **Purpose**: Presets for `GstIirEqualizer3Bands`.
- **Important config**: Two presets (`more bass`, `more trebble`) over `band0..band2`.
- **Dependencies**: Same GstPreset discovery/install path behavior.
- **Integration role**: Minimal quick-start presets for simple 3-band UI/use cases.
- **Risks**: Preset name typo (`trebble`) is part of external preset API surface; renaming may break users/scripts expecting this key.
- **Study notes**: Shows deliberately small preset surface compared with 10-band variant.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/equalizer/gstiirequalizer.c`
- **Purpose**: Core DSP/base class for IIR equalizer elements (nbands/3bands/10bands).
- **Important symbols/config**
  - `GstIirEqualizerBand` child object: `gain`, `freq`, `bandwidth`, `type` (`peak`, `low-shelf`, `high-shelf`).
  - `ALLOWED_CAPS`: interleaved `audio/x-raw`, formats `S16/F32/F64`, rate `[1000,MAX]`, channels `[1,MAX]`.
  - `gst_iir_equalizer_compute_frequencies()`: logarithmically spaces bands from `LOWEST_FREQ` to `HIGHEST_FREQ`, first/last as shelves, middle as peaks.
  - `setup_*_filter()`: RBJ biquad coefficient generation; `update_coefficients()` refreshes all bands.
  - Macro-generated sample processors per format with per-band/per-channel state history.
- **Dependencies**: GStreamer core/base/audio APIs, GLib object/threading, libm (`pow/tan/cos/sqrt/floor`), child-proxy + preset interfaces.
- **Integration role**: Shared engine used by concrete elements; handles runtime control sync, coefficient updates, in-place audio transform.
- **Risks**
  - In-code `FIXME`: band iteration during control sync is not thread-safe.
  - Locking contract comments require transform lock for `set_passthrough()`/`update_coefficients()`; correctness depends on call context discipline.
  - Integer path floors/clamps output, so quantization behavior differs from float paths.
  - `sprintf(name, "band%u", i)` into fixed 20-byte buffer is safe for current max bands (64) but is legacy-style API usage.
- **Study notes**: Main file to understand behavior/perf; read alongside headers and subtype wrappers to map property forwarding to DSP internals.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/equalizer/gstiirequalizer.h`
- **Purpose**: Public/internal base declarations for equalizer family.
- **Important symbols/config**
  - Element register declarations: `equalizer_nbands`, `equalizer_3bands`, `equalizer_10bands`.
  - `LOWEST_FREQ=20.0`, `HIGHEST_FREQ=20000.0`.
  - `GstIirEqualizer` struct fields: `bands_lock`, `bands`, `freq_band_count`, `history`, `history_size`, `need_new_coefficients`, `process`.
  - API: `gst_iir_equalizer_compute_frequencies()`, `equalizer_element_init()`.
- **Dependencies**: `gst/audio/gstaudiofilter.h` and GObject type system.
- **Integration role**: Contract between core DSP implementation and concrete element subclasses.
- **Risks**: Struct layout is effectively internal; unsafe external poking would be ABI-fragile.
- **Study notes**: Best quick map of state lifecycle and extension points.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/equalizer/gstiirequalizer10bands.c`
- **Purpose**: Concrete `equalizer-10bands` element built on base equalizer.
- **Important symbols/config**
  - Registers element via `GST_ELEMENT_REGISTER_DEFINE_WITH_CODE`.
  - Exposes properties `band0..band9` with nominal center labels (29 Hz … 15011 Hz), range `[-24,+12]`, controllable.
  - `init`: calls `gst_iir_equalizer_compute_frequencies(equ, 10)`.
  - Property get/set forwards to child-band gain (`bandN::gain`) through `GstChildProxy`.
- **Dependencies**: Base class (`gstiirequalizer.*`), GStreamer element/property system.
- **Integration role**: User-friendly fixed 10-band facade over generic band objects/DSP.
- **Risks**: Display labels are static text; actual computed centers come from logarithmic split and must stay aligned conceptually.
- **Study notes**: Pattern template for any future fixed-band variant.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/equalizer/gstiirequalizer10bands.h`
- **Purpose**: Type declarations/macros for `GstIirEqualizer10Bands`.
- **Important symbols/config**: GType macros, subclass/class structs embedding `GstIirEqualizer`.
- **Dependencies**: Includes base header.
- **Integration role**: Compile-time type integration for plugin registration and subclassing.
- **Risks**: Minimal; standard GObject boilerplate.
- **Study notes**: Confirms no extra instance data beyond base class.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/equalizer/gstiirequalizer3bands.c`
- **Purpose**: Concrete `equalizer-3bands` element.
- **Important symbols/config**
  - Properties `band0..band2` (110 Hz, 1100 Hz, 11 kHz labels), controllable, `[-24,+12]`.
  - `init`: `gst_iir_equalizer_compute_frequencies(equ, 3)`.
  - Property forwarding uses `GstChildProxy` to `bandN::gain`.
- **Dependencies**: Same base equalizer and GStreamer property/element machinery.
- **Integration role**: Simpler coarse EQ UI/API while reusing same DSP core.
- **Risks**: Property title/description text has slight inconsistency (`"110 Hz"` title vs `"100 Hz"` in description for band0).
- **Study notes**: Mirrors 10-band wrapper with reduced property surface.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/equalizer/gstiirequalizer3bands.h`
- **Purpose**: Type declarations/macros for `GstIirEqualizer3Bands`.
- **Important symbols/config**: GType helper macros and thin subclass struct.
- **Dependencies**: Base header.
- **Integration role**: Enables registration/instantiation as separate element type.
- **Risks**: None beyond typical macro/type consistency requirements.
- **Study notes**: Pure boilerplate; behavior lives in base + `.c` wrapper.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/equalizer/gstiirequalizernbands.c`
- **Purpose**: Fully parametric `equalizer-nbands` element (1..64 bands).
- **Important symbols/config**
  - Property `num-bands` (`uint`, min 1, max 64, default 10, `CONSTRUCT`).
  - `set_property`: recomputes bands via `gst_iir_equalizer_compute_frequencies`.
  - `get_property`: returns current `freq_band_count`.
  - `init`: starts with 10 bands.
- **Dependencies**: Base equalizer core; GObject property system.
- **Integration role**: Flexible front-end for advanced use (apps can tune each child band’s `freq/bandwidth/gain`).
- **Risks**: Changing `num-bands` reallocates band objects/history; callers holding old child refs or assumptions about indices must handle topology changes carefully.
- **Study notes**: This is the primary programmable variant; docs include practical child-proxy usage pattern.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/equalizer/gstiirequalizernbands.h`
- **Purpose**: Type declarations for `GstIirEqualizerNBands`.
- **Important symbols/config**: GType macros; subclass embeds base struct.
- **Dependencies**: Base header include.
- **Integration role**: Type bridge for the dynamic-band element.
- **Risks**: Boilerplate-only.
- **Study notes**: Confirms no extra per-instance state in subtype.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/equalizer/gstiirequalizerplugin.c`
- **Purpose**: Plugin entry point and element registration.
- **Important symbols/config**
  - `plugin_init()` registers `equalizer_nbands`, `equalizer_3bands`, `equalizer_10bands`.
  - `GST_PLUGIN_DEFINE(...)` metadata: plugin name `equalizer`, description “GStreamer audio equalizers”.
- **Dependencies**: GStreamer plugin framework; registration declarations from `gstiirequalizer.h`.
- **Integration role**: Connects compiled library to runtime plugin discovery and factory creation.
- **Risks**: `ret |= ...` means init succeeds if **any** element registers; partial registration can still return success.
- **Study notes**: Verify intended success semantics against other plugins (often all registrations must succeed).

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-good/gst/equalizer/meson.build`
- **Purpose**: Build/install rules for equalizer plugin and preset data.
- **Important symbols/config**
  - `eq_sources`/`eq_headers` define compilation + doc source aggregation.
  - Option gate: `if get_option('equalizer').disabled() subdir_done()`.
  - Library target `gstequalizer` with deps: `gstbase_dep`, `gstaudio_dep`, `libm`.
  - Installs presets `GstIirEqualizer3Bands.prs`, `GstIirEqualizer10Bands.prs` to `presetdir`.
  - Adds dev env: prepends `GST_PRESET_PATH` to source dir.
- **Dependencies**: Meson, gst-plugins-good build vars (`gst_plugins_good_args`, include dirs, install dirs).
- **Integration role**: Ensures plugin binary and preset files are both available in install and developer environments.
- **Risks**: `eq_sources` lists `gstiirequalizerplugin.c` twice; depending on Meson dedup behavior this can be redundant or problematic.
- **Study notes**: Preset discoverability during development is explicitly handled via `GST_PRESET_PATH`, useful for testing preset edits without install.


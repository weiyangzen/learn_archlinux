# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/audiofxbad/gstaudiochannelmix.c

Source group: `group-024432-a0ae26232ae7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/audiofxbad/gstaudiochannelmix.c`
- **Purpose:** Implements `audiochannelmix`, an in-place stereo matrix mixer for raw 16-bit interleaved audio (`L' = ll*L + rl*R`, `R' = lr*L + rr*R`), mainly for reconstructing balanced stereo from one-sided input.
- **Important symbols/config:**
  - Type/registration: `G_DEFINE_TYPE_WITH_CODE(...)`, `GST_ELEMENT_REGISTER_DEFINE(audiochannelmix, ...)`.
  - GObject properties: `left-to-left`, `left-to-right`, `right-to-left`, `right-to-right` (`double`, controllable at runtime).
  - Pad caps hard-locked to `audio/x-raw, format=S16LE, channels=2, layout=interleaved`.
  - Processing path: `gst_audio_channel_mix_transform_ip()` maps buffer RW, iterates frames, `rint()` + `CLAMP` to `gint16`.
- **Dependencies:** GStreamer core (`gst/gst.h`), audio filter base (`gst/audio/gstaudiofilter.h`), math library (`rint`, linked via `libm` in Meson).
- **Integration role:** Core DSP implementation used by plugin entry (`audiofxbad`) and exposed as a pipeline element.
- **Risks/edge cases:**
  - No check of `gst_buffer_map()` return value.
  - Property values are unbounded doubles; extreme gains clip heavily.
  - Potential property-update vs processing race (no locking/atomic snapshot beyond local copy at function start).
  - Only supports stereo `S16LE`; no float/24-bit/multichannel support.
- **Study notes:** Matrix design is minimal and readable; good reference for a tiny `GstAudioFilter` with runtime-controllable coefficients.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/audiofxbad/gstaudiochannelmix.h`
- **Purpose:** Declares `GstAudioChannelMix` type, class, instance fields (4 gain coefficients), and element registration symbol.
- **Important symbols/config:**
  - Type macros: `GST_TYPE_AUDIO_CHANNEL_MIX`, cast/check helpers.
  - Struct layout: extends `GstAudioFilter`, stores four `double` gain members.
  - API: `gst_audio_channel_mix_get_type()`, `GST_ELEMENT_REGISTER_DECLARE(audiochannelmix)`.
- **Dependencies:** `gst/audio/gstaudiofilter.h` and GLib type system macros.
- **Integration role:** Shared contract between implementation and plugin registration unit.
- **Risks/edge cases:**
  - Macro bug: `GST_IS_AUDIO_CHANNEL_MIX_CLASS(obj)` uses `klass` in body, likely a typo and compile/usage hazard.
- **Study notes:** Old-style GObject macros/struct inheritance pattern; useful when tracing plugin ABI surface.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/audiofxbad/gstaudiofxbad.c`
- **Purpose:** Plugin entry point for the `audiofxbad` module.
- **Important symbols/config:**
  - `plugin_init()` registers the `audiochannelmix` element via `GST_ELEMENT_REGISTER(audiochannelmix, plugin)`.
  - `GST_PLUGIN_DEFINE(...)` publishes plugin metadata/version/license/package origin.
- **Dependencies:** Generated config header plus `gstaudiochannelmix.h`.
- **Integration role:** Connects compiled shared object to GStreamer plugin loader and makes the element discoverable.
- **Risks/edge cases:** Single-element registration; failure in registration makes plugin init fail entirely.
- **Study notes:** Canonical minimal GStreamer plugin bootstrap file.

### FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/audiofxbad/meson.build`
- **Purpose:** Build definition for the `gstaudiofxbad` plugin library and doc-source bookkeeping.
- **Important symbols/config:**
  - Sources: `gstaudiofxbad.c`, `gstaudiochannelmix.c`; headers include `gstaudiochannelmix.h`.
  - Option gate: `if get_option('audiofxbad').disabled() subdir_done()`.
  - Library target: `library('gstaudiofxbad', ...)`, installed to `plugins_install_dir`.
  - Dependencies: `gstbase_dep`, `gstaudio_dep`, `libm`; compile args `gst_plugins_bad_args`.
  - Adds entries to `plugin_sources` for docs/introspection tooling.
- **Dependencies:** Meson build system + parent project variables/options.
- **Integration role:** Controls whether/where the plugin is built and installed as part of gst-plugins-bad.
- **Risks/edge cases:** Feature availability depends on Meson option `audiofxbad`; disabled option silently omits plugin.
- **Study notes:** Shows standard gst-plugins-bad pattern: source list + optional docs mapping + shared plugin target.


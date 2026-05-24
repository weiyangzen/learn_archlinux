# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/freeverb/GstFreeverb.prs

Source group: `group-024454-dd6c8c6102b2`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/freeverb/GstFreeverb.prs`
- **Purpose:** Preset bundle for the `GstFreeverb` element via GStreamer Preset interface (`GST_TYPE_PRESET`).
- **Important configuration:** Declares `_presets_` metadata (`element-name=GstFreeverb`, version `1.5.0.1`) and 3 named presets: `cathedral`, `engine room`, `small room`.
- **Parameter surface:** Presets map directly to runtime properties in code: `room-size`, `damping`, `width`, `level`.
- **Integration role:** Installed by Meson into `presetdir`; also picked up in dev via `GST_PRESET_PATH`.
- **Risks:** Version is static/manual; drift risk if defaults/property semantics change without preset update.
- **Study notes:** Good quick reference for intended tonal ranges (wide wet halls vs narrower/ drier small-room settings).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/freeverb/gstfreeverb.c`
- **Purpose:** Full implementation of the `freeverb` GStreamer audio effect element (reverb/room simulation), wrapping classic Freeverb DSP in `GstBaseTransform`.
- **Important symbols/configuration:**
  - Element/type registration: `G_DEFINE_TYPE_WITH_CODE`, `GST_ELEMENT_REGISTER_DEFINE`, `GST_PLUGIN_DEFINE`.
  - Properties: `room-size`, `damping`, `width`, `level` (`GST_PARAM_CONTROLLABLE`).
  - Caps: sink accepts interleaved mono/stereo `S16` or `F32`; src always stereo.
  - DSP constants: comb/allpass counts (`numcombs=8`, `numallpasses=4`), tuning delays, `DC_OFFSET`, wet/dry scaling.
  - Processing dispatch table: `process_functions[channels][format]`.
- **Dependencies:** GLib/GObject, `gst/gst.h`, `gst/base/gstbasetransform.h`, audio info/caps helpers, math (`fabs`), C stdlib/string.
- **Integration role:**
  - Negotiates caps and picks processing function in `gst_freeverb_set_caps`.
  - Reinitializes delay-line model per negotiated sample rate (`gst_freeverb_init_rev_model`).
  - Handles GAP/DISCONT and parameter automation in `gst_freeverb_transform`.
- **Risks:**
  - Caps allow sample rate down to `1`; scaled delay lengths cast to `gint` could become zero/invalid at very low rates.
  - Float drained detection uses exact zero comparison (`fabs(x) > 0`); practical “fully drained” state may rarely be reached.
  - Frequent reinit on caps change resets reverb tail (audible discontinuity expected).
  - In-file FIXME notes incomplete channel-mode coverage (mono->mono/stereo->mono not implemented).
- **Study notes:** Core signal path is classic Freeverb: parallel comb accumulation per channel, then serial allpass diffusion, then wet/dry stereo mix with width crossfeed.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/freeverb/gstfreeverb.h`
- **Purpose:** Public/internal header defining `GstFreeverb` object layout, type macros, and process function signature.
- **Important symbols/configuration:**
  - Type macros: `GST_TYPE_FREEVERB`, cast/check helpers.
  - `GstFreeverbProcessFunc` function pointer for format/channel-specific DSP.
  - Instance fields: user-facing params (`room_size`, `damping`, `pan_width`, `level`), `process`, negotiated `GstAudioInfo`, `drained`, private state pointer.
  - Registration declarations: `gst_freeverb_get_type`, `GST_ELEMENT_REGISTER_DECLARE(freeverb)`.
- **Dependencies:** `gst/gst.h`, `gst/audio/audio.h`, `gst/base/gstbasetransform.h`.
- **Integration role:** Contract between plugin implementation and type system; enables runtime dispatch and element registration linkage.
- **Risks:** Struct contains mutable runtime state; external misuse is unlikely but header exposes layout (ABI sensitivity inside plugin tree).
- **Study notes:** Useful map for what state is “control-plane” vs DSP-private (`GstFreeverbPrivate`).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/freeverb/meson.build`
- **Purpose:** Build/install wiring for the `gstfreeverb` plugin and its preset data.
- **Important symbols/configuration:**
  - Builds shared library `gstfreeverb` from `gstfreeverb.c`.
  - Depends on `gstbase_dep` and `gstaudio_dep`; uses `gst_plugins_bad_args`, `configinc`.
  - Feature gate: `if get_option('freeverb').disabled() subdir_done()`.
  - Installs `GstFreeverb.prs` to `presetdir`.
  - Adds dev environment override: prepends `GST_PRESET_PATH` to current source dir.
- **Integration role:** Registers plugin sources for docs/introspection bookkeeping (`plugin_sources` map) and appends built lib to global `plugins`.
- **Risks:** Preset discovery depends on correct install/devenv path; packaging mistakes can silently drop presets while plugin still loads.
- **Study notes:** This file is the bridge between DSP code and runtime discoverability (plugin binary + preset files).


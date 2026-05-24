# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/wildmidi/gstwildmididec.h

Source group: `group-024356-d7e6e46eccea`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/wildmidi/README`

- **Purpose**: Minimal pointer to the MIDI file format reference used by this plugin area.
- **Important symbols/config**: No code; includes one external spec URL (`jglatt` MIDI file tech page).
- **Dependencies**: Human/documentation dependency on MIDI spec understanding.
- **Integration role**: Developer-facing context for how MIDI input should be interpreted by the decoder implementation.
- **Risks**: Link rot/outdated external reference; no local fallback notes.
- **Study notes**: Treat this as historical context only; verify behavior against current WildMidi + GStreamer code paths.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/wildmidi/gstwildmididec.c`

- **Purpose**: Implements `wildmididec`, a GStreamer non-stream audio decoder element that converts MIDI (`audio/midi`, `audio/riff-midi`) into fixed-format PCM via WildMidi.
- **Important symbols/configuration**:
  - Fixed output format constants: `WILDMIDI_SAMPLE_RATE=44100`, `WILDMIDI_NUM_CHANNELS=2`.
  - Properties:
    - `log-volume-scale` (default `TRUE`)
    - `enhanced-resampling` (default `TRUE`)
    - `reverb` (default `FALSE`)
    - `output-buffer-size` in samples (default `1024`)
  - Global init state: `load_mutex`, `init_refcount`, `wildmidi_initialized`.
  - Config discovery: `gst_wildmidi_get_config_path()` probes `WILDMIDI_CFG`, `~/.wildmidirc`, multiple `/etc/...` WildMidi/TiMidity paths, then `WILDMIDI_CFG` macro default.
  - Core decoder hooks: `load_from_buffer`, `decode`, `seek`, `tell`, duration/subsong queries.
- **Dependencies**:
  - GStreamer core/audio APIs (`GstNonstreamAudioDecoder`, plugin registration macros, buffer mapping/allocation).
  - GLib (`GMutex`, atomics, `g_access`, path/env helpers).
  - WildMidi C API (`WildMidi_Init/OpenBuffer/GetOutput/FastSeek/GetInfo/SetOption/Shutdown`).
  - Platform split for `R_OK`/`unistd.h` vs Windows.
- **Integration role**:
  - Registers plugin (`GST_PLUGIN_DEFINE`) and element (`wildmididec`) with marginal rank for autoplugging in decode paths.
  - Bridges non-stream decoder lifecycle to WildMidi global library lifecycle (reference-counted init/shutdown).
  - Produces steady (non-looping) audio output mode only.
- **Risks / edge cases**:
  - WildMidi init is global and sample-rate-fixed; multiple instances are synchronized, but any future need for per-instance sample rates is structurally blocked.
  - Config-file dependency is strict: missing readable config prevents decode start.
  - `decode()` treats `decoded_size_in_bytes == 0` as EOS/stop without differentiating error vs natural end.
  - Output caps are hardcoded to 44.1kHz stereo S16; downstream must resample/convert if needed.
  - Property changes during playback call `WildMidi_SetOption` under decoder mutex; behavior depends on WildMidi runtime option semantics.
- **Study notes**:
  - Focus on lifecycle coupling: `init`/`finalize` vs `load_from_buffer`/`decode`.
  - Validate seek/tell math paths (`sample <-> GstClockTime`) when auditing sync bugs.
  - Check how `GstNonstreamAudioDecoder` interprets `FALSE` from `decode()` (EOS vs fatal) in surrounding framework code.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/wildmidi/gstwildmididec.h`

- **Purpose**: Public/internal header declaring `GstWildmidiDec` type, class, and registration interface.
- **Important symbols/configuration**:
  - Type macros: `GST_TYPE_WILDMIDI_DEC`, casts/checks.
  - Struct fields in instance:
    - `midi *song` handle (WildMidi object)
    - runtime options: `log_volume_scale`, `enhanced_resampling`, `reverb`
    - `output_buffer_size`
  - Declares `gst_wildmidi_dec_get_type()` and `GST_ELEMENT_REGISTER_DECLARE(wildmididec)`.
- **Dependencies**:
  - `gst/gst.h`
  - `gst/audio/gstnonstreamaudiodecoder.h`
  - `wildmidi_lib.h`
- **Integration role**:
  - Connects plugin C file with GObject/GStreamer type system and WildMidi handle storage.
- **Risks**:
  - Direct inclusion of WildMidi header in type definition couples ABI/build to WildMidi development headers.
- **Study notes**:
  - This header is thin; most behavior is entirely in `.c`. Use it mainly to confirm object layout and exposed properties state storage.

---

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/wildmidi/meson.build`

- **Purpose**: Build-system logic for optional WildMidi plugin compilation and installation.
- **Important symbols/configuration**:
  - Sources/headers lists: `wildmidi_sources`, `wildmidi_headers`.
  - Feature gate: `get_option('wildmidi')`; early `subdir_done()` when disabled.
  - Dependency resolution strategy:
    1. `dependency('WildMIDI', version: '>= 0.4.2', required: false)`
    2. Fallback: header probe + macro version check (`LIBWILDMIDI_VER_MAJOR/MINOR`) + `find_library('WildMidi')` for `0.4.x`.
  - On success: builds `library('gstwildmidi', ...)`, adds to `plugins`.
  - On explicit enable + missing deps: hard error.
- **Dependencies**:
  - Meson compiler/dependency APIs (`cc.has_header`, `cc.get_define`, `cc.find_library`).
  - GStreamer build deps: `gstaudio_dep`, `gstbadaudio_dep`, `gst_plugins_bad_args`, `configinc`.
- **Integration role**:
  - Ensures plugin is conditionally available based on user option and system WildMidi capability.
  - Adds documentation source paths into `plugin_sources` metadata.
- **Risks**:
  - Fallback version logic accepts `0.4.x` by macro check, while primary dependency path asks `>=0.4.2`; slight policy mismatch can admit older patchlevels when pkg-config is absent.
  - Library name case differences (`WildMIDI` pkg-config vs `WildMidi` library) rely on platform packaging consistency.
- **Study notes**:
  - If build failures occur, inspect whether `wildmidi` option is `enabled` vs `auto`.
  - For portability audits, test both pkg-config and fallback code paths on minimal environments.


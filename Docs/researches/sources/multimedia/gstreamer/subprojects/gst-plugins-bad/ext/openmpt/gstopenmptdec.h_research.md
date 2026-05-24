# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/openmpt/gstopenmptdec.h

Source group: `group-024305-919bc1ed9499`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/openmpt/gstopenmptdec.c`
- **Purpose**: Implements `openmptdec`, a `GstNonstreamAudioDecoder` element that decodes tracker/module formats (MOD/XM/IT/S3M/etc.) via libopenmpt into raw PCM (`S16` or `F32`, 1/2/4 channels).
- **Important symbols/config**:
  - Type/registration: `G_DEFINE_TYPE(GstOpenMptDec, ..., GST_TYPE_NONSTREAM_AUDIO_DECODER)`, `GST_ELEMENT_REGISTER_DEFINE(openmptdec, ...)`.
  - Pads/caps: sink `audio/x-mod` with many tracker `type` strings; src `audio/x-raw` interleaved, formats `{S16,F32}`, channels `{1,2,4}`, rate `1..192000`.
  - Properties: `master-gain`, `stereo-separation`, `filter-length`, `volume-ramping`, `output-buffer-size`.
  - Core virtuals wired: load/seek/tell/decode, subsong getters/setters/mode, tags, looping.
  - Version gates: `OPENMPT_API_VERSION_AT_LEAST` selects `openmpt_module_create_from_memory2` and newer ctl accessors.
- **Dependencies**:
  - GStreamer core/audio/tag APIs.
  - `GstNonstreamAudioDecoder` base class contract (locking, output format, buffer allocation, subsong/output mode model).
  - libopenmpt decode/control/metadata APIs and string ownership (`openmpt_free_string`).
- **Integration role**:
  - Main runtime logic for plugin: initializes module from full input buffer, negotiates downstream audio format, streams decoded samples, exposes metadata/tags, and supports subsong navigation and repeat count control.
- **Risks / edge cases**:
  - `gst_openmpt_dec_get_main_tags()` unconditionally refs `main_tags`; if no metadata keys were found, `main_tags` stays `NULL`, so null-ref risk depends on caller expectations.
  - `gst_openmpt_dec_get_subsong_duration()` indexes `subsong_durations[subsong]` without bounds check (assumes base class validates subsong).
  - Some lock/unlock behavior in allocation-failure path during load appears fragile (`UNLOCK_MUTEX`/`LOCK_MUTEX` pairing assumes surrounding lock state).
  - `decode()` treats `num_read_samples == 0` as EOS; behavior relies on libopenmpt semantics.
- **Study notes**:
  - Good file to study `GstNonstreamAudioDecoder` lifecycle: `load_from_buffer` sets long-lived state, `decode` does tight rendering loop.
  - Subsong mode mapping is explicit: SINGLE -> index, ALL -> `-1`, DECODER_DEFAULT -> stored default OpenMPT index.
  - Metadata conversion includes ISO8601-to-`GstDateTime` handling for `GST_TAG_DATE_TIME`.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/openmpt/gstopenmptdec.h`
- **Purpose**: Declares `GstOpenMptDec` instance/class types and all persistent decoder state.
- **Important symbols/config**:
  - Standard GObject type macros (`GST_TYPE_OPENMPT_DEC`, casts/checks).
  - `struct _GstOpenMptDec` fields: `openmpt_module *mod`, subsong tracking, render params, negotiated format, output buffer size, cached `main_tags`.
  - Note on `default_openmpt_subsong` being `int` because OpenMPT uses `-1`.
  - `GST_ELEMENT_REGISTER_DECLARE(openmptdec)` for plugin registration linkage.
- **Dependencies**:
  - `gst/audio/gstnonstreamaudiodecoder.h`.
  - `libopenmpt/libopenmpt.h`.
- **Integration role**:
  - Shared ABI contract between implementation and plugin entrypoint; defines what class methods operate on.
- **Risks / edge cases**:
  - Raw pointers (`mod`, `subsong_durations`, `main_tags`) require strict lifecycle discipline (handled in `finalize` in `.c`).
- **Study notes**:
  - Field layout mirrors responsibilities in `.c`; use header as quick map of element capabilities (subsongs, looping, render tuning, negotiated output format).

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/openmpt/meson.build`
- **Purpose**: Build-system integration for the openmpt plugin in gst-plugins-bad.
- **Important symbols/config**:
  - Feature dependency: `dependency('libopenmpt', required: get_option('openmpt'))`.
  - Source sets: `gstopenmptdec.c`, `plugin.c`; header list for docs/introspection bookkeeping.
  - Build target created only when dependency is found: shared library `gstopenmpt` installed into `plugins_install_dir`.
  - Linked deps: `gstbadaudio_dep`, `gstaudio_dep`, `openmpt_dep`.
- **Dependencies**:
  - Meson option `openmpt`.
  - GStreamer bad/audio build vars from parent project.
- **Integration role**:
  - Gates plugin availability at compile time and registers source docs into global plugin source map.
- **Risks / edge cases**:
  - If `openmpt` option is enabled but lib missing, configure-time failure (expected behavior for `required` feature).
- **Study notes**:
  - Typical gst-plugins-bad pattern: conditional plugin build per external codec library presence.

### `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/openmpt/plugin.c`
- **Purpose**: Minimal plugin entrypoint that registers `openmptdec` with GStreamer.
- **Important symbols/config**:
  - `plugin_init()` returns `GST_ELEMENT_REGISTER(openmptdec, plugin)`.
  - `GST_PLUGIN_DEFINE(...)` sets plugin metadata (`name=openmpt`, description, license/package/origin).
- **Dependencies**:
  - GStreamer plugin API.
  - Element declaration from `gstopenmptdec.h`.
- **Integration role**:
  - Bridges shared library load to element factory availability in runtime registry (`decodebin` autoplugging path depends on this).
- **Risks / edge cases**:
  - Very low; failure path is only element registration returning false.
- **Study notes**:
  - Boilerplate file; core behavior lives entirely in `gstopenmptdec.c`.


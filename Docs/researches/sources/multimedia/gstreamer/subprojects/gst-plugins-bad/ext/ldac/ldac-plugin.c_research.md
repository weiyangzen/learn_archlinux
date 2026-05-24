# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/ext/ldac/ldac-plugin.c

Source group: `group-024282-44630adb1a14`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `gstldacenc.c`
- **Purpose**: Implements `ldacenc`, a `GstAudioEncoder` element that converts raw PCM (`S16LE/S24LE/S32LE/F32LE`) into `audio/x-ldac` for Bluetooth/A2DP-oriented pipelines.
- **Important symbols/config**
  - `GST_LDAC_MTU_REQUIRED = 679`: hardcoded MTU requirement passed to libldac BT encoder init.
  - Pad caps:
    - Sink: rates `44100/48000/88200/96000`, channels `1..2`.
    - Src: `audio/x-ldac` with `channel-mode` (`mono`, or `{dual, stereo}` for 2ch caps).
  - Property `eqmid` (`HQ/SQ/MQ`) via `GEnum` (`GstLdacEqmid`), default `SQ`.
  - Helper mappings:
    - `gst_ldac_enc_get_frame_length(eqmid, channels)` -> encoded frame bytes.
    - `gst_ldac_enc_get_num_frames(eqmid, channels)` -> LDAC frames per packet.
    - `gst_ldac_enc_get_num_samples(rate)` -> 128 (44.1/48k) or 256 (88.2/96k).
- **Dependencies**
  - GStreamer core/audio encoder APIs (`GstAudioEncoder`, caps negotiation, buffer mapping).
  - libldac BT encoder API (`ldacBT_get_handle`, `ldacBT_init_handle_encode`, `ldacBT_encode`, `ldacBT_close_handle`, `ldacBT_free_handle`).
- **Integration role**
  - Negotiates downstream caps and sets `framed=true` plus `eqmid` in output caps (explicitly for downstream like `rtpldacpay`).
  - Converts incoming buffers in a loop because libldac may consume input without emitting output each call; flushes tail via `NULL` input call pattern.
- **Risks / edge cases**
  - On encode error, handle is freed and nulled in `handle_frame`; recovery depends on external state transitions (`start` reallocation), not internal automatic reinit.
  - Negotiation fixates 2-channel mode to `"stereo"` even though src template also advertises `"dual"`; dual mode effectively not chosen.
  - Several assumptions guarded by `g_assert`; if assertions are disabled, fallback returns are used but may mask invalid runtime state.
  - MTU is fixed constant; non-A2DP transport assumptions are not represented.
- **Study notes**
  - Good example of adapting a transport-specific codec API into `GstAudioEncoder`.
  - The frame aggregation behavior and `frame_samples_min` setup are key to understanding timing/buffering behavior.

### `gstldacenc.h`
- **Purpose**: Declares the `GstLdacEnc` type, public enum for quality mode, and encoder instance/class structs.
- **Important symbols/config**
  - Type/cast macros for `GstLdacEnc`.
  - `GstLdacEqmid` enum: `HQ=0`, `SQ=1`, `MQ=2`.
  - `GstLdacEnc` fields: runtime format (`rate/channels/ldac_fmt`), libldac handle, channel mode, init flag.
  - `GST_ELEMENT_REGISTER_DECLARE(ldacenc)` for plugin registration linkage.
- **Dependencies**
  - GStreamer headers and libldac header `ldacBT.h`.
- **Integration role**
  - Defines ABI-facing element structure used by implementation and plugin registration.
- **Risks / edge cases**
  - Macro `GST_IS_LDAC_ENC_CLASS(obj)` references `klass` instead of parameter name; likely typo and potential compile/use-site issue if macro is used.
- **Study notes**
  - Header keeps plugin-facing enum (`eqmid`) aligned with caps/property behavior in `.c`.

### `ldac-plugin.c`
- **Purpose**: Plugin entrypoint wiring; registers `ldacenc` into the GStreamer plugin system.
- **Important symbols/config**
  - `plugin_init()` calls `GST_ELEMENT_REGISTER(ldacenc, plugin)`.
  - `GST_PLUGIN_DEFINE(...)` metadata: plugin name `ldac`, description “LDAC bluetooth audio support”, license `LGPL`.
- **Dependencies**
  - Depends on `gstldacenc.h` and GStreamer plugin macros/runtime.
- **Integration role**
  - Minimal glue that makes the encoder discoverable by `gst-inspect` / pipelines.
- **Risks / edge cases**
  - Contains harmless style issue (`return ...;;`) with extra semicolon.
- **Study notes**
  - Standard single-element plugin pattern for gst-plugins-bad extensions.

### `meson.build`
- **Purpose**: Build definition for LDAC plugin library in `gst-plugins-bad`.
- **Important symbols/config**
  - Sources: `ldac-plugin.c`, `gstldacenc.c`; headers: `gstldacenc.h`.
  - Registers doc source paths into `plugin_sources['ldac']`.
  - Dependency gate: `dependency('ldacBT-enc', required : get_option('ldac'))`.
  - If found, builds shared plugin library `gstldac` and installs to `plugins_install_dir`.
- **Dependencies**
  - Meson options (`ldac`), `gstaudio_dep`, `ldacBT-enc`, plugin-wide args/includes.
- **Integration role**
  - Conditionally enables LDAC support based on system/lib availability and build option.
- **Risks / edge cases**
  - Feature silently absent when `ldacBT-enc` is unavailable and option is not strictly required; downstream behavior depends on Meson option policy.
- **Study notes**
  - Clear example of optional codec backend integration in GStreamer’s Meson layout.


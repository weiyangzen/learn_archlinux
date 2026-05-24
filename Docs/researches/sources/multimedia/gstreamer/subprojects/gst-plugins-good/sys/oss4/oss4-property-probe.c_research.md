# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/oss4/oss4-property-probe.c

Source group: `group-025042-62687c912e41`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### [gstoss4audioplugin.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/oss4/gstoss4audioplugin.c)
- **Purpose:** Plugin entry point; registers OSS4 sink/source elements with GStreamer.
- **Important symbols/config:** `plugin_init()`, `GST_ELEMENT_REGISTER(oss4sink)`, `GST_ELEMENT_REGISTER(oss4src)`, `GST_PLUGIN_DEFINE(...)`, `GLIB_DISABLE_DEPRECATION_WARNINGS`.
- **Dependencies:** `oss4-sink.h`, `oss4-source.h`, GStreamer plugin macros.
- **Integration role:** Minimal bootstrap layer connecting this submodule to the plugin loader.
- **Risks:** `ret |= ...` means partial registration still returns true if any registration succeeds; may hide one-element failure.
- **Study notes:** Check how `GST_ELEMENT_REGISTER_DEFINE_WITH_CODE` in sink/source ties into `oss4_element_init`.

### [meson.build](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/oss4/meson.build)
- **Purpose:** Build gating and library definition for `gstoss4`.
- **Important symbols/config:** option `oss4`; header checks (`fcntl.h`, `sys/ioctl.h`, `sys/stat.h`, `sys/types.h`); `have_oss4`; `library('gstoss4', ...)`.
- **Dependencies:** Meson compiler checks, `gstaudio_dep`, `gstbase_dep`, include dirs `configinc/libsinc`.
- **Integration role:** Adds plugin to `plugins` list only when required system headers exist.
- **Risks:** Header-only detection may pass while runtime OSS device/ioctl support is absent.
- **Study notes:** Compare with runtime version check (`GST_MIN_OSS4_VERSION`) in C code; build-time and runtime checks are separate.

### [oss4-audio.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/oss4/oss4-audio.c)
- **Purpose:** Shared OSS4 audio core: format mapping, caps probing, channel/rate detection, device format setup, plugin debug/i18n init.
- **Important symbols/config:**
  - `fmt_map[]` maps GStreamer formats to OSS `AFMT_*`.
  - `CONVERTIBLE_FORMATS` advertises formats OSS can convert internally.
  - `GST_OSS4_MIN/MAX_SAMPLE_RATE`, `GST_OSS4_MIN/MAX_CHANNELS`.
  - Env override: `GST_OSS4_CHANNEL_LAYOUT`.
  - Core functions: `gst_oss4_audio_probe_caps`, `gst_oss4_audio_set_format`, `gst_oss4_audio_get_template_caps`, `gst_oss4_audio_find_device`, `oss4_element_init`.
- **Dependencies:** OSS ioctls (`SNDCTL_ENGINEINFO`, `SNDCTL_DSP_*`, `SNDCTL_SYSINFO`, `OSS_GETVERSION`), `oss4-property-probe`, sink/source types, GStreamer audio caps/ringbuffer APIs.
- **Integration role:** Central contract used by both `oss4sink` and `oss4src` for negotiated caps and configured runtime format.
- **Risks:**
  - Assumptions around odd channel counts and layout heuristics can mis-advertise capabilities.
  - Uses deprecated `GValueArray`.
  - Channel layout query fallback to `CHNORDER_NORMAL` may be wrong for nonstandard hardware.
  - Strict “effective settings must equal requested” can fail on drivers that coerce formats/rates.
- **Study notes:** Follow flow: template caps → probe caps (`ENGINEINFO`/rates/channels) → prepare (`SETFMT`/`CHANNELS`/`SPEED`) → ringbuffer layout setup.

### [oss4-audio.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/oss4/oss4-audio.h)
- **Purpose:** Public internal header for shared OSS4 audio helpers used across sink/source/probe.
- **Important symbols/config:** `GST_MIN_OSS4_VERSION 0x040003`; declarations for probe/set-format/version/template/device-find and `oss4_element_init`.
- **Dependencies:** GStreamer core/audio headers.
- **Integration role:** Defines the shared API surface for the OSS4 submodule.
- **Risks:** Version floor is fixed constant; behavior depends on external OSS compatibility.
- **Study notes:** Keep this header aligned with implementations in `oss4-audio.c`.

### [oss4-property-probe.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/oss4/oss4-property-probe.c)
- **Purpose:** Device discovery/name lookup helpers for OSS4 source/sink `device` handling.
- **Important symbols/config:**
  - `gst_oss4_property_probe_find_device_name[_nofd]`.
  - `gst_oss4_property_probe_get_values` returning `GValueArray` of device paths.
  - `gst_oss4_property_probe_get_audio_devices` filters by `PCM_CAP_OUTPUT`/`PCM_CAP_INPUT` and `enabled`.
  - Large legacy `GstPropertyProbe` interface code is disabled via `#if 0`.
- **Dependencies:** OSS `SNDCTL_SYSINFO`, `SNDCTL_AUDIOINFO`, fallback `SNDCTL_ENGINEINFO`; sink/source struct fields (`fd`).
- **Integration role:** Supports auto-device selection and human-readable `device-name` property population.
- **Risks:**
  - Deprecated `GValueArray`.
  - Uses `/dev/mixer` fallback and duplicate/open/close path complexity under lock.
  - Returns NULL on legacy OSS/non-OSS4, so callers must degrade gracefully.
- **Study notes:** Locking expectations are explicit; review call sites for lock discipline and re-entrancy.

### [oss4-property-probe.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/oss4/oss4-property-probe.h)
- **Purpose:** Declarations for OSS4 property-probing helpers.
- **Important symbols/config:** function prototypes for name lookup and `gst_oss4_property_probe_get_values`; old interface declarations are disabled by `#if 0`.
- **Dependencies:** GLib/GStreamer types (`GstObject`, `GValueArray`).
- **Integration role:** Narrow API shared by sink/source/audio helpers.
- **Risks:** API still exposes deprecated container type.
- **Study notes:** Indicates architectural shift away from the old `GstPropertyProbe` interface.

### [oss4-sink.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/oss4/oss4-sink.c)
- **Purpose:** `oss4sink` element implementation (`GstAudioSink`) for playback on OSS4.
- **Important symbols/config:**
  - Type/registration: `G_DEFINE_TYPE_WITH_CODE`, `GST_ELEMENT_REGISTER_DEFINE_WITH_CODE`.
  - Properties: `device`, `device-name`, `volume`, `mute`; stream-volume interface.
  - Device lifecycle: `gst_oss4_sink_open/close/prepare/unprepare/write/delay/reset`.
  - Volume ioctls: `SNDCTL_DSP_GETPLAYVOL`, `SNDCTL_DSP_SETPLAYVOL`.
- **Dependencies:** `oss4-audio` shared helpers, property probe functions, OSS ioctls, `gst/audio/streamvolume.h`.
- **Integration role:** Playback endpoint using shared caps/format logic and OSS-specific write/delay behavior.
- **Risks:**
  - Open in nonblocking then reconfigure is driver-sensitive; fallback reopen is racy.
  - `close()` drops `probed_caps` despite comment saying keep cached.
  - Some error strings mention generic playback/device context; limited diagnostic specificity.
- **Study notes:** Compare with source implementation; most lifecycle logic is symmetrical except volume/mute and write vs read paths.

### [oss4-sink.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/oss4/oss4-sink.h)
- **Purpose:** Sink type definition/macros and instance state layout.
- **Important symbols/config:** `GstOss4Sink` fields (`device`, `open_device`, `device_name`, `fd`, `bytes_per_sample`, `mute_volume`, `probed_caps`), type macros, register declaration `oss4sink`.
- **Dependencies:** `gstaudiosink.h`, GObject type system.
- **Integration role:** Shared structural contract for sink C code and probe helper access to internal fields.
- **Risks:** Direct field access across modules increases coupling.
- **Study notes:** `fd == -1` is key state invariant used throughout logic.

### [oss4-soundcard.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/oss4/oss4-soundcard.h)
- **Purpose:** Vendored OSS API header providing ioctl constants, structs, format/capability flags, and compatibility macros.
- **Important symbols/config:**
  - Key structs: `oss_audioinfo`, `oss_sysinfo`, `audio_buf_info`, `oss_mixer_enuminfo`.
  - Key ioctls used by this plugin: `SNDCTL_ENGINEINFO`, `SNDCTL_SYSINFO`, `SNDCTL_AUDIOINFO`, `SNDCTL_DSP_*`, `OSS_GETVERSION`.
  - Capability/format flags: `PCM_CAP_*`, `AFMT_*`, channel order constants (`CHNORDER_NORMAL`).
  - `NO_LEGACY_MIXER` used by sources to suppress old mixer API parts.
- **Dependencies:** Platform ioctl headers and endianness/platform conditionals.
- **Integration role:** ABI glue between GStreamer OSS4 code and kernel/OSS driver interface.
- **Risks:**
  - Very large legacy/obsolete surface area increases maintenance and accidental misuse risk.
  - Potential drift from system-provided OSS headers across platforms.
- **Study notes:** For this plugin, focus only on audio/dsp + sysinfo/audioinfo sections; sequencer/midi/mixer legacy blocks are mostly irrelevant.

### [oss4-source.c](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/oss4/oss4-source.c)
- **Purpose:** `oss4src` element implementation (`GstAudioSrc`) for capture from OSS4 devices.
- **Important symbols/config:**
  - Type/registration: `G_DEFINE_TYPE`, `GST_ELEMENT_REGISTER_DEFINE_WITH_CODE`.
  - Properties: `device`, `device-name`.
  - Lifecycle: `open/close/prepare/unprepare/read/delay/reset`.
  - Uses shared helper `gst_oss4_audio_set_format` and caps probing.
- **Dependencies:** OSS ioctls (`GETISPACE`, open/read path), property probe helpers, shared audio core.
- **Integration role:** Capture endpoint complementary to `oss4sink`; same negotiation path, opposite data direction.
- **Risks:**
  - Error messages still say “playback” in several source error paths (copy/paste issue; operator confusion).
  - Nonblocking-open then flag clear has same race/driver caveats as sink.
  - `gst_oss4_source_init` has redundant `device_name` assignment (`g_strdup(NULL)` then `NULL`).
- **Study notes:** Delay is computed from input buffer fullness (`fragstotal*fragsize - bytes`), unlike sink using `GETODELAY`.

### [oss4-source.h](/home/sansha/Github/learn_archlinux/sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/oss4/oss4-source.h)
- **Purpose:** Source type definition/macros and instance state for OSS4 capture element.
- **Important symbols/config:** `GstOss4Source` fields (`device`, `open_device`, `device_name`, `fd`, `bytes_per_sample`, `probed_caps`), type macros, register declaration `oss4src`.
- **Dependencies:** `gstaudiosrc.h`, GObject typing.
- **Integration role:** Structural contract used by source/probe/audio helper code.
- **Risks:** Similar cross-module coupling via struct field access.
- **Study notes:** Mirrors sink header closely, minus volume/mute state.


# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-good/sys/oss/gstossdeviceprovider.c

Source group: `group-025041-a4dfdc67b046`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `common.h`
- **Purpose:** Shared ioctl helper macros for OSS elements (`osssink`, `osssrc`) to reduce repeated error handling.
- **Important symbols/config:** `SET_PARAM`, `GET_PARAM`; both emit `GST_ELEMENT_ERROR(..., RESOURCE, SETTINGS, ...)` on failure.
- **Dependencies:** `gst/audio/audio.h`, `ioctl(2)`, `errno`, GLib/GStreamer logging macros.
- **Integration role:** Centralizes OSS parameter set/get behavior during device prepare/configure.
- **Risks/study notes:** `GET_PARAM` uses `oss` instead of `_oss` internally, creating hidden naming coupling (works only when caller variable is named `oss`).

## `gstossaudio.c`
- **Purpose:** Plugin entrypoint for OSS support.
- **Important symbols/config:** `plugin_init`, `GST_PLUGIN_DEFINE`, `GST_DEVICE_PROVIDER_REGISTER`, `GST_ELEMENT_REGISTER`.
- **Dependencies:** GStreamer plugin API, element/provider declarations from local headers.
- **Integration role:** Registers `ossdeviceprovider`, `osssrc`, `osssink` with plugin name `ossaudio`.
- **Risks/study notes:** Very thin bootstrap; all behavior is delegated to element/provider modules.

## `gstossaudioelement.c`
- **Purpose:** One-time shared initialization for OSS module internals.
- **Important symbols/config:** `GST_DEBUG_CATEGORY (oss_debug)`, `oss_element_init`, `GST_DEVICE_PROVIDER_REGISTER_DEFINE`.
- **Dependencies:** GLib one-time init (`g_once_init_enter/leave`), gettext/NLS (`bindtextdomain`).
- **Integration role:** Initializes debug category and localization before element/provider use.
- **Risks/study notes:** Thread-safe init is correct via `g_once`; NLS path correctness depends on build-time `GETTEXT_PACKAGE`/`LOCALEDIR`.

## `gstossaudioelements.h`
- **Purpose:** Common public/internal declarations for plugin registration hooks.
- **Important symbols/config:** `oss_element_init`, `GST_ELEMENT_REGISTER_DECLARE(osssink/osssrc)`, `GST_DEVICE_PROVIDER_REGISTER_DECLARE`.
- **Dependencies:** `gst/gst.h`, optional `config.h`.
- **Integration role:** Shared header tying plugin bootstrap (`gstossaudio.c`) to element/provider implementations.
- **Risks/study notes:** Minimal, mostly declaration glue.

## `gstossdeviceprovider.c`
- **Purpose:** OSS device discovery provider plus `GstOssDevice` implementation.
- **Important symbols/config:** `gst_oss_device_provider_probe`, `add_device`, `gst_oss_device_new`, `GstOssDeviceType`, `device-path` property, `create_element`/`reconfigure_element`.
- **Dependencies:** GStreamer device/provider APIs, OSS helper (`gst_oss_helper_probe_caps`, `gst_oss_helper_get_card_name`), POSIX I/O (`open`, `close`, `getline`, `sscanf`), sndstat files.
- **Integration role:** Enumerates playback/record devices from `/dev/sndstat` variants, creates typed `GstDevice` entries that instantiate `osssink`/`osssrc` with bound device paths.
- **Risks/study notes:** Parsing of `sndstat` is string-format sensitive; discovery may miss devices on nonstandard sndstat formats. Warning string says “Could open” (likely typo for “Could not open”).

## `gstossdeviceprovider.h`
- **Purpose:** Type declarations/macros for `GstOssDeviceProvider` and `GstOssDevice`.
- **Important symbols/config:** `GST_TYPE_OSS_DEVICE_PROVIDER`, `GST_TYPE_OSS_DEVICE`, `GstOssDeviceType`, structs with `device_path` and target `element`.
- **Dependencies:** GObject/GStreamer type system.
- **Integration role:** Shared ABI contract used by provider implementation and registration sites.
- **Risks/study notes:** Uses classic GObject cast macros style; consistent with legacy codebase.

## `gstossdmabuffer.c`
- **Purpose:** Legacy mmap/DMA-backed `GstRingBuffer` implementation for OSS output.
- **Important symbols/config:** `gst_ossdmabuffer_acquire/release/play/stop`, thread loop `gst_ossdmabuffer_func`, OSS ioctls (`SNDCTL_DSP_*`), `mmap`.
- **Dependencies:** Old GStreamer ringbuffer API (`gstringbuffer.h`), OSS soundcard API, GLib threading/condvars.
- **Integration role:** Historical low-level playback path; not included in current `meson.build` sources.
- **Risks/study notes:** Appears effectively unbuilt/dead in current plugin; uses deprecated patterns (`g_thread_create`, old `GST_BUFFER_*` macros), potential maintenance burden if re-enabled.

## `gstossdmabuffer.h`
- **Purpose:** Declarations for `GstOssDMABuffer` ringbuffer type and synchronization macros.
- **Important symbols/config:** `GstOssDMABuffer` fields (`fd`, `caps`, `frag`, `thread`, `cond`, `running`), lock/wait/signal macros.
- **Dependencies:** `gst/audio/gstringbuffer.h`, `gstosshelper.h`.
- **Integration role:** Header companion for legacy DMA buffer implementation.
- **Risks/study notes:** Tied to older GStreamer audio internals; likely stale relative to active `osssink`/`osssrc` path.

## `gstosshelper.c`
- **Purpose:** Shared OSS probing helpers: caps/rate probing and mixer card-name lookup.
- **Important symbols/config:** `gst_oss_helper_probe_caps`, `gst_oss_helper_rate_probe_check`, `gst_oss_helper_rate_check_rate`, `gst_oss_helper_get_card_name`.
- **Dependencies:** OSS ioctls (`SETFMT`, `CHANNELS`, `SPEED`, mixer info), GLib containers (`GArray`, `GQueue`), GStreamer caps/value APIs.
- **Integration role:** Used by sink/src/device-provider to discover supported formats/rates/channels and human-readable card names.
- **Risks/study notes:** Probe logic includes driver bug workarounds and assumptions about rate rounding; behavior can vary across OSS drivers.

## `gstosshelper.h`
- **Purpose:** Public helper API declarations for OSS probing utilities.
- **Important symbols/config:** `gst_oss_helper_probe_caps`, `gst_oss_helper_get_card_name`.
- **Dependencies:** `gst/gst.h`, POSIX types.
- **Integration role:** Shared between sink/src/device provider modules.
- **Risks/study notes:** Contains self-include `#include "gstosshelper.h"` (redundant/odd, but guarded); should be cleaned for clarity.

## `gstosssink.c`
- **Purpose:** OSS playback element implementation (`osssink`) as `GstAudioSink`.
- **Important symbols/config:** `device` property, pad template caps, `gst_oss_sink_open/prepare/write/delay/reset`, `gst_oss_sink_get_format`, `ilog2`, cached `probed_caps`.
- **Dependencies:** GStreamer audio/base classes, OSS ioctls + `open/fcntl/write`, shared helper + common macros.
- **Integration role:** Handles runtime device open/configure and audio writes to OSS DSP device; exposes negotiated caps from probing.
- **Risks/study notes:** Reopen fallback for nonblocking-flag issues is explicitly racy; delay fallback uses `GETOSPACE` estimation; reset is intentionally no-op due OSS thread-safety limitations.

## `gstosssink.h`
- **Purpose:** Type/struct declarations for `GstOssSink`.
- **Important symbols/config:** `GstOssSink` fields (`device`, `fd`, `bytes_per_sample`, `probed_caps`) and standard type macros.
- **Dependencies:** `gstaudiosink.h`, helper header.
- **Integration role:** Interface between class implementation and other plugin components.
- **Risks/study notes:** Straightforward; state fields explain runtime lifecycle expectations (open fd + cached caps).

## `gstosssrc.c`
- **Purpose:** OSS capture element implementation (`osssrc`) as `GstAudioSrc`.
- **Important symbols/config:** `device` and read-only `device-name` properties, `open/prepare/read/delay/reset`, `gst_oss_src_get_format`, `ilog2`, caps probing cache.
- **Dependencies:** GStreamer audio/base classes, OSS ioctls + `open/fcntl/read`, helper/common modules.
- **Integration role:** Opens recording device, configures format/rate/channels/fragments, streams PCM from OSS into pipeline.
- **Risks/study notes:** `device_name` is fetched from hardcoded `"/dev/mixer"` (not per selected device index), so metadata may not match non-default devices.

## `gstosssrc.h`
- **Purpose:** Type/struct declarations for `GstOssSrc`.
- **Important symbols/config:** `GstOssSrc` fields (`fd`, `bytes_per_sample`, `device`, `device_name`, `probed_caps`) and type macros.
- **Dependencies:** `gstaudiosrc.h`, helper header.
- **Integration role:** Public/internal contract for source element state layout.
- **Risks/study notes:** Mirrors sink structure with source-specific metadata.

## `meson.build`
- **Purpose:** Build-time detection and conditional compilation of OSS plugin.
- **Important symbols/config:** `oss_header_locations`, `have_oss`, `oss` Meson option handling, `cdata.set(HAVE_OSS_INCLUDE_IN_*)`, `library('gstossaudio', ...)`.
- **Dependencies:** Meson compiler checks (`cc.has_header`), GStreamer dependency objects (`gstaudio_dep`, `gstbase_dep`).
- **Integration role:** Enables plugin only when OSS headers exist (or errors if explicitly forced). Registers doc/source lists for plugin metadata.
- **Risks/study notes:** `gstossdmabuffer.c` is excluded from build sources, confirming current active path is sink/src/provider/helper only.

## `oss_probe.c`
- **Purpose:** Standalone probing test utility for OSS sample-rate discovery (non-plugin tool).
- **Important symbols/config:** `Probe`/`Range` structs, `probe_check`, `check_rate`, rate bisection/range splitting logic.
- **Dependencies:** OSS ioctls, GLib arrays/queues, direct `/dev/dsp` access.
- **Integration role:** Developer/debug artifact; algorithmically similar to logic now in `gstosshelper.c`.
- **Risks/study notes:** Uses minimal error handling and hardcoded `/dev/dsp`; likely not part of normal build/install path.


# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-base/gst/rawparse/gstunalignedaudioparse.h

Source group: `group-024810-357ed4fc3a05`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `gst/rawparse/gstrawaudioparse.c`
- **Purpose:** Concrete `GstRawBaseParse` subclass for raw audio (`audio/x-raw`, `audio/x-unaligned-raw`, `audio/x-alaw`, `audio/x-mulaw`); enforces whole-frame output, timestamps, optional channel reordering.
- **Important symbols/config:** `GstRawAudioParseConfig`; properties `format`, `pcm-format`, `sample-rate`, `num-channels`, `interleaved`, `channel-positions`; caps conversion helpers (`caps_to_config`, `config_to_caps`); `process()` does reorder via `gst_audio_buffer_reorder_channels`.
- **Dependencies:** GStreamer base parse, audio info/channel helpers, unaligned caps macro headers, `gstrawbaseparse`.
- **Integration role:** Implements all required raw-base vfuncs (config selection/readiness/frame size/units/alignment/processing), and invalidates downstream caps when active property-config changes.
- **Risks:** Uses deprecated `GValueArray`; fixed `channel_positions[64]` arrays imply practical channel-count cap despite property accepting `INT_MAX`; invalid/odd channel order triggers runtime reorder copy cost.
- **Study notes:** Follow `set_property -> invalidate_src_caps -> handle_frame`; check sink-caps vs property-config switching behavior and EOS partial-frame dropping.

## `gst/rawparse/gstrawaudioparse.h`
- **Purpose:** Type and config declarations for `GstRawAudioParse`.
- **Important symbols/config:** `GstRawAudioParseFormat` enum (`PCM`, `MULAW`, `ALAW`), `GstRawAudioParseConfig` fields (`bpf`, sample rate, channel positions, reorder flags), dual configs (`properties_config`, `sink_caps_config`) plus `current_config`.
- **Dependencies:** `gst/audio/audio.h`, `gstrawbaseparse.h`.
- **Integration role:** Contract consumed by `gstrawaudioparse.c` and raw base parser callbacks.
- **Risks:** Header comments say sink config reset on stream-start, implementation shown resets in `stop`; worth verifying lifecycle consistency.
- **Study notes:** Treat this as the authoritative schema for what “config ready” means for audio parse.

## `gst/rawparse/gstrawbaseparse.c`
- **Purpose:** Abstract parser engine shared by raw audio/video parsers: config management, caps push, frame chunking, timestamp/duration math, format conversion.
- **Important symbols/config:** `use-sink-caps` property; `src_caps_set`; config mutex; `handle_frame()` core path; optional alignment and overhead support.
- **Dependencies:** `GstBaseParse` API, subclass vfunc contract in `gstrawbaseparse.h`.
- **Integration role:** Central runtime orchestration; subclasses only provide media-specific config/caps/frame/units/process logic.
- **Risks:** Strict dependency on ready sink-caps config when `use-sink-caps=true`; missing upstream caps causes hard stream error. Alignment path may allocate/copy, impacting performance.
- **Study notes:** Most behavior questions are answered by reading `handle_frame()` and `convert()` together.

## `gst/rawparse/gstrawbaseparse.h`
- **Purpose:** Public abstract class definition and subclass vfunc contract.
- **Important symbols/config:** `GstRawBaseParseConfig` selector enum, mutex macros, required vfuncs (`set/get config`, `caps<->config`, `frame_size`, `is_config_ready`, `units_per_second`, etc.), optional hooks (`process`, `overhead`, `alignment`, `max_frames_per_buffer`).
- **Dependencies:** `gst/base/base.h`.
- **Integration role:** Interface boundary enabling reusable base logic across raw media parsers.
- **Risks:** Locking requirements are manual/documented; misuse in subclasses can race config/caps state.
- **Study notes:** Read class docs first; they explain non-obvious obligations (properties config must be ready at startup).

## `gst/rawparse/gstrawparseelements.h`
- **Purpose:** Central element registration declarations for this plugin.
- **Important symbols/config:** `GST_ELEMENT_REGISTER_DECLARE(...)` for `unalignedaudioparse`, `unalignedvideoparse`, `rawaudioparse`, `rawvideoparse`.
- **Dependencies:** GStreamer core headers.
- **Integration role:** Shared by `plugin.c` and element source files to bind registration macros.
- **Risks:** Low; mainly wiring.
- **Study notes:** Useful map of plugin-exposed element names.

## `gst/rawparse/gstrawvideoparse.c`
- **Purpose:** Concrete raw video parser; outputs one full frame per buffer with timestamps/meta; supports optional frame padding skip and custom plane layout.
- **Important symbols/config:** Properties for geometry/format/framerate/PAR/interlacing/plane strides+offsets/frame-size/colorimetry; `GstRawVideoParseConfig`; `update_info()` recomputes `GstVideoInfo`; `get_max_frames_per_buffer()` returns `1`.
- **Dependencies:** GStreamer video/base parse APIs, unaligned video caps macro, `gstrawbaseparse`.
- **Integration role:** Media-specific implementation of raw-base vfuncs (caps mapping, per-frame processing, overhead calculation, unit conversion).
- **Risks:** Plane stride/offset property paths have lock asymmetry when disabling custom arrays; manual info/stride/offset syncing is complex and error-prone; copies frame payload in `process()` each buffer.
- **Study notes:** `update_info()` is key for correctness; overhead is `frame_size - info.size` when positive.

## `gst/rawparse/gstrawvideoparse.h`
- **Purpose:** Type/config declarations for `GstRawVideoParse`.
- **Important symbols/config:** `GstRawVideoParseConfig` with duplicated scalar fields + `GstVideoInfo`, plane arrays, colorimetry, `frame_size`, custom stride toggle.
- **Dependencies:** `gst/video/video.h`, `gstrawbaseparse.h`.
- **Integration role:** Shared structure used by property and caps configs in implementation.
- **Risks:** Dual representation (`info` plus mirrored fields) can drift if update paths are incomplete.
- **Study notes:** Header comment explains why mirrored fields exist (limitations of direct `GstVideoInfo` mutation workflow).

## `gst/rawparse/gstunalignedaudioparse.c`
- **Purpose:** Thin bin wrapper exposing `audio/x-unaligned-raw` sink and delegating to internal `rawaudioparse`.
- **Important symbols/config:** Creates inner element `rawaudioparse`, forces `"use-sink-caps"=TRUE`, exports ghost sink/src pads.
- **Dependencies:** GStreamer bin/ghostpad, raw parser registration, unaligned caps macro.
- **Integration role:** Autoplug-friendly adapter so unaligned sources negotiate into aligned `audio/x-raw` stream.
- **Risks:** `g_assert` on inner parser creation can abort in misconfigured plugin environments.
- **Study notes:** Behavior is almost entirely inherited from inner parser.

## `gst/rawparse/gstunalignedaudioparse.h`
- **Purpose:** Type declaration for unaligned audio parser bin.
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE(GstUnalignedAudioParse, ..., GstBin)`.
- **Dependencies:** GStreamer core.
- **Integration role:** Minimal public header for element type.
- **Risks:** `GST_UNALIGNED_AUDIO_PARSE_CAST` macro casts to `GstRawAudioParse*` (likely typo; should be `GstUnalignedAudioParse*`).
- **Study notes:** Small header, but macro typo is worth tracking.

## `gst/rawparse/gstunalignedvideoparse.c`
- **Purpose:** Thin bin wrapper exposing `video/x-unaligned-raw` and delegating to internal `rawvideoparse`.
- **Important symbols/config:** Creates inner `rawvideoparse`, sets `"use-sink-caps"=TRUE`, ghostpads for passthrough bin API.
- **Dependencies:** GStreamer bin/video APIs, raw parser registration, unaligned video caps macro.
- **Integration role:** Ensures unaligned raw video gets parsed/aligned before downstream.
- **Risks:** Same assert-on-factory-create crash behavior as audio wrapper.
- **Study notes:** Intended for autoplug chains where upstream caps are unaligned variant.

## `gst/rawparse/gstunalignedvideoparse.h`
- **Purpose:** Type declaration for unaligned video parser bin.
- **Important symbols/config:** `G_DECLARE_FINAL_TYPE(GstUnalignedVideoParse, ..., GstBin)`.
- **Dependencies:** GStreamer core.
- **Integration role:** Public type declaration.
- **Risks:** `GST_UNALIGNED_VIDEO_PARSE_CAST` macro also casts to `GstRawAudioParse*` (copy/paste bug risk).
- **Study notes:** Header should be audited together with audio counterpart for cast macro correctness.

## `gst/rawparse/meson.build`
- **Purpose:** Build wiring for `gstrawparse` plugin shared library.
- **Important symbols/config:** `raw_sources`, `raw_headers`, doc source aggregation, option gate `get_option('rawparse').disabled()`, library deps (`gst_base_dep`, `video_dep`, `audio_dep`).
- **Dependencies:** Meson build system + GStreamer build variables.
- **Integration role:** Registers plugin sources into overall gst-plugins-base build and install pipeline.
- **Risks:** None obvious; standard subdir gate + plugin list append.
- **Study notes:** Quick entry point for discovering module file set and compile-time deps.

## `gst/rawparse/plugin.c`
- **Purpose:** Plugin entrypoint registering all rawparse elements.
- **Important symbols/config:** `plugin_init`, `GST_PLUGIN_DEFINE`, registrations for 4 elements.
- **Dependencies:** GStreamer plugin API + `gstrawparseelements.h`.
- **Integration role:** Runtime factory exposure (`rawaudioparse`, `rawvideoparse`, unaligned wrappers).
- **Risks:** `ret |= GST_ELEMENT_REGISTER(...)` means plugin init succeeds if *any* registration succeeds, not necessarily all; likely robustness bug.
- **Study notes:** Verify expected `GST_ELEMENT_REGISTER` semantics and consider `ret = ret && ...` pattern if all elements are mandatory.

## `gst/rawparse/unalignedaudio.h`
- **Purpose:** Defines caps string macro for unaligned raw audio media type.
- **Important symbols/config:** `GST_UNALIGNED_RAW_AUDIO_CAPS` (`audio/x-unaligned-raw`, full format/rate/channels/layout ranges).
- **Dependencies:** `gst/audio/audio.h` format range macros.
- **Integration role:** Shared between unaligned wrapper and rawaudioparse sink template/caps translation.
- **Risks:** String macro must stay aligned with rawaudioparse accepted raw caps.
- **Study notes:** Core to the “force autoplug parser for unaligned streams” design.

## `gst/rawparse/unalignedvideo.h`
- **Purpose:** Defines caps string macro for unaligned raw video media type.
- **Important symbols/config:** `GST_UNALIGNED_RAW_VIDEO_CAPS` with format/size/fps ranges.
- **Dependencies:** `gst/video/video.h` caps range macros.
- **Integration role:** Shared contract for unaligned video wrapper and raw video parser sink template.
- **Risks:** Must track `video/x-raw` capability evolution to avoid negotiation mismatch.
- **Study notes:** Mirror of audio unaligned-cap strategy for video domain.


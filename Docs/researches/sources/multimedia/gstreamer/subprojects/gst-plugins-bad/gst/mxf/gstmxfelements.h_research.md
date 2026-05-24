# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mxf/gstmxfelements.h

Source group: `group-024476-9a282d2df8f7`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `gstmxfelement.c`
- **Purpose:** Central MXF module bootstrap for the plugin; sets debug category, registers MXF-specific tags, and initializes all codec/mapping submodules.
- **Important symbols/config:** `GST_DEBUG_CATEGORY (mxf_debug)`, `mxf_init()`, `mxf_element_init()`, `g_once_init_enter/leave` (one-time global init), tag keys `GST_TAG_MXF_UMID`, `GST_TAG_MXF_STRUCTURE`, `GST_TAG_MXF_DESCRIPTIVE_METADATA_FRAMEWORK`.
- **Dependencies:** GStreamer core/tag APIs, local modules (`mxfquark`, metadata, demux/mux, and all essence mapping units like AES/BWF, A-law, D10, VC3, ProRes, custom, etc.).
- **Integration role:** Called during element registration path; prepares shared type/quark/handler registries used by demuxer/muxer and codec handlers.
- **Risks/study notes:** Initialization ordering matters; `mxf_element_init()` must run before relying on metadata quarks/types/handlers.

## `gstmxfelements.h`
- **Purpose:** Public local header exposing MXF plugin init and element register declarations.
- **Important symbols/config:** `void mxf_element_init (GstPlugin *plugin);`, `GST_ELEMENT_REGISTER_DECLARE (mxfdemux)`, `GST_ELEMENT_REGISTER_DECLARE (mxfmux)`.
- **Dependencies:** `gst/gst.h`, optional `config.h`.
- **Integration role:** Shared by plugin entrypoint (`mxf.c`) and MXF internals needing element registration symbols.
- **Risks/study notes:** Minimal API surface; if new elements are added, declarations must stay in sync with actual registrations.

## `meson.build`
- **Purpose:** Build manifest for the `gstmxf` plugin library.
- **Important symbols/config:** `mxf_sources`, `mxf_headers`, disabled `mxfdms1.c`, option gate `if get_option('mxf').disabled()`, library target `gstmxf`.
- **Dependencies:** `gstbase_dep`, `gstaudio_dep`, `gstvideo_dep`; compile flag `-DGST_USE_UNSTABLE_API`.
- **Integration role:** Adds MXF docs/source paths to plugin metadata and builds/install shared plugin into `plugins_install_dir`.
- **Risks/study notes:** File lists are manual; new source files must be added explicitly. `mxfdms1.h` is listed though implementation is disabled.

## `mxf.c`
- **Purpose:** GStreamer plugin entrypoint and element registration bridge.
- **Important symbols/config:** `plugin_init()`, `GST_ELEMENT_REGISTER(mxfdemux)`, `GST_ELEMENT_REGISTER(mxfmux)`, `GST_PLUGIN_DEFINE(...)`.
- **Dependencies:** `gstmxfelements.h` and GStreamer plugin macros.
- **Integration role:** Runtime loader entry; controls which MXF elements become available.
- **Risks/study notes:** Comment says mux is “untested” but still registered; behavior risk depends on runtime usage/test coverage.

## `mxfaes-bwf.c`
- **Purpose:** SMPTE 382M mapping implementation for BWF/AES3 audio in MXF, including metadata descriptor classes, demux caps creation, and mux writer path.
- **Important symbols/config:**  
  `MXFMetadataWaveAudioEssenceDescriptor`, `MXFMetadataAES3AudioEssenceDescriptor`; tag parse/write handlers (`handle_tag`, `to_structure`, `write_tags`); essence handler `mxf_aes_bwf_essence_handler`; writer `mxf_bwf_essence_element_writer`; caps macro `BWF_CAPS`.
- **Dependencies:** GStreamer core/audio/buffer/tag APIs; MXF metadata/UL/quark/essence registries.
- **Integration role:** Registers descriptor types + read/write handlers in `mxf_aes_bwf_init()`, enabling both demux interpretation and mux output for PCM/AES3-like tracks.
- **Risks/study notes:**  
  Duplicate `CHANNEL_STATUS_MODE` serialization block appears in `to_structure` (same block twice).  
  In `write_tags`, fixed user data maps with tag `0x3d11` (same as fixed channel status) though parser expects `0x3d13`; likely mismatch risk.  
  A-law branch descriptor validation (`!= 0` checks) looks suspiciously inverted and may reject valid descriptors.  
  Multiple TODO/FIXME markers indicate incomplete spec coverage (channel selection, linked timecode/data stream parsing, validation).

## `mxfaes-bwf.h`
- **Purpose:** Header for AES/BWF MXF mapping module.
- **Important symbols/config:** `void mxf_aes_bwf_init (void);`
- **Dependencies:** `gst/gst.h`.
- **Integration role:** Called from global MXF init to register this mapping module.
- **Risks/study notes:** Thin wrapper; no local state declared here.

## `mxfalaw.c`
- **Purpose:** SMPTE 388M mapping for A-law audio in MXF (demux caps/validation + mux writer packaging).
- **Important symbols/config:** `mxf_is_alaw_essence_track`, `mxf_alaw_handle_essence_element`, `mxf_alaw_create_caps`, `mxf_alaw_write_func`, `ALAW_CAPS`, writer `mxf_alaw_essence_element_writer`.
- **Dependencies:** GStreamer core + adapter/buffer/caps APIs; MXF essence/metadata helpers.
- **Integration role:** Registers an essence handler and request-pad writer template (`alaw_audio_sink_%u`) in `mxf_alaw_init()`.
- **Risks/study notes:**  
  Channel/layout handling is incomplete (explicit TODO).  
  Writer chunking depends on edit-rate-derived sample count; rounding drift is tracked via `error`, so long-stream behavior should be regression-tested.  
  Caps restrict mux input to 1–2 channels.

## `mxfalaw.h`
- **Purpose:** Header for A-law mapping module.
- **Important symbols/config:** `void mxf_alaw_init (void);`
- **Dependencies:** `gst/gst.h`.
- **Integration role:** Included by top-level MXF initializer.
- **Risks/study notes:** No additional config; sync point is just init symbol availability.

## `mxfcustom.c`
- **Purpose:** Registers custom/non-standard mapping for Canon XF-HEVC MXF essence UL.
- **Important symbols/config:** UL constant `mxf_canon_xf_hevc`, handler trio `mxf_is_canon_xfhevc_essence_track` / `...get_track_wrapping` / `...create_caps`, caps `"video/x-h265"`.
- **Dependencies:** GStreamer base/video headers plus MXF essence registry.
- **Integration role:** Extends demux recognition beyond strict SMPTE mappings via `mxf_custom_init()`.
- **Risks/study notes:**  
  Parsing is intentionally permissive (“blindly accept” essence element).  
  Wrapping is assumed frame-wrapped; malformed or variant files may be misinterpreted.

## `mxfcustom.h`
- **Purpose:** Header exposing custom mapping init.
- **Important symbols/config:** `void mxf_custom_init (void);`
- **Dependencies:** `gst/gst.h`.
- **Integration role:** Invoked from global MXF init chain.
- **Risks/study notes:** None beyond relying on runtime handler behavior in `mxfcustom.c`.

## `mxfd10.c`
- **Purpose:** SMPTE 386M D-10 mapping for both picture and embedded AES3-like sound payloads in MXF.
- **Important symbols/config:**  
  Track detector `mxf_is_d10_essence_track`; picture handler `mxf_d10_picture_handle_essence_element`; sound handler `mxf_d10_sound_handle_essence_element` (AES3 word unpacking); `MXFD10AudioMappingData`; essence handler registration in `mxf_d10_init()`.
- **Dependencies:** GStreamer core/audio APIs, MPEG helper (`mxf_mpeg_is_mpeg2_keyframe`), MXF essence/descriptor APIs.
- **Integration role:** Demux path chooses audio vs video caps from descriptors and performs payload normalization for audio to raw PCM-like buffers.
- **Risks/study notes:**  
  Sound unpack logic assumes fixed framing layout (`(size-4) % 32 == 0`, always 8-channel slots) and only supports 16/24-bit.  
  Audio branch adds `GST_TAG_VIDEO_CODEC` (“SMPTE D-10 Audio”), likely semantically wrong tag key.  
  Channel layout is not set (FIXME), so downstream channel semantics may be ambiguous.

## `mxfd10.h`
- **Purpose:** Header for D-10 mapping registration.
- **Important symbols/config:** `void mxf_d10_init (void);`
- **Dependencies:** `gst/gst.h`.
- **Integration role:** Called from MXF global initializer to enable D-10 handler.
- **Risks/study notes:** Interface is minimal; behavior entirely in `mxfd10.c`.


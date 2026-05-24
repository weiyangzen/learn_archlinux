# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegtsmux/gstbasetsmuxjpeg2000.h

Source group: `group-024473-ba2c1049d096`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegtsmux/gstatscmux.c`
- Purpose: Implements `atscmux`, a `GstBaseTsMux` subclass that emits ATSC-oriented MPEG-TS (not generic DVB/ISO-only TS).
- Important symbols/configuration: `GstATSCMux` type registration; sink/src pad templates; custom stream type `ATSCMUX_ST_PS_AUDIO_EAC3 (0x87)`; overrides `create_ts_mux` and `handle_media_type`.
- Dependencies: `gstbasetsmux` base class, `tsmux` internals, `gst/mpegts` ATSC section/descriptors APIs.
- Integration role: Adds ATSC SI tables (MGT/STT/RRT) at mux creation; customizes PMT ES descriptors for E-AC3/AC3; custom stream creation for AC3/E-AC3 PES IDs.
- Risks: Descriptor bitfields are largely hardcoded (service type/channel mapping assumptions); unknown/edge channel layouts are collapsed to coarse buckets; only `audio/x-eac3` is custom-mapped in `handle_media_type`.
- Study notes: Good reference for how to extend `GstBaseTsMux` via `handle_media_type`, `create_ts_mux`, and per-stream descriptor callbacks.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegtsmux/gstatscmux.h`
- Purpose: Declares `GstATSCMux`/`GstATSCMuxClass` and public type/registration macros.
- Important symbols/configuration: `GST_TYPE_ATSCMUX`, `GST_ELEMENT_REGISTER_DECLARE(atscmux)`.
- Dependencies: `gstbasetsmux.h`, `gst/base/base.h`.
- Integration role: Minimal ABI surface enabling plugin registration and subclass wiring.
- Risks: No extra state fields in struct; all behavior lives in `.c`.
- Study notes: Template for lightweight mux subclass headers in GStreamer.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegtsmux/gstbasetsmux.c`
- Purpose: Core multiplexer engine shared by `mpegtsmux` and `atscmux`; handles pad lifecycle, stream typing/mapping, packetization, timing, SI handling, SCTE-35, and aggregator scheduling.
- Important symbols/configuration: `GstBaseTsMuxPad` (`stream-number` property); mux properties (`prog-map`, PAT/PMT/SI/PCR intervals, bitrate, alignment, SCTE-35 controls, `enable-custom-mappings`, audio PES target time/bytes); stream-type mapping in `gst_base_ts_mux_create_or_update_stream`; event handlers for force-key-unit and SCTE-35.
- Dependencies: `GstAggregator`, `GstAdapter`, `gst/mpegts`, `pbutils` codec helpers, video color helpers, `tsmux` backend, helper modules (`aac`, `opus`, `ttxt`, `jpeg2000`, `jpegxs`).
- Integration role: Converts caps/tags/events into `TsMuxProgram`/`TsMuxStream` configuration and pushes finalized TS packets upstream through subclass hooks.
- Risks: High complexity + lock/event interplay; notable suspicious spots include `max_bitrate` tag assignment typo (`ts_pad->max_bitrate = bitrate`), JPEG2000 max-rate expression uses `^` (XOR, not exponent), and writable operations after `GST_MAP_READ` in EOS stuffing path.
- Study notes: Central file for behavior/debugging; read in passes: initialization/reset, stream creation, event handling, aggregation loop, property plumbing.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegtsmux/gstbasetsmux.h`
- Purpose: Declares base mux/pad structs, subclass vfunc API, and key state/properties.
- Important symbols/configuration: `GstBaseTsMuxPad` prepare hooks (`prepare_func`, `prepared_size_func`, `free_func`); `GstBaseTsMuxClass` vfuncs (`create_ts_mux`, `handle_media_type`, `allocate_packet`, `output_packet`, `reset`, `drain`).
- Dependencies: GStreamer core/base + `tsmux/tsmux.h`.
- Integration role: Contract between base core and format-specific subclasses/helpers.
- Risks: Header still exposes legacy `GstBaseTsPadData` (`GstCollectData`) alongside aggregator-based design, which can confuse maintenance.
- Study notes: Start here to understand extension points before reading `gstbasetsmux.c`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegtsmux/gstbasetsmuxaac.c`
- Purpose: AAC preprocessing to ADTS-framed PES payloads for MPEG-TS.
- Important symbols/configuration: `gst_base_ts_mux_prepare_aac_adts`; MPEG-4 parser from AudioSpecificConfig; MPEG-2 dummy codec-data builder from caps; `gst_base_ts_mux_prepared_size_aac`.
- Dependencies: `gst/pbutils` AAC helpers, `gstbasetsmux` pad hooks.
- Integration role: Selected by base mux when AAC stream format is `raw`; ensures payloads are PES-ready.
- Risks: Strict caps requirements (`profile`, `rate`, `channels` for MPEG-2 path); unsupported values hard-fail negotiation.
- Study notes: Useful when diagnosing AAC not-negotiated or malformed ADTS output.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegtsmux/gstbasetsmuxaac.h`
- Purpose: Public prototypes for AAC prep and size calculation helpers.
- Important symbols/configuration: `prepare_aac_mpeg4`, `prepare_aac_mpeg2`, `aac_mpeg2_make_codec_data`, `prepared_size_aac`.
- Dependencies: `gstbasetsmux.h`.
- Integration role: Consumed by base mux stream setup path.
- Risks: None beyond function contract correctness.
- Study notes: Small interface; behavior details are entirely in `.c`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegtsmux/gstbasetsmuxjpeg2000.c`
- Purpose: Builds JPEG2000-over-TS ELSM headers and prepends them to frame payloads.
- Important symbols/configuration: `gst_base_ts_mux_prepare_jpeg2000`; fixed header size (38 progressive / 48 interlaced); fields from `j2k_private_data` (`frat`, `brat`, color spec, time code).
- Dependencies: `GstByteWriter`, `gstbasetsmuxjpeg2000.h`.
- Integration role: Registered as `prepare_func` for `image/x-jpc` streams by base mux.
- Risks: Interlaced path declared unsupported but code remains partially present; timestamp-derived HHMMSSFF may be sensitive to upstream PTS quality.
- Study notes: Focuses on encapsulation, not codestream validation.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegtsmux/gstbasetsmuxjpeg2000.h`
- Purpose: JPEG2000 helper declarations and private prep data struct.
- Important symbols/configuration: `j2k_private_data` and colorspec enum.
- Dependencies: `gstbasetsmux.h`.
- Integration role: Shared contract between base mux and JPEG2000 helper.
- Risks: Enum name typo (`GstGstBaseTsJpeg2000ColorSpec`) is odd but harmless unless exported usage depends on naming clarity.
- Study notes: Keep in sync with fields filled in `gst_base_ts_mux_create_or_update_stream`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegtsmux/gstbasetsmuxjpegxs.c`
- Purpose: Prepends `jxes` elementary-stream header for JPEG-XS PES payloads.
- Important symbols/configuration: `gst_base_ts_mux_prepare_jpegxs`; fixed 30-byte header including `brat/frat/schar/Ppih/Plev/colorimetry/timecode`.
- Dependencies: `GstMpegtsJpegXsDescriptor` data (stored in `pad->prepare_data`), `GstByteWriter`.
- Integration role: Used when base mux maps `image/x-jxsc` to JPEG-XS stream type and descriptor.
- Risks: Reallocates/regenerates header every buffer (explicit FIXME); relies on valid PTS for timecode fields.
- Study notes: Complements base mux descriptor construction (`gst_base_ts_mux_jpegxs_descriptor`).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegtsmux/gstbasetsmuxjpegxs.h`
- Purpose: Declares JPEG-XS prepare/free APIs.
- Important symbols/configuration: `jpegxs_private_data` struct is declared but current `.c` uses `GstMpegtsJpegXsDescriptor` instead.
- Dependencies: `gstbasetsmux.h`.
- Integration role: Interface for JPEG-XS helper module.
- Risks: Header/data-model drift (unused or stale struct) may mislead future maintainers.
- Study notes: Treat `.c` + base mux descriptor path as source of truth.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegtsmux/gstbasetsmuxopus.c`
- Purpose: Wraps Opus frames with control header for TS packetization and carries clipping metadata.
- Important symbols/configuration: `gst_base_ts_mux_prepare_opus`; variable-length AU size encoding; optional clipping start/end fields; `prepared_size_opus`.
- Dependencies: `gst/audio` clipping metadata API.
- Integration role: Selected by base mux for `audio/x-opus`.
- Risks: Contains known interoperability note (`FIXME`) about AU-size semantics vs ffmpeg/sample streams.
- Study notes: Key for diagnosing decoder compatibility with Opus-in-TS streams.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegtsmux/gstbasetsmuxopus.h`
- Purpose: Opus helper function declarations.
- Important symbols/configuration: `prepare_opus`, `prepared_size_opus`.
- Dependencies: `gstbasetsmux.h`.
- Integration role: Simple helper API used by base mux.
- Risks: None specific in header.
- Study notes: Implementation detail lives fully in `.c`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegtsmux/gstbasetsmuxttxt.c`
- Purpose: Formats DVB teletext payload to meet PES/TS packet sizing constraints from EN 300 472.
- Important symbols/configuration: Adds `data_identifier` when missing; computes stuffing so PES payload fits integral TS payload units with 45-byte fixed PES header assumption.
- Dependencies: `gstbasetsmux` prep hook model.
- Integration role: Used for `application/x-teletext` streams by base mux.
- Risks: Assumes payload has at least one byte when checking identifier; bad/empty buffers could be problematic without upstream guarantees.
- Study notes: Deterministic sizing logic is mirrored in `prepared_size_teletext`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegtsmux/gstbasetsmuxttxt.h`
- Purpose: Teletext helper declarations.
- Important symbols/configuration: `prepare_teletext`, `prepared_size_teletext`.
- Dependencies: `gstbasetsmux.h`.
- Integration role: Plugs into base mux per-pad preparation.
- Risks: None in header.
- Study notes: Keep function pair consistent (actual output size must match predicted size).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegtsmux/gstmpegtsmux.c`
- Purpose: Concrete `mpegtsmux` element subclass implementing standard MPEG-TS and optional M2TS (192-byte Blu-ray style) output.
- Important symbols/configuration: `m2ts-mode` property; sink caps breadth (video/audio/metadata codecs); overrides allocate/output/reset/drain.
- Dependencies: `GstBaseTsMux`, `GstAdapter`, packet/PCR interpolation logic in subclass.
- Integration role: Production mux element most pipelines use; delegates core behavior to base mux while customizing packet size and M2TS timestamp prefixing.
- Risks: PCR interpolation and adapter chunk processing are timing-sensitive; incorrect PCR cadence can hurt downstream A/V sync in M2TS mode.
- Study notes: Read with base class to understand where subclass hook boundaries are.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegtsmux/gstmpegtsmux.h`
- Purpose: Declares `GstMpegTsMux` struct/class and subclass state fields.
- Important symbols/configuration: M2TS state (`previous_pcr`, `pcr_rate_num/den`, `adapter`).
- Dependencies: `gstbasetsmux.h`.
- Integration role: ABI surface for the standard mux element.
- Risks: No extra guards in header; correctness depends on reset/init behavior in `.c`.
- Study notes: Small, straightforward subclass declaration.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegtsmux/gstmpegtsmuxplugin.c`
- Purpose: Plugin entry point registering both `mpegtsmux` and `atscmux`.
- Important symbols/configuration: `plugin_init`, `GST_PLUGIN_DEFINE`.
- Dependencies: element headers and GStreamer plugin macros.
- Integration role: Single shared plugin module exposes both muxers.
- Risks: Registration uses `ret |= ...`; functional but non-idiomatic boolean aggregation.
- Study notes: Minimal bootstrapping file.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mpegtsmux/meson.build`
- Purpose: Build definition for the `gstmpegtsmux` plugin library and docs source list.
- Important symbols/configuration: `tsmux_sources`, `tsmux_headers`, plugin source metadata, `-DGST_USE_UNSTABLE_API`, dependencies (`gstmpegts`, `gsttag`, `gstpbutils`, `gstaudio`, `gstvideo`, `gstbase`).
- Dependencies: Meson options (`mpegtsmux`), shared include dirs/config vars.
- Integration role: Controls compilation/link/install and conditional build disablement.
- Risks: Any source/header list drift can break build or omit docs coverage.
- Study notes: Confirms module boundaries and external link dependencies for this subgroup.


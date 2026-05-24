# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/mpegts/gst-atsc-descriptor.h

Source group: `group-024400-5b78fa8adcf3`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/mpegts/gst-atsc-descriptor.h`
- **Purpose:** Declares ATSC-specific MPEG-TS descriptor tag values used by parser/packetizer code.
- **Important symbols/config:** `GstMpegtsATSCDescriptorType` enum (A/65, A/53:3, A/90 ranges), compat macro `GST_MTS_DESC_AC3_AUDIO_STREAM`.
- **Dependencies:** `gst/gst.h`, `gst/mpegts/mpegts-prelude.h`; no implementation logic.
- **Integration role:** Shared constant registry for descriptor dispatch and API consumers.
- **Risks:** Header is static mapping only; drift risk if newer ATSC code points are not added.
- **Study notes:** Cross-check numeric tags against ATSC tables when debugging descriptor decode mismatches.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/mpegts/gst-atsc-section.c`
- **Purpose:** Implements ATSC section parsing/boxing/packetizing for VCT, MGT, EIT, ETT, STT, RRT and ATSC multi-string helpers.
- **Important symbols/config:** `gst_mpegts_section_get_atsc_*`, `gst_mpegts_section_from_atsc_*`, `_parse_atsc_*`, `_packetize_*`, boxed types via `G_DEFINE_BOXED_TYPE`, GPS->UTC constant `GPS_TO_UTC_TICKS`.
- **Dependencies:** Core/private MPEGTS helpers (`__common_section_checks`, `_packetize_common_section`, `gst_mpegts_parse_descriptors`), GLib containers and encoding conversion (`g_convert`).
- **Integration role:** Main ATSC SI/PSIP bridge from raw section bytes to public structs and back for muxing.
- **Risks:** `_packetize_mgt()` indexes `mgt->tables` with constant `1` instead of loop index; `_packetize_rrt()` writes `rrt->names` where `dim->names` is expected; `_parse_atsc_mult_string()` stores borrowed `compressed_data` pointers but free path deallocates them (ownership hazard); `_parse_rrt()` has weak bounds checks on nested variable-length fields; compressed string modes are explicitly unsupported (`GST_FIXME`).
- **Study notes:** Minimum-size gates vary per table (`16/17/14/20` etc.); STT UTC conversion is lazy-cached via `gst_mpegts_atsc_stt_get_datetime_utc()`.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/mpegts/gst-atsc-section.h`
- **Purpose:** Public ATSC section API and data model declarations.
- **Important symbols/config:** `GstMpegtsSectionATSCTableID`, `GstMpegtsATSCStreamType`, structs for `VCT/MGT/EIT/ETT/STT/RRT`, constructors (`*_new`) and section getters/builders.
- **Dependencies:** `gstmpegtssection.h`, `gstmpegtsdescriptor.h`, GObject type system.
- **Integration role:** ABI boundary for applications/plugins consuming ATSC metadata through gst-mpegts.
- **Risks:** Potential type inconsistency: `GstMpegtsAtscETT::protocol_version` is `guint16` but parser reads one byte; STT datetime getter requires non-const `GstMpegtsAtscSTT*` (noted by inline FIXME).
- **Study notes:** Ownership semantics are encoded in introspection annotations (`transfer full/none`), especially for descriptor arrays.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/mpegts/gst-dvb-descriptor.c`
- **Purpose:** Large implementation of DVB descriptor parsing (and some creation) across SI/service/delivery/event/linkage/audio extensions.
- **Important symbols/config:** Descriptor parsers `gst_mpegts_descriptor_parse_*`, creators like `*_from_dvb_service`, BCD decode macros, many boxed helper types and free functions.
- **Dependencies:** Private descriptor checks (`__common_desc_*`), encoding helpers (`get_encoding_and_convert`, `dvb_text_from_utf8`, `convert_lang_code`), GLib arrays/ptr-arrays.
- **Integration role:** Core descriptor decode layer used by DVB section parsers and end-user metadata extraction.
- **Risks:** `gst_mpegts_descriptor_parse_satellite_delivery_system()` appears to extract polarization from wrong bit position (`>>7`); `gst_mpegts_descriptor_parse_audio_preselection_list()` reuses loop variable `i` in nested loops (outer loop corruption risk); `gst_mpegts_descriptor_parse_dvb_frequency_list()` can append uninitialized `freq` for unsupported `type`; many variable-length loops trust internal lengths heavily.
- **Study notes:** Good pattern for ownership: parse APIs returning allocated structs usually have paired `*_free`; conversion failures emit warnings but often continue partially.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/mpegts/gst-dvb-descriptor.h`
- **Purpose:** Public declarations for DVB descriptor tags, extended tags, payload structs, enums, and parse/build APIs.
- **Important symbols/config:** `GstMpegtsDVBDescriptorType`, `GstMpegtsDVBExtendedDescriptorType`, delivery-system enums (modulation/FEC/guard/transmission), linkage/event/component/multilingual structs, audio preselection API.
- **Dependencies:** `gst/gst.h`, `mpegts-prelude.h`.
- **Integration role:** Canonical API surface for DVB descriptor consumers and bindings.
- **Risks:** Very broad ABI surface increases compatibility burden; some enum identifiers are minimally namespaced (e.g., teletext values), increasing collision risk in large C builds.
- **Study notes:** Keep parser/free pairings aligned (`transfer full` outputs require explicit free function where provided).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/mpegts/gst-dvb-section.c`
- **Purpose:** Implements DVB section parsing and partial packetizing for EIT, BAT, NIT, SDT, TDT, TOT, SIT.
- **Important symbols/config:** `_parse_utc_time()` (MJD + BCD conversion), `gst_mpegts_section_get_*` accessors, builders `gst_mpegts_section_from_nit/sdt`, packetizers `_packetize_nit/_packetize_sdt`.
- **Dependencies:** MPEGTS private helpers/checks, descriptor parser, GLib/GStreamer datetime.
- **Integration role:** Main DVB SI section codec layer (raw bytes <-> typed structs) used by demuxers/muxers and metadata APIs.
- **Risks:** File TODO confirms missing/partial coverage (BAT/CAT/TSDT implementation gaps); several parsers rely on internal loop lengths and could fail hard on malformed sections; TOT parser does not visibly validate descriptor loop length against remaining bytes before descriptor parse.
- **Study notes:** NIT/SDT packetizers enforce 1024-byte section cap; table_id controls “actual vs other” booleans.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/mpegts/gst-dvb-section.h`
- **Purpose:** Public DVB section IDs and section-structure API declarations.
- **Important symbols/config:** `GstMpegtsSectionDVBTableID`, `GstMpegtsRunningStatus`, structs/APIs for `NIT/BAT/SDT/EIT/TOT/SIT`.
- **Dependencies:** `gstmpegtssection.h`, `gstmpegtsdescriptor.h`.
- **Integration role:** External API contract for DVB SI section introspection and construction.
- **Risks:** Macro typo likely: `GST_TYPE_MPEGTS_BAT_STREAM` maps to `gst_mpegts_bat_get_type()` instead of stream type getter.
- **Study notes:** Only some table types have “from_*” constructors (not all parsed types are packetizable through public API).

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/mpegts/gst-hdmv-section.h`
- **Purpose:** Declares Blu-ray/HDMV stream-type constants.
- **Important symbols/config:** `GstMpegtsHdmvStreamType` enum (LPCM/AC3/DTS/EAC3/PGS/IGS/subtitle/secondary audio).
- **Dependencies:** Generic section/descriptor headers.
- **Integration role:** Stream-type mapping constants for PMT elementary stream interpretation in HDMV contexts.
- **Risks:** Header-only constants; no parser/runtime validation here.
- **Study notes:** Useful when distinguishing standard MPEG-TS stream types from Blu-ray private ranges.

## FILE: `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst-libs/gst/mpegts/gst-isdb-descriptor.h`
- **Purpose:** Declares ISDB descriptor tag constants (ARIB B10-oriented range).
- **Important symbols/config:** `GstMpegtsISDBDescriptorType` enum (`0xC0`+ descriptors like copy control, logo transmission, event group, service group).
- **Dependencies:** `gst/gst.h`, `mpegts-prelude.h`.
- **Integration role:** Constant set for ISDB descriptor identification and future parser dispatch.
- **Risks:** Coverage is partial (`/* ... */` placeholder), so consumers may encounter unknown ISDB tags.
- **Study notes:** Treat this as registry scaffolding; actual parse support likely lives elsewhere or is incomplete.


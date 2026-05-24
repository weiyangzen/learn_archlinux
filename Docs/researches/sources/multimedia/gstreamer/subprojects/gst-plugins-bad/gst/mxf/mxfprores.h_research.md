# Research: sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mxf/mxfprores.h

Source group: `group-024480-e755b10d6571`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mxf/mxfmpeg.c`
- **Purpose:** MXF mapping for MPEG-family essence (SMPTE 381M, RP2008): parse/read/write MPEG descriptors, detect essence tracks, build caps/tags, and provide mux/demux handlers for MPEG audio/video in MXF.
- **Important symbols/config:** `MXFMetadataMPEGVideoDescriptor` type; UL constants for local tags; `mxf_mpeg_is_mpeg2_keyframe()`; `mxf_mpeg_*_handle_essence_element`; `mxf_mpeg_*_get_descriptor`; writer registrations in `mxf_mpeg_init()`.
- **Dependencies:** GStreamer core/base (`GstCaps`, `GstBuffer`, `GstAdapter`, `GstByteReader`), MXF metadata/essence infrastructure (`mxfessence.h`, `mxfquark.h`), UL/tag helpers.
- **Integration role:** Central codec bridge for MPEG in MXF pipeline, connecting demux path (MXF->caps/buffers) and mux path (caps/buffers->MXF descriptors/essence elements).
- **Risks:** Multiple known TODOs (PES unsupported, timestamp forwarding, AAC caveats). Likely defects: `max_gop` write path copies `_identical_gop_ul` instead of `_max_gop_ul`; debug print for `const_b_frames` logs `single_sequence`; sentinel use on `gboolean` (`single_sequence = -1`) is fragile.
- **Study notes:** Verify descriptor UL/tag correctness against SMPTE tables; review MPEG frame/keyframe splitting logic with fragmented/partial buffers; test round-trip metadata fidelity for MPEG-2/4 and AVC.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mxf/mxfmpeg.h`
- **Purpose:** Public interface for MPEG MXF mapping module.
- **Important symbols/config:** `mxf_mpeg_init()`, `mxf_mpeg_is_mpeg2_keyframe()`.
- **Dependencies:** `gst/gst.h`.
- **Integration role:** Minimal entry points used by MXF plugin init and possibly shared keyframe checks.
- **Risks:** Very narrow API exposure; most behavior is internal and harder to unit-test directly.
- **Study notes:** Track call sites of `mxf_mpeg_is_mpeg2_keyframe()` to understand index/keyframe policy interactions.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mxf/mxfmux.c`
- **Purpose:** MXF muxer element implementation (`mxfmux`) using `GstAggregator`; builds MXF structural metadata, partitions, essence KLV packets, index tables, and final RIP/footer rewrite.
- **Important symbols/config:** `GstMXFMux`, `GstMXFMuxPad`, state machine (`HEADER/DATA/EOS/ERROR`), `gst_mxf_mux_create_metadata()`, `gst_mxf_mux_handle_buffer()`, `gst_mxf_mux_handle_eos()`.
- **Dependencies:** GStreamer aggregator/base APIs; MXF metadata/partition/index serialization helpers; essence writer registry from `mxfessence`.
- **Integration role:** Core writer pipeline endpoint producing complete MXF files from per-stream essence writers (mpeg/up/vanc/etc.).
- **Risks:** Only first essence stream is indexed; live timeout unsupported; seek disabled; complex metadata list splicing is brittle; `_sort_mux_pads()` likely bug (`pa - pa` in tie-breaker, so ordering for same track type is broken).
- **Study notes:** Focus on header/footer rewrite invariants, index temporal-offset math, and edit-rate synchronization across tracks (existing FIXME about mixed rates).

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mxf/mxfmux.h`
- **Purpose:** Type definitions for `GstMXFMux` and mux state.
- **Important symbols/config:** `GstMXFMuxState`; `GstMXFMux` fields for partition/primer/metadata/index bookkeeping.
- **Dependencies:** `gstaggregator`, `gstadapter`, MXF essence types.
- **Integration role:** Shared internal structure contract for `mxfmux.c` and plugin type system.
- **Risks:** Many mutable internals in one struct increase coupling and error surface.
- **Study notes:** Map struct fields to lifecycle phases (`reset`, `header write`, `data`, `eos`) for easier debugging.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mxf/mxfprores.c`
- **Purpose:** Demux-side MXF mapping for Apple ProRes (RDD 44), deriving `video/x-prores` caps/profile from MXF descriptors.
- **Important symbols/config:** `mxf_is_prores_essence_track`, `mxf_prores_create_caps`, profile mapping via `picture_essence_coding.u[14]`.
- **Dependencies:** MXF descriptor types, essence handler registration, GStreamer caps/tags.
- **Integration role:** Adds ProRes track recognition/decoding metadata in MXF demux path.
- **Risks:** Read-only mapping (no writer); strict profile checks may reject non-standard files.
- **Study notes:** Validate profile byte mapping against real camera/vendor files and fallback behavior for unknown values.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mxf/mxfprores.h`
- **Purpose:** Public init declaration for ProRes mapping module.
- **Important symbols/config:** `mxf_prores_init()`.
- **Dependencies:** `gst/gst.h`.
- **Integration role:** Module registration hook during MXF plugin startup.
- **Risks:** None significant beyond init ordering.
- **Study notes:** Confirm init is called alongside other essence handlers.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mxf/mxfquark.c`
- **Purpose:** Initializes static `GQuark` table for MXF metadata field names.
- **Important symbols/config:** `_quark_strings[]`, `_mxf_quark_table`, `mxf_quark_initialize()`.
- **Dependencies:** GLib quark API, `mxfquark.h`.
- **Integration role:** Canonical field-key intern table used by MXF metadata-to-`GstStructure` conversions.
- **Risks:** Enum/string count mismatch only warned at runtime; table order must match `MXFQuarkId` exactly.
- **Study notes:** Any new quark must update both enum and string table in lockstep.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mxf/mxfquark.h`
- **Purpose:** Declares `MXFQuarkId` enum and quark access macro.
- **Important symbols/config:** `MXF_QUARK_*` enum entries; `MXF_QUARK(q)` macro; `mxf_quark_initialize()`.
- **Dependencies:** GLib/GStreamer for `GQuark`.
- **Integration role:** Shared metadata key namespace across MXF modules.
- **Risks:** Large enum is easy to desynchronize with `mxfquark.c`.
- **Study notes:** Treat as ABI-like contract for internal metadata serialization keys.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mxf/mxftypes.c`
- **Purpose:** Core MXF primitive utilities: UL packet classification, BER size encoding, UUID/UMID/timestamp/fraction/product-version parsing, partition/primer/index/RIP parsing+serialization, local-tag helpers.
- **Important symbols/config:** `mxf_partition_pack_*`, `mxf_primer_pack_*`, `mxf_index_table_segment_*`, `mxf_local_tag_*`, UUID/UMID/timestamp converters.
- **Dependencies:** `mxful`, GStreamer byte macros, GLib hash/alloc/time.
- **Integration role:** Foundation used by muxer, demuxer, and essence modules for all binary MXF container operations.
- **Risks:** Some suspicious logic: `mxf_fill_to_buffer()` zero-fill offset appears wrong (`map.data + slen`); `mxf_timestamp_set_now()` stores microseconds into millisecond field; `mxf_product_version_is_valid()` name/logic appear inverted.
- **Study notes:** High-priority for unit/property tests on parse/write round-trips and boundary sizes.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mxf/mxftypes.h`
- **Purpose:** Declarations for MXF primitive structs/enums and utility APIs.
- **Important symbols/config:** `MXFUUID`, `MXFUMID`, `MXFTimestamp`, `MXFPartitionPack`, `MXFPrimerPack`, `MXFIndexTableSegment`; tag constants and function prototypes.
- **Dependencies:** `mxful.h`, GStreamer/GLib types.
- **Integration role:** Shared low-level API contract for all MXF modules.
- **Risks:** Very broad surface; mistakes here cascade widely.
- **Study notes:** Use as map of available helpers before adding duplicate parsing logic elsewhere.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mxf/mxful.c`
- **Purpose:** UL constant table and UL helper operations (compare/subclass/hash/string/array parse).
- **Important symbols/config:** `_mxf_ul_table[]`, `mxf_ul_is_equal`, `mxf_ul_is_subclass`, `mxf_ul_to_string` / `from_string`.
- **Dependencies:** `mxful.h`, GLib/GStreamer utility macros.
- **Integration role:** Canonical UL registry and matching logic underpinning all MXF key recognition.
- **Risks:** Hard-coded table maintenance burden; silent spec drift risk if constants age or are incomplete.
- **Study notes:** Validate frequently-used ULs against current SMPTE docs and vendor extensions.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mxf/mxful.h`
- **Purpose:** UL struct/enum definitions and helper API declarations.
- **Important symbols/config:** `MXFUL`, `MXFULId`, `MXF_UL(id)` macro.
- **Dependencies:** `gst/gst.h`.
- **Integration role:** Exposes UL taxonomy and lookup macro to all MXF modules.
- **Risks:** Enum order must match `_mxf_ul_table`.
- **Study notes:** When adding UL IDs, update both header enum and C table atomically.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mxf/mxfup.c`
- **Purpose:** MXF mapping for uncompressed picture essence (SMPTE 384M), both demux (descriptor->caps + frame reshaping) and mux (caps->descriptor + writer).
- **Important symbols/config:** RGBA/CDCI mapping tables; `MXFUPMappingData`; `mxf_up_handle_essence_element`; `mxf_up_write_func`; writer registration in `mxf_up_init()`.
- **Dependencies:** GStreamer video/base APIs, MXF descriptor classes and essence registry.
- **Integration role:** Enables raw video MXF interoperability across multiple packed pixel formats.
- **Risks:** Interlaced handling called out as TODO; limited CDCI formats; image offset semantics deserve scrutiny (`resize` math and offset checks are easy to misapply).
- **Study notes:** Verify stride/padding transformations with odd widths and large resolutions; test descriptor-derived offsets from real-world files.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mxf/mxfup.h`
- **Purpose:** Public init declaration for uncompressed-picture mapping.
- **Important symbols/config:** `mxf_up_init()`.
- **Dependencies:** `gst/gst.h`.
- **Integration role:** Registration entry for handler/writer.
- **Risks:** None notable.
- **Study notes:** Confirm pad template caps align with mapping tables.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mxf/mxfvanc.c`
- **Purpose:** MXF mapping for VANC/ANC data (SMPTE 436M), including optional conversion to/from ST-2038 framing.
- **Important symbols/config:** `MXFMetadataVANCDescriptor`; `HANDLE_AS_ST2038` global toggle; `GST_VANC_AS_CEA708` env switch; `mxf_vanc_to_st2038`, `mxf_st2038_to_vanc_write_func`, header parse/extract helpers.
- **Dependencies:** GStreamer byte/bit reader-writer APIs, MXF metadata/essence infrastructure.
- **Integration role:** Data-essence path for captions/ANC in MXF, with bridging between legacy CEA-708 CDP and ST-2038 packetization.
- **Risks:** Global behavior toggle via env var can change caps/runtime semantics; parsing is bit-level and fragile on malformed packets; partial parse paths may produce gaps/errors depending on packet validity.
- **Study notes:** Add focused tests for round-trip ST-436 <-> ST-2038 conversion, checksum/parity, and mixed packet edge cases.

## `sources/multimedia/gstreamer/subprojects/gst-plugins-bad/gst/mxf/mxfvanc.h`
- **Purpose:** VANC module API and ST-2038 ANC header struct definition.
- **Important symbols/config:** `St2038AncHeader`, `mxf_vanc_init()`.
- **Dependencies:** `gst/gst.h`.
- **Integration role:** Shared struct contract for ST-2038 parsing helpers within VANC module.
- **Risks:** Header fields assume specific bit-width semantics; misuse can break conversion logic.
- **Study notes:** Keep this struct aligned with parser/writer expectations when extending ST-2038 handling.


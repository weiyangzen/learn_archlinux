# Research: sources/multimedia/v4l-utils/lib/include/libdvbv5/desc_atsc_service_location.h

Source group: `group-026278-071153dd818c`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## sources/multimedia/v4l-utils/lib/include/libdvbv5/atsc_eit.h
- **Purpose:** Declares ATSC EIT (Event Information Table) data structures and parser/print/free APIs (ATSC A/65).
- **Important symbols/config:** `ATSC_TABLE_EIT (0xCB)`, `struct atsc_table_eit_event`, `struct atsc_table_eit`, `atsc_eit_event_foreach`, `atsc_time()`.
- **Dependencies:** `atsc_header.h`, `dvb_table_header`, `dvb_desc`, `dvb_v5_fe_parms`, `time.h`.
- **Integration role:** Used by section/table parsing layer to decode ATSC schedule/event metadata and attach descriptor chains.
- **Risks:** Heavy use of packed bitfields + endian conversion assumptions; linked-list ownership must match `atsc_table_eit_free()`; macro iteration style can hide control-flow mistakes.
- **Study notes:** Track which fields are raw bit-mapped vs post-parse metadata (`descriptor`, `next`, `start`, `source_id`).

## sources/multimedia/v4l-utils/lib/include/libdvbv5/atsc_header.h
- **Purpose:** Shared ATSC constants/macros for PSIP table handling.
- **Important symbols/config:** `ATSC_BASE_PID (0x1FFB)`, deprecated helper macros `ATSC_HEADER()` and `ATSC_TABLE_HEADER_PRINT()`.
- **Dependencies:** `header.h` for `dvb_table_header`.
- **Integration role:** Common include for ATSC table headers so parsers stay consistent.
- **Risks:** Macro-based struct fragments are deprecated; macro expansion can be fragile.
- **Study notes:** Prefer explicit fields in new code instead of `ATSC_HEADER()`.

## sources/multimedia/v4l-utils/lib/include/libdvbv5/cat.h
- **Purpose:** Defines DVB/ATSC CAT (Conditional Access Table) parser API and table struct.
- **Important symbols/config:** `DVB_TABLE_CAT (0x01)`, `DVB_TABLE_CAT_PID (0x0001)`, `struct dvb_table_cat`.
- **Dependencies:** `header.h`, descriptor infrastructure (`dvb_desc`).
- **Integration role:** Entry point for extracting CA descriptors from CAT sections.
- **Risks:** Descriptor list lifecycle must be freed correctly; comments label CAT as “ATSC” though IDs are DVB-standard.
- **Study notes:** CAT parser is small but central for CA-system discovery.

## sources/multimedia/v4l-utils/lib/include/libdvbv5/countries.h
- **Purpose:** Country-code conversion API (ISO 3166 mappings).
- **Important symbols/config:** Large `enum dvb_country_t`; conversion APIs (`a2`, `a3`, reverse lookup, locale guess).
- **Dependencies:** C runtime only.
- **Integration role:** Supports regional defaults (delivery-system variants, charset/country behavior elsewhere).
- **Risks:** Enum ordering is ABI-sensitive; stale naming from old ISO names may persist.
- **Study notes:** Treat enum values as stable IDs, not reorderable taxonomy.

## sources/multimedia/v4l-utils/lib/include/libdvbv5/crc32.h
- **Purpose:** MPEG-TS CRC32 calculation API.
- **Important symbols/config:** `dvb_crc32(uint8_t *data, size_t datalen, uint32_t crc)`, initial CRC commonly `0xFFFFFFFF`.
- **Dependencies:** stdint/size types.
- **Integration role:** Section integrity checks during table parsing.
- **Risks:** Mutable pointer signature (`uint8_t *`) despite logical read-only intent; caller must supply correct initial seed/polynomial context.
- **Study notes:** Verify all call sites use consistent seed and include/exclude CRC bytes correctly.

## sources/multimedia/v4l-utils/lib/include/libdvbv5/desc_atsc_service_location.h
- **Purpose:** ATSC service-location descriptor structs and init/print/free functions.
- **Important symbols/config:** `struct atsc_desc_service_location`, per-element `stream_type`, `elementary_pid`, `ISO_639_language_code`.
- **Dependencies:** `descriptors.h`, `dvb_desc`.
- **Integration role:** Parses ATSC PMT/service stream-component mapping.
- **Risks:** Dynamic allocation for elementary arrays; packed bitfields + endian handling must be exact.
- **Study notes:** Correlate parsed PIDs with PMT elementary streams when debugging mismatches.

## sources/multimedia/v4l-utils/lib/include/libdvbv5/desc_ca.h
- **Purpose:** Conditional Access descriptor representation and handlers.
- **Important symbols/config:** `struct dvb_desc_ca` with `ca_id`, 13-bit `ca_pid`, optional `privdata`; field-range macros.
- **Dependencies:** `descriptors.h`.
- **Integration role:** Core CA metadata decoding from PMT/CAT descriptors.
- **Risks:** `privdata` ownership/length consistency; packed bitfield portability.
- **Study notes:** Validate `privdata_len` against descriptor `length` during parser review.

## sources/multimedia/v4l-utils/lib/include/libdvbv5/desc_ca_identifier.h
- **Purpose:** CA_identifier descriptor API (list of CA system IDs).
- **Important symbols/config:** `struct dvb_desc_ca_identifier` (`caid_count`, `caids` array).
- **Dependencies:** `descriptors.h`.
- **Integration role:** Signals which CA systems are associated with bouquet/service/event.
- **Risks:** Header macros appear incorrect: `dvb_desc_ca_identifier_field_first/last` reference non-existent `ca_id`/`privdata` in this struct.
- **Study notes:** This macro mismatch is a likely maintenance bug/leftover copy-paste.

## sources/multimedia/v4l-utils/lib/include/libdvbv5/desc_cable_delivery.h
- **Purpose:** DVB-C delivery descriptor parser API and struct.
- **Important symbols/config:** `frequency`, `fec_outer`, `modulation`, `fec_inner`, `symbol_rate`; mapping tables `dvbc_modulation_table[]`, `dvbc_fec_table[]`.
- **Dependencies:** `descriptors.h`.
- **Integration role:** Converts NIT/SDT descriptor payload into tuning parameters.
- **Risks:** BCD/scale conversion correctness is critical; wrong mapping table index breaks tune.
- **Study notes:** Check how `frequency` and `symbol_rate` are normalized to Hz/baud in implementation.

## sources/multimedia/v4l-utils/lib/include/libdvbv5/desc_event_extended.h
- **Purpose:** Extended event descriptor model (multi-part EPG text/items).
- **Important symbols/config:** `id`/`last_id` nibble fields, language, `text`, `items[]` with emphasis variants.
- **Dependencies:** `descriptors.h`.
- **Integration role:** Rich EPG metadata decoding.
- **Risks:** Multiple heap strings/arrays increase leak/double-free risk; ordering across descriptor fragments matters.
- **Study notes:** Confirm item parsing and emphasis extraction against encoded charset rules.

## sources/multimedia/v4l-utils/lib/include/libdvbv5/desc_event_short.h
- **Purpose:** Short event descriptor model (EPG title + summary).
- **Important symbols/config:** `language[4]`, `name`, `text`, emphasis companions.
- **Dependencies:** `descriptors.h`.
- **Integration role:** Common EIT short-text path used by UIs/channel listings.
- **Risks:** Charset conversion and memory ownership for strings.
- **Study notes:** Compare with extended event handling to avoid duplicate/contradictory EPG display.

## sources/multimedia/v4l-utils/lib/include/libdvbv5/desc_extension.h
- **Purpose:** Framework for descriptor tag `0x7f` (extended descriptor namespace).
- **Important symbols/config:** `enum extension_descriptors`, `struct dvb_extension_descriptor`, function-pointer types, `struct dvb_ext_descriptor`.
- **Dependencies:** `descriptors.h`.
- **Integration role:** Dispatch layer for extension_code-specific parsers (e.g., DVB-T2 delivery).
- **Risks:** Wrong extension dispatch can corrupt casts/size assumptions.
- **Study notes:** Review how `dvb_extension_descriptor_init()` maps `extension_code` to parser table.

## sources/multimedia/v4l-utils/lib/include/libdvbv5/desc_frequency_list.h
- **Purpose:** Frequency-list descriptor definitions and parser/print APIs.
- **Important symbols/config:** `frequencies` count, `frequency` vector, 2-bit `freq_type`.
- **Dependencies:** `descriptors.h`.
- **Integration role:** Provides alternate multiplex frequencies for scanning.
- **Risks:** Count/length mismatch can overrun allocation; frequency unit interpretation by `freq_type`.
- **Study notes:** Cross-check with scan logic that consumes these frequencies.

## sources/multimedia/v4l-utils/lib/include/libdvbv5/desc_hierarchy.h
- **Purpose:** ISO hierarchy descriptor representation.
- **Important symbols/config:** `hierarchy_type`, `layer`, `embedded_layer`, `channel` bitfields.
- **Dependencies:** `descriptors.h`.
- **Integration role:** Metadata for hierarchical stream relationships.
- **Risks:** Packed bitfield layout portability.
- **Study notes:** Rarely used in modern deployments; verify parser behavior with real samples before relying on it.

## sources/multimedia/v4l-utils/lib/include/libdvbv5/desc_isdbt_delivery.h
- **Purpose:** ISDB-T terrestrial delivery descriptor model/parsers.
- **Important symbols/config:** `area_code`, `guard_interval`, `transmission_mode`, dynamic `frequency[]`; lookup arrays `isdbt_interval[]`, `isdbt_mode[]`.
- **Dependencies:** `descriptors.h`.
- **Integration role:** ISDB tuning/scanning parameter extraction.
- **Risks:** Country-specific `area_code` semantics; dynamic frequency handling.
- **Study notes:** Pair with country/default handling (`dvb_fe_set_default_country`) for correct variant behavior.

## sources/multimedia/v4l-utils/lib/include/libdvbv5/desc_language.h
- **Purpose:** ISO639 language descriptor struct and parser/print APIs.
- **Important symbols/config:** `language[4]`, `audio_type`.
- **Dependencies:** `descriptors.h`.
- **Integration role:** Audio/subtitle language metadata for service/component selection.
- **Risks:** `audio_type` values beyond defined subset are reserved; consumer should degrade gracefully.
- **Study notes:** Language code is 3 chars plus terminator slot.

## sources/multimedia/v4l-utils/lib/include/libdvbv5/desc_logical_channel.h
- **Purpose:** Logical Channel Number (LCN) descriptor representation.
- **Important symbols/config:** entry struct with `service_id`, `visible_service_flag`, 10-bit `logical_channel_number`; descriptor wrapper with dynamic `lcn` array.
- **Dependencies:** `descriptors.h`.
- **Integration role:** Channel ordering/numbering in UI/channel lists.
- **Risks:** Regional/private-spec variability for LCN semantics.
- **Study notes:** Needed for user-facing channel numbering, not RF tuning itself.

## sources/multimedia/v4l-utils/lib/include/libdvbv5/desc_network_name.h
- **Purpose:** Network-name descriptor model and handlers.
- **Important symbols/config:** `network_name` and emphasis string.
- **Dependencies:** `descriptors.h`.
- **Integration role:** Human-readable operator/network naming in scan output.
- **Risks:** Charset conversion correctness and string ownership.
- **Study notes:** Often consumed with NIT parsing workflows.

## sources/multimedia/v4l-utils/lib/include/libdvbv5/desc_partial_reception.h
- **Purpose:** ISDB partial-reception descriptor structures and APIs.
- **Important symbols/config:** vector of `service_id` entries indicating partial reception support.
- **Dependencies:** `descriptors.h`.
- **Integration role:** ISDB service capability metadata for receivers.
- **Risks:** Vector length inferred from descriptor length; malformed payload handling matters.
- **Study notes:** Spec source note is indirect (PDF secondary source), so implementation checks are valuable.

## sources/multimedia/v4l-utils/lib/include/libdvbv5/desc_registration_id.h
- **Purpose:** Registration descriptor model (`format_identifier` + optional extra bytes).
- **Important symbols/config:** `format_identifier[4]`, `additional_identification_info`.
- **Dependencies:** `descriptors.h`.
- **Integration role:** ES format identification bridge where stream_type alone is insufficient.
- **Risks:** Optional tail length is `length - 4`; must guard underflow for short descriptors.
- **Study notes:** Useful for codec/container edge cases in PMT parsing.

## sources/multimedia/v4l-utils/lib/include/libdvbv5/desc_sat.h
- **Purpose:** Satellite delivery descriptor parsing definitions.
- **Important symbols/config:** `frequency`, `orbit`, `west_east`, `polarization`, `roll_off`, `modulation_system/type`, `symbol_rate`, `fec`; mapping tables (`dvbs_*`).
- **Dependencies:** `descriptors.h`.
- **Integration role:** Converts NIT satellite delivery fields into frontend tuning params.
- **Risks:** Bitfield packing + BCD scaling errors directly break lock.
- **Study notes:** Distinguish DVB-S vs DVB-S2 paths via `modulation_system`.

## sources/multimedia/v4l-utils/lib/include/libdvbv5/desc_service.h
- **Purpose:** Service descriptor (service type, provider, name) model.
- **Important symbols/config:** `service_type`, `name/provider` + emphasis variants.
- **Dependencies:** `descriptors.h`.
- **Integration role:** Primary channel naming/type metadata from SDT.
- **Risks:** String charset conversion and heap lifecycle.
- **Study notes:** Frequently paired with `service_id` from SDT/PAT mapping.

## sources/multimedia/v4l-utils/lib/include/libdvbv5/desc_t2_delivery.h
- **Purpose:** DVB-T2 delivery-system extended descriptor model and handlers.
- **Important symbols/config:** `plp_id`, `system_id`, flags (`tfs_flag`, `other_frequency_flag`), per-cell/subcell structures, mapping arrays (`dvbt2_bw`, `dvbt2_interval`, etc.).
- **Dependencies:** `descriptors.h`, `desc_extension.h` (`dvb_extension_descriptor`).
- **Integration role:** Decodes T2 extension descriptor into tune-relevant cell/frequency topology.
- **Risks:** Mixed legacy/deprecated struct (`subcell_old`) kept for ABI; complex dynamic graph (`cell` + shared frequency arrays) increases ownership complexity.
- **Study notes:** Since v1.13 adds richer per-cell model; verify consumers use `cell/num_cell` not deprecated members.

## sources/multimedia/v4l-utils/lib/include/libdvbv5/desc_terrestrial_delivery.h
- **Purpose:** DVB-T terrestrial delivery descriptor definitions and APIs.
- **Important symbols/config:** `centre_frequency`, bandwidth/priority/constellation/FEC/guard/transmission bitfields; mapping arrays (`dvbt_*`).
- **Dependencies:** `descriptors.h`.
- **Integration role:** Core DVB-T NIT parsing for scan/tune parameter derivation.
- **Risks:** Unit conversion (“multiplied by 10 Hz”) and bitfield decode correctness are critical.
- **Study notes:** Reserved fields should be ignored but preserved for strict parsing.

## sources/multimedia/v4l-utils/lib/include/libdvbv5/desc_ts_info.h
- **Purpose:** ISDB TS information descriptor model/parsers.
- **Important symbols/config:** `remote_control_key_id`, `length_of_ts_name`, `transmission_type_count`, `ts_name`, transmission/service-id data.
- **Dependencies:** `descriptors.h`.
- **Integration role:** Provides ISDB channel naming and transmission-layer relation metadata.
- **Risks:** Nested counts/lengths create parsing complexity; dynamic arrays must align with descriptor length.
- **Study notes:** Bitfield union ordering should be reviewed on non-GCC/non-little-endian targets.

## sources/multimedia/v4l-utils/lib/include/libdvbv5/descriptors.h
- **Purpose:** Central descriptor framework: base `dvb_desc`, parser dispatch tables, helper APIs/macros, descriptor/tag enum catalog.
- **Important symbols/config:** `DVB_MAX_PAYLOAD_PACKET_SIZE`, `DVB_CRC_SIZE`, `dvb_desc_parse/free/print`, `dvb_descriptors[]`, huge `enum descriptors`, byte-swap macros.
- **Dependencies:** socket endian helpers (`arpa/inet.h`), `dvb_v5_fe_parms`.
- **Integration role:** Core parsing engine used by table-specific parsers (PAT/PMT/NIT/SDT/ATSC/ISDB).
- **Risks:** Massive shared enum/dispatch table is ABI and behavior critical; macro iteration helpers can obscure bugs.
- **Study notes:** This is the key hub to understand descriptor lifecycle and parser registration.

## sources/multimedia/v4l-utils/lib/include/libdvbv5/dvb-demux.h
- **Purpose:** Legacy demux helper API wrappers around Linux DVB demux ioctls.
- **Important symbols/config:** `dvb_dmx_open/close/stop`, `dvb_set_pesfilter`, `dvb_set_section_filter`, `dvb_get_pmt_pid`.
- **Dependencies:** `<linux/dvb/dmx.h>`.
- **Integration role:** Backward-compatible API; superseded by `dvb-dev.h` device abstraction.
- **Risks:** Deprecated interfaces may diverge from newer behavior/capabilities.
- **Study notes:** New code should use `dvb_dev_*` equivalents.

## sources/multimedia/v4l-utils/lib/include/libdvbv5/dvb-dev.h
- **Purpose:** High-level device discovery/open/read/demux/scan APIs (local + optional remote daemon).
- **Important symbols/config:** `enum dvb_dev_type`, `struct dvb_device`, `dvb_dev_find/open/close`, demux filter wrappers, `dvb_dev_scan()`, `HAVE_DVBV5_REMOTE`.
- **Dependencies:** `dvb-fe.h`, `dvb-scan.h`, `<linux/dvb/dmx.h>`, libudev behavior implied.
- **Integration role:** Main operational API for applications managing DVB nodes and scans.
- **Risks:** Large surface area + opaque handle semantics; duplicate declaration of `dvb_dev_get_fd` appears in header (harmless but noisy).
- **Study notes:** Understand monitor mode (`dvb_dev_find` + callbacks) and object ownership (`dvb_dev_alloc/free`, `dvb_open_descriptor` lifecycle).

## sources/multimedia/v4l-utils/lib/include/libdvbv5/dvb-fe.h
- **Purpose:** Frontend control/statistics API layer on top of DVBv5 properties and kernel ioctls.
- **Important symbols/config:** `struct dvb_v5_fe_parms`, open/close/set/get/tune/stat functions, satellite SEC helpers, property-name/enum mapping arrays.
- **Dependencies:** `dvb-frontend.h`, `dvb-sat.h`, `dvb-log.h`, system I/O headers.
- **Integration role:** Core tuning and metrics interface used by scanning and application control paths.
- **Risks:** Cache vs hardware state distinction can confuse callers; legacy DVBv3 compatibility paths add branching complexity.
- **Study notes:** Internal vs client-writable fields in `dvb_v5_fe_parms` are explicitly documented; respect RO/RW boundaries.

## sources/multimedia/v4l-utils/lib/include/libdvbv5/dvb-file.h
- **Purpose:** Unified in-memory model and I/O APIs for channel/transponder/program files across formats.
- **Important symbols/config:** `struct dvb_entry`, `struct dvb_file`, format enums (`FILE_*`), parse-table machinery, `dvb_file_free` inline.
- **Dependencies:** `dvb-fe.h`, optionally scan descriptors for channel storage.
- **Integration role:** Bridges scan results and persistent config formats (`dvbv5`, zap/channel, VDR output).
- **Risks:** Many dynamically allocated subfields per entry; parser format assumptions can lose nonstandard fields.
- **Study notes:** `dvb_store_channel()` + `dvb_add_scaned_transponders()` form the key scan-to-file pipeline.

## sources/multimedia/v4l-utils/lib/include/libdvbv5/dvb-frontend.h
- **Purpose:** Local userspace copy of Linux DVB frontend UAPI (enums, structs, ioctls, DTV property IDs).
- **Important symbols/config:** `enum fe_*`, `struct dvb_frontend_info`, `struct dtv_property`, ioctl constants (`FE_SET_PROPERTY`, etc.), `DTV_*` command IDs.
- **Dependencies:** `<linux/types.h>`.
- **Integration role:** Foundational ABI definitions consumed by `dvb-fe.h` and direct ioctl paths.
- **Risks:** Must stay synchronized with kernel UAPI expectations; packing/enum drift would be catastrophic.
- **Study notes:** Contains both DVBv5 and deprecated DVBv3 APIs for compatibility.

## sources/multimedia/v4l-utils/lib/include/libdvbv5/dvb-log.h
- **Purpose:** Logging callback types and internal logging macros for libdvbv5.
- **Important symbols/config:** `dvb_logfunc`, `dvb_logfunc_priv`, macros `dvb_logerr/dbg/info/...`, `dvb_default_log()`.
- **Dependencies:** `syslog.h`; `dvb_v5_fe_parms` accessor `dvb_get_log_priv`.
- **Integration role:** Uniform logging abstraction used across frontend/scan/parser components.
- **Risks:** Variadic callback signature mismatch can crash; macro-based logging depends on `parms` in scope.
- **Study notes:** Dual-path macro (`__DVB_FE_PRIV_H` guarded) indicates private/public struct layout split.

## sources/multimedia/v4l-utils/lib/include/libdvbv5/dvb-sat.h
- **Purpose:** Satellite/LNB helper APIs and LNB database interface.
- **Important symbols/config:** `struct dvb_sat_lnb`, search/print/get APIs, `dvb_sat_set_parms()`, `dvb_sat_real_freq()`.
- **Dependencies:** `dvb-v5-std.h`, `dvb_v5_fe_parms`.
- **Integration role:** Converts user/transponder satellite settings into frontend-compatible LO/SEC operations.
- **Risks:** Legacy fields retained for ABI can confuse new code; incorrect LNB selection yields systematic tuning errors.
- **Study notes:** Prefer accessor APIs over direct struct assumptions.

## sources/multimedia/v4l-utils/lib/include/libdvbv5/dvb-scan.h
- **Purpose:** MPEG-TS table reading/scanning APIs (PAT/PMT/NIT/SDT/VCT) and scan-state structures.
- **Important symbols/config:** `MAX_TABLE_SIZE`, `struct dvb_v5_descriptors`, `dvb_read_section(s)`, `dvb_get_ts_tables`, `dvb_scan_transponder`, transponder-update helpers.
- **Dependencies:** `<linux/dvb/dmx.h>`, `descriptors.h`, `dvb-sat.h`, `dvb_v5_fe_parms`.
- **Integration role:** Core scanning engine connecting demux reads, table parsers, and discovered service/transponder metadata.
- **Risks:** Timeout/section-gap handling can miss tables; memory graph is deep (PAT/PMT arrays + other NIT/SDT lists).
- **Study notes:** `dvb_v5_descriptors` is explicitly library-allocated only; freeing must go through provided APIs.


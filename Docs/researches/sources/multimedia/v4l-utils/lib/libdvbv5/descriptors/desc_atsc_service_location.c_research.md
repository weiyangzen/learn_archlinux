# Research: sources/multimedia/v4l-utils/lib/libdvbv5/descriptors/desc_atsc_service_location.c

Source group: `group-026282-e0e9b4d79f03`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

## `sources/multimedia/v4l-utils/lib/libdvbv5/descriptors/desc_atsc_service_location.c`
- Purpose: Parses ATSC service-location descriptor (`pcr_pid` + per-element stream entries), prints parsed fields, and frees dynamic elementary list.
- Important symbols/config: `atsc_desc_service_location_init/print/free`, `struct atsc_desc_service_location_elementary`, `prt_char`, `bswap16`.
- Dependencies: `desc_atsc_service_location.h` for layout, `dvb-fe.h` for logging/byte-swap helpers, `ctype.h` for printable language chars.
- Integration role: Descriptor-specific backend used by libdvbv5 descriptor dispatch for ATSC PMT/PSIP metadata.
- Risks: Double `bswap16(s_loc->bitfield)` looks suspicious (possible endianness bug); strict `dlen == expected` check rejects trailing bytes; dynamic allocation path depends on correct `number_elements`.
- Study notes: Good example of count-driven packed-entry parsing with explicit length guards and per-entry byte swaps.

## `sources/multimedia/v4l-utils/lib/libdvbv5/descriptors/desc_ca.c`
- Purpose: Parses DVB CA descriptor (CA system ID, CA PID bitfield, private CA data), prints, frees private blob.
- Important symbols/config: `dvb_desc_ca_init/print/free`, `ca_id`, `ca_pid`, `privdata`, `privdata_len`.
- Dependencies: `desc_ca.h`, `dvb-fe.h`; uses `offsetof`, `bswap16`, `dvb_hexdump`.
- Integration role: Used when reading SI descriptors to discover conditional access configuration.
- Risks: OOM path returns `-1` without extra logging; otherwise bounds handling is straightforward.
- Study notes: Clean fixed-header + variable-tail parse pattern.

## `sources/multimedia/v4l-utils/lib/libdvbv5/descriptors/desc_ca_identifier.c`
- Purpose: Parses CA identifier descriptor into a CAID list.
- Important symbols/config: `dvb_desc_ca_identifier_init/print/free`, `caid_count = length >> 1`, `caids[]`.
- Dependencies: `desc_ca_identifier.h`, `dvb-fe.h`, `bswap16`.
- Integration role: Provides list of CA systems referenced by service/network tables.
- Risks: Odd descriptor length is only noted by FIXME (last byte ignored); unaligned cast `((uint16_t *)buf)` may be problematic on strict-alignment architectures.
- Study notes: Minimal parser; intentionally trusts length semantics from caller.

## `sources/multimedia/v4l-utils/lib/libdvbv5/descriptors/desc_cable_delivery.c`
- Purpose: Parses DVB-C delivery parameters and exposes mapping tables for FEC/modulation translation.
- Important symbols/config: `dvb_desc_cable_delivery_init/print`, `dvbc_fec_table`, `dvbc_modulation_table`, BCD conversions.
- Dependencies: `desc_cable_delivery.h`, `dvb-fe.h` (`dvb_bcd`, swaps, FEC/QAM enums).
- Integration role: Feeds frontend tuning parameter derivation for cable scans.
- Risks: Hard fail if length mismatch; parser assumes packed struct layout exactly matches descriptor.
- Study notes: Shows common SI numeric encoding path: byte-swap then `dvb_bcd` scaling.

## `sources/multimedia/v4l-utils/lib/libdvbv5/descriptors/desc_event_extended.c`
- Purpose: Parses DVB extended event descriptor (language, itemized key/value text, trailing text), prints and frees strings.
- Important symbols/config: `dvb_desc_event_extended_init/print/free`, `dvb_desc_event_extended_item`, `dvb_parse_string`, optional NLS `_()`.
- Dependencies: `desc_event_extended.h`, `dvb-fe.h`, `parse_string.h`, optional `gettext`.
- Integration role: EPG enrichment parser for long-form program metadata.
- Risks: Weak bounds checks vs descriptor length may overrun on malformed data; `realloc` for `event->items` is unchecked and may lose pointer on failure.
- Study notes: Useful for understanding legacy DVB string decoding + emphasized text handling.

## `sources/multimedia/v4l-utils/lib/libdvbv5/descriptors/desc_event_short.c`
- Purpose: Parses DVB short event descriptor (language, name, short text).
- Important symbols/config: `dvb_desc_event_short_init/print/free`, `name/name_emph`, `text/text_emph`.
- Dependencies: `desc_event_short.h`, `dvb-fe.h`, `parse_string.h`.
- Integration role: Core EPG title/summary parser.
- Risks: No explicit bounds checks against `desc->length` while consuming variable-length strings.
- Study notes: Simpler variant of extended-event parser; same parse-string abstraction.

## `sources/multimedia/v4l-utils/lib/libdvbv5/descriptors/desc_extension.c`
- Purpose: Implements extension-descriptor dispatch table and generic init/print/free wrapper.
- Important symbols/config: `dvb_ext_descriptors[]`, `dvb_extension_descriptor_init/print/free`, currently wired parser for `T2_delivery_system_descriptor`.
- Dependencies: `desc_extension.h`, `desc_t2_delivery.h`, `dvb-fe.h`.
- Integration role: Central plug-in point for DVB extension descriptor subtypes.
- Risks: `ext->descriptor = calloc(...)` return not checked; `desc_len = ext->length - 1` can underflow if malformed length; unknown descriptors copied as raw bytes.
- Study notes: Key registry file for adding new extension subtype decoders.

## `sources/multimedia/v4l-utils/lib/libdvbv5/descriptors/desc_frequency_list.c`
- Purpose: Parses frequency-list descriptor and normalizes units by `freq_type`.
- Important symbols/config: `dvb_desc_frequency_list_init/print`, `freq_type`, dynamic `frequency[]`.
- Dependencies: `desc_frequency_list.h`, `dvb-fe.h`, `bswap32`.
- Integration role: Supplies alternate frequencies for scan expansion.
- Risks: No allocation-null check for `calloc`; limited validation that `length` covers header + whole uint32 entries.
- Study notes: Demonstrates in-place conversion to Hz/kHz depending on delivery system type.

## `sources/multimedia/v4l-utils/lib/libdvbv5/descriptors/desc_hierarchy.c`
- Purpose: Copies hierarchy descriptor payload into packed struct and prints hierarchy fields.
- Important symbols/config: `dvb_desc_hierarchy_init/print`, `hierarchy_type`, `layer`, `embedded_layer`, `channel`.
- Dependencies: `desc_hierarchy.h`, `dvb-fe.h`.
- Integration role: DVB-T hierarchy signaling parser used for modulation-layer interpretation.
- Risks: Blind `memcpy` of `hierarchy->length` into struct tail without local size checks.
- Study notes: Very thin parser, relying on upstream descriptor-length correctness.

## `sources/multimedia/v4l-utils/lib/libdvbv5/descriptors/desc_isdbt_delivery.c`
- Purpose: Parses ISDB-T terrestrial delivery descriptor, including frequency list and mode/interval mappings.
- Important symbols/config: `isdbt_desc_delivery_init/print/free`, `isdbt_interval[]`, `isdbt_mode[]`, local name tables.
- Dependencies: `desc_isdbt_delivery.h`, `dvb-fe.h`, `inttypes.h`.
- Integration role: Converts ARIB/ISDB transport signaling into frontend tuning parameters.
- Risks: Some truncated-data cases only logged, parser may continue partially; unaligned `*(uint16_t *)p` read.
- Study notes: Frequency formula `frq*1e6/7` is ISDB-specific channel representation conversion.

## `sources/multimedia/v4l-utils/lib/libdvbv5/descriptors/desc_language.c`
- Purpose: Parses ISO639 language descriptor with audio type.
- Important symbols/config: `dvb_desc_language_init/print`, `language[4]`, `audio_type`.
- Dependencies: `desc_language.h`, `dvb-fe.h`.
- Integration role: Used for language/audio track metadata in SI parsing.
- Risks: Enforces exact 4-byte payload; rejects multi-entry language forms if used in other contexts.
- Study notes: Straight fixed-size descriptor parser.

## `sources/multimedia/v4l-utils/lib/libdvbv5/descriptors/desc_logical_channel.c`
- Purpose: Parses logical channel number (LCN) entries and prints service-to-channel mapping.
- Important symbols/config: `dvb_desc_logical_channel_init/print/free`, `lcn[]`, `visible_service_flag`, `logical_channel_number`.
- Dependencies: `desc_logical_channel.h`, `dvb-fe.h`.
- Integration role: Critical for user-facing channel ordering during scan/import.
- Risks: `length/4` truncation silently ignores tail bytes; assumes descriptor payload is multiple of entry size.
- Study notes: Typical raw-copy then in-place endian fix for repeated packed entries.

## `sources/multimedia/v4l-utils/lib/libdvbv5/descriptors/desc_network_name.c`
- Purpose: Parses network name string (with emphasized variant) and frees it.
- Important symbols/config: `dvb_desc_network_name_init/print/free`, `network_name`, `network_name_emph`.
- Dependencies: `desc_network_name.h`, `dvb-fe.h`, `parse_string.h`.
- Integration role: Provides human-readable network label for NIT display and scan logs.
- Risks: No explicit parse failure handling from `dvb_parse_string`.
- Study notes: Minimal string-only descriptor implementation.

## `sources/multimedia/v4l-utils/lib/libdvbv5/descriptors/desc_partial_reception.c`
- Purpose: Parses ISDB partial-reception service ID list.
- Important symbols/config: `isdb_desc_partial_reception_init/print/free`, `partial_reception[]`.
- Dependencies: `desc_partial_reception.h`, `dvb-fe.h`.
- Integration role: Signals services receivable in partial reception modes (ARIB context).
- Risks: Length divisibility assumptions; no malformed-tail diagnostics.
- Study notes: Very similar to logical-channel parsing, but only service IDs.

## `sources/multimedia/v4l-utils/lib/libdvbv5/descriptors/desc_registration_id.c`
- Purpose: Parses registration descriptor (4-byte format identifier + optional extra bytes).
- Important symbols/config: `dvb_desc_registration_init/print/free`, `format_identifier`, `additional_identification_info`.
- Dependencies: `desc_registration_id.h`, `dvb-fe.h`.
- Integration role: Advertises stream format ownership/registration identifiers.
- Risks: Likely bug: allocates `additional_identification_info` but copies into `desc->data` instead of allocated buffer; also missing malloc-null check before copy.
- Study notes: High-priority candidate for correctness fix due to pointer misuse.

## `sources/multimedia/v4l-utils/lib/libdvbv5/descriptors/desc_sat.c`
- Purpose: Parses DVB-S/S2 satellite delivery descriptor and exposes mapping tables.
- Important symbols/config: `dvb_desc_sat_init/print`, `dvbs_dvbc_dvbs_freq_inner`, `dvbs_polarization`, `dvbs_rolloff`, `dvbs_modulation`.
- Dependencies: `desc_sat.h`, `dvb-fe.h` (`dvb_bcd`, swap helpers, FE enums).
- Integration role: Converts SI orbital/frequency/FEC/modulation info into frontend tuning fields.
- Risks: Print switch for polarization has no default initialization path if field is out of range.
- Study notes: Another core tuner-parameter descriptor with BCD decoding and enum tables.

## `sources/multimedia/v4l-utils/lib/libdvbv5/descriptors/desc_service.c`
- Purpose: Parses service descriptor (service type, provider name, service name) with robust short-read checks.
- Important symbols/config: `dvb_desc_service_init/print/free`, `service_type`, parsed strings + emphasized variants.
- Dependencies: `desc_service.h`, `dvb-fe.h`, `parse_string.h`.
- Integration role: Primary service labeling metadata used in channel lists.
- Risks: If `dvb_parse_string` fails internally, caller has no direct error branch here.
- Study notes: Good defensive pattern for variable-length fields using `endbuf` boundary checks.

## `sources/multimedia/v4l-utils/lib/libdvbv5/descriptors/desc_t2_delivery.c`
- Purpose: Parses DVB-T2 delivery extension descriptor with per-cell frequencies/subcells and prints detailed topology.
- Important symbols/config: `dvb_desc_t2_delivery_init/print/free`, `dvbt2_bw`, `dvbt2_interval`, `dvbt2_transmission_mode`, `siso_miso`.
- Dependencies: `desc_extension.h`, `desc_t2_delivery.h`, `dvb-fe.h`.
- Integration role: Most complex DVB-T2 tuning metadata decoder; consumed through extension descriptor dispatcher.
- Risks: Multiple `realloc` assignments without temporary pointers can leak on failure; some reads (`*p` for loop lengths) occur before full remaining-length validation.
- Study notes: Central reference for T2 multi-cell/TFS interpretation and flat-frequency extraction used by scanners.

## `sources/multimedia/v4l-utils/lib/libdvbv5/descriptors/desc_terrestrial_delivery.c`
- Purpose: Parses DVB-T terrestrial delivery descriptor and exports mapping tables for bandwidth/modulation/FEC/guard/mode.
- Important symbols/config: `dvb_desc_terrestrial_delivery_init/print`, `dvbt_bw`, `dvbt_modulation`, `dvbt_hierarchy`, `dvbt_code_rate`, `dvbt_interval`, `dvbt_transmission_mode`.
- Dependencies: `desc_terrestrial_delivery.h`, `dvb-fe.h`.
- Integration role: Baseline DVB-T transport tuning descriptor handler.
- Risks: Copies `tdel->length` bytes into struct tail without local structural bound checks.
- Study notes: Companion to DVB-T2 parser; simpler fixed-layout descriptor.

## `sources/multimedia/v4l-utils/lib/libdvbv5/descriptors/desc_ts_info.c`
- Purpose: Parses ARIB TS information descriptor (remote key ID, TS name, transmission type block, service IDs).
- Important symbols/config: `dvb_desc_ts_info_init/print/free`, `length_of_ts_name`, `transmission_type`, `service_id[]`.
- Dependencies: `desc_ts_info.h`, `dvb-fe.h`, `parse_string.h`.
- Integration role: ISDB/ARIB transport metadata decoder for service grouping and UI labeling.
- Risks: Limited global bounds checking before variable-length copies; print appears buggy (`transmission type` logs `ts_name_emph` string).
- Study notes: Mixed bitfield + variable text + variable list parser; good target for hardened length-validation pass.


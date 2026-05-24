# Research: sources/multimedia/v4l-utils/lib/libdvbv5/tables/mpeg_pes.c

Source group: `group-026283-c14cdb74e3bb`

This per-file note was split from the grouped research output. Use the grouped report for neighboring-file context.

### `sources/multimedia/v4l-utils/lib/libdvbv5/tables/atsc_eit.c`
- **Purpose:** Parses, frees, and prints ATSC EIT (Event Information Table) sections into `struct atsc_table_eit` with linked `event` entries.
- **Important symbols/config:** `atsc_table_eit_init`, `atsc_table_eit_free`, `atsc_table_eit_print`, `atsc_time`; validates `ATSC_TABLE_EIT`; uses `offsetof(...)` for packed-struct safe prefix reads; `title_length` is skipped (`TODO: parse title`).
- **Dependencies:** `dvb_table_header_init`, `dvb_desc_parse/free/print`, `dvb_log*`, byte-swap helpers (`bswap16/32`), ATSC table/descriptor structs from headers.
- **Integration role:** ATSC PSIP ingest path; converts raw section bytes to runtime objects consumed by logging/scan logic; sets `event->source_id` from header ID.
- **Risks:** On parse errors after allocating events, function returns without local rollback (caller must free partial table to avoid leaks). `title_length - 1` can underflow if malformed value is `0`. Time conversion uses `mktime` twice with local-time semantics, then printed as UTC, which can skew timestamps.
- **Study notes:** Compare ATSC epoch/time handling vs spec and locale effects; inspect how callers handle incremental/partial table accumulation across multiple sections.

### `sources/multimedia/v4l-utils/lib/libdvbv5/tables/cat.c`
- **Purpose:** Handles DVB CAT parsing, descriptor extraction, printing, and cleanup.
- **Important symbols/config:** `dvb_table_cat_init/free/print`; validates `DVB_TABLE_CAT`; constrains parse to `section_length + 3 - DVB_CRC_SIZE`.
- **Dependencies:** shared header init/print helpers, descriptor parser (`dvb_desc_parse`), logging.
- **Integration role:** Provides Conditional Access descriptor table parsing for demux/CA-related metadata flow.
- **Risks:** Partial parse failure can leave accumulated descriptors attached to table; requires proper cleanup by caller. Strict table-id gate rejects non-CAT payloads early.
- **Study notes:** CAT has descriptor-only payload in this implementation; useful reference for minimal PSI table parser pattern.

### `sources/multimedia/v4l-utils/lib/libdvbv5/tables/eit.c`
- **Purpose:** Parses DVB EIT present/following and schedule variants; stores per-event timing/status and descriptors.
- **Important symbols/config:** `dvb_table_eit_init/free/print`, `dvb_time`, `dvb_eit_running_status_name`; validates allowed EIT table-id ranges (`DVB_TABLE_EIT*` constants); duration decoded from BCD.
- **Dependencies:** descriptor APIs, header init/print, logging, endian conversion, `dvb_bcd`.
- **Integration role:** Core DVB EPG ingest path; links events to service via `event->service_id = eit->header.id`.
- **Risks:** `while (p + size <= endbuf)` may accept trailing non-event bytes as warnings only; parse failures after allocations rely on external free path. `dvb_time` reads `mjd` via casted `uint16_t*` from byte buffer, sensitive to alignment/endianness assumptions.
- **Study notes:** Validate MJD conversion math and timezone semantics; check whether this parser is used incrementally across multiple sections.

### `sources/multimedia/v4l-utils/lib/libdvbv5/tables/header.c`
- **Purpose:** Common DVB table-header normalization and logging.
- **Important symbols/config:** `dvb_table_header_init` byte-swaps `bitfield` and `id`; `dvb_table_header_print` emits parsed PSI header fields.
- **Dependencies:** `dvb-fe` logging and table-header struct definitions.
- **Integration role:** Shared first-stage decode for most table parsers in this directory; centralizes header interpretation.
- **Risks:** Assumes caller copied at least full header bytes before init; incorrect use would corrupt fields due to swap.
- **Study notes:** Useful anchor for understanding common `section_length`, versioning, and section sequencing fields across PAT/PMT/NIT/SDT/EIT/CAT.

### `sources/multimedia/v4l-utils/lib/libdvbv5/tables/mgt.c`
- **Purpose:** Parses ATSC MGT (Master Guide Table), including per-table entries and their descriptors.
- **Important symbols/config:** `atsc_table_mgt_init/free/print`; validates `ATSC_TABLE_MGT`; swaps `mgt->tables` and per-entry fields (`type`, `pid` in bitfield, version, `desc_length`, `size`).
- **Dependencies:** header helper, descriptor parser/free/print, logging.
- **Integration role:** ATSC metadata index table; tells higher layers where other PSIP tables live and their metadata.
- **Risks:** `TODO` indicates top-level MGT descriptors (`mgt->descriptor`) are not parsed. Similar partial-allocation error paths depend on caller cleanup.
- **Study notes:** Map `type` values to specific ATSC table classes in headers/spec for full control-plane understanding.

### `sources/multimedia/v4l-utils/lib/libdvbv5/tables/mpeg_es.c`
- **Purpose:** Parses MPEG elementary stream sequence/picture start headers and prints decoded fields.
- **Important symbols/config:** `dvb_mpeg_es_seq_start_init/print`, `dvb_mpeg_es_pic_start_init/print`, `dvb_mpeg_es_frame_names`.
- **Dependencies:** endian swap macros, logging, ES header struct layout from `mpeg_es.h`.
- **Integration role:** Lightweight codec-level header introspection for MPEG video payload analysis.
- **Risks:** Minimal validation beyond fixed-size check; assumes bitfield layout matches stream and host packing expectations.
- **Study notes:** Good for quick stream diagnostics; not a full ES parser (no variable-length extension handling here).

### `sources/multimedia/v4l-utils/lib/libdvbv5/tables/mpeg_pes.c`
- **Purpose:** Parses MPEG PES headers including optional PTS/DTS fields; provides print/free helpers.
- **Important symbols/config:** `dvb_mpeg_pes_init/free/print`; validates sync `0x000001`; handles unsupported `stream_id` classes; decodes timestamp fragments (`ts_t`) into 33-bit `pts`/`dts`.
- **Dependencies:** `mpeg_pes.h` structures/constants, logging, endian helpers, `<inttypes.h>` for `PRIu64`.
- **Integration role:** Sits between TS packet extraction and elementary payload handling; exposes timing metadata for A/V sync diagnostics.
- **Risks:** No explicit `buflen` bounds checks before multiple `memcpy`/pointer advances; vulnerable to truncated inputs. Writes into caller-provided `table` buffer assuming sufficient size/layout for optional region.
- **Study notes:** Verify allocation contract for `table`/`pes->optional` in callers; this file is high-priority for hardening with strict length checks.

### `sources/multimedia/v4l-utils/lib/libdvbv5/tables/mpeg_ts.c`
- **Purpose:** Parses MPEG-TS packet header and adaptation-field metadata.
- **Important symbols/config:** `dvb_mpeg_ts_init/free/print`; checks sync byte `DVB_MPEG_TS`; reports parsed PID/control bits; returns consumed header length via `table_length`.
- **Dependencies:** TS structs/constants, logging, endian helper.
- **Integration role:** Entry-level transport parser feeding PSI/PES demux paths.
- **Risks:** No `buflen` guard for fixed header/adaptation reads; pointer increment uses `adaption->length + 1` without checking remaining bytes. `FIXME` notes incomplete adaptation field copy/parse.
- **Study notes:** Another hardening hotspot; verify how caller ensures full 188-byte packet and manages payload offset.

### `sources/multimedia/v4l-utils/lib/libdvbv5/tables/nit.c`
- **Purpose:** Parses DVB NIT (actual/other), including global descriptors and per-transport descriptors.
- **Important symbols/config:** `dvb_table_nit_init/free/print`, `dvb_table_nit_descriptor_handler`; accepts `DVB_TABLE_NIT` and `DVB_TABLE_NIT2`; parses `desc_length` plus transport loop.
- **Dependencies:** descriptor parse/find/free macros/APIs, logging, header init.
- **Integration role:** Network topology/config discovery (transport IDs, network IDs, delivery/system descriptors); callback handler supports descriptor-driven processing.
- **Risks:** Transport-loop termination is structural (`p + fixed_size <= endbuf`), so malformed lengths can degrade to warnings/partial parse. Error paths after partial build rely on caller free.
- **Study notes:** `dvb_table_nit_descriptor_handler` is key for downstream feature hooks; track which descriptors are expected/handled in higher layers.

### `sources/multimedia/v4l-utils/lib/libdvbv5/tables/pat.c`
- **Purpose:** Parses DVB PAT into linked program entries (`service_id` -> PMT PID mapping).
- **Important symbols/config:** `dvb_table_pat_init/free/print`; validates `DVB_TABLE_PAT`; uses `section_length` bound; increments `pat->programs`; drops null PID (`0x1fff`) entry.
- **Dependencies:** header helper, logging, PAT structs/constants.
- **Integration role:** Root PSI table used to discover PMT PIDs; foundational for service graph construction.
- **Risks:** On malformed/truncated entries, parse ends with warning and partial list; callers must tolerate incomplete PAT snapshots.
- **Study notes:** Compare handling of `program_number==0` (network PID in PAT per spec) with downstream logic expectations.

### `sources/multimedia/v4l-utils/lib/libdvbv5/tables/pmt.c`
- **Purpose:** Parses DVB PMT including program-level descriptors and per-elementary-stream entries/descriptors.
- **Important symbols/config:** `dvb_table_pmt_init/free/print`, `pmt_stream_name[]`; validates `DVB_TABLE_PMT`; decodes `pcr_pid`, stream `type`, `elementary_pid`, descriptor loops.
- **Dependencies:** descriptor parser/free/print, header helper, stream-type enum constants.
- **Integration role:** Maps service to component streams and metadata; central to selecting A/V/subtitle PIDs and codec interpretation.
- **Risks:** Partial parse on short descriptors logs warnings and truncates; unsupported/unknown stream types still mapped via default name ranges, which may hide newer types unless updated.
- **Study notes:** `pmt_stream_name` table is a useful compatibility checkpoint when adding modern codecs/stream-type values.

### `sources/multimedia/v4l-utils/lib/libdvbv5/tables/sdt.c`
- **Purpose:** Parses DVB SDT (actual/other) service entries and descriptors.
- **Important symbols/config:** `dvb_table_sdt_init/free/print`; accepts `DVB_TABLE_SDT`/`DVB_TABLE_SDT2`; stores service flags (`EIT_*`, `running_status`, `free_CA_mode`).
- **Dependencies:** descriptor API, header helper, logging.
- **Integration role:** Service catalog metadata layer (availability/state, naming/provider info via descriptors).
- **Risks:** Like other parsers, partial build on malformed descriptor lengths; requires caller cleanup on failure.
- **Study notes:** SDT + PAT/PMT + EIT together form service discovery + EPG pipeline; follow descriptor types in parsed service nodes for naming data path.

### `sources/multimedia/v4l-utils/lib/libdvbv5/tables/vct.c`
- **Purpose:** Parses ATSC VCT (TVCT/CVCT) channel definitions, channel descriptors, and extra table descriptors.
- **Important symbols/config:** `atsc_table_vct_init/free/print`; validates `ATSC_TABLE_TVCT` or `ATSC_TABLE_CVCT`; converts UTF-16 short names via `dvb_iconv_to_charset`; parses per-channel and trailing descriptors.
- **Dependencies:** descriptor APIs, header helper, logging, `parse_string.h` charset conversion helpers.
- **Integration role:** Primary ATSC virtual channel map, linking major/minor numbers to transport/program identities and channel attributes.
- **Risks:** Channel loop trusts `num_channels_in_section`; on truncation it mutates count and stops. Extra-descriptor loop swaps `descriptor_length` in-place from buffer view; careful with packed aliasing assumptions.
- **Study notes:** Important for user-visible channel lineup; verify charset/output handling (`parms->output_charset`) and CVCT-specific flags (`path_select`, `out_of_band`).

